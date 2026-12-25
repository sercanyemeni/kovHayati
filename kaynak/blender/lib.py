# Köy modelleri için küçük bpy/bmesh kütüphanesi. Koordinatlar three.js düzeninde: x sağ, y yukarı, z öne.
import bpy, bmesh, math, random, base64, json
import numpy as np
from mathutils import Vector, Matrix, Euler, noise
from mathutils.bvhtree import BVHTree
R = random.Random(7)
def hexc(h): return ((h >> 16 & 255) / 255, (h >> 8 & 255) / 255, (h & 255) / 255)
def jit(c, a=0.05):
    if isinstance(c, int): c = hexc(c)
    k = 1 + R.uniform(-a, a); return tuple(min(1, max(0, v * k + R.uniform(-a, a) * 0.15)) for v in c)
class Model:
    def __init__(s, name): s.name = name; s.V = []; s.F = []; s.C = []; s.M = Matrix.Identity(4)
    def push(s, bm, color, M=None):
        T = s.M @ (M or Matrix.Identity(4)); o = len(s.V); bm.verts.ensure_lookup_table(); bm.verts.index_update()
        fn = color if callable(color) else None; c0 = None if fn else (hexc(color) if isinstance(color, int) else color)
        flip = T.determinant() < 0
        s.V += [tuple(T @ v.co) for v in bm.verts]
        for f in bm.faces:
            idx = [v.index + o for v in f.verts]; s.F.append(idx[::-1] if flip else idx)
            cc = c0
            if fn: cc = fn(f.calc_center_median(), f.normal); cc = hexc(cc) if isinstance(cc, int) else cc
            s.C.append(cc)
        bm.free(); return s
    def box(s, w, h, d, color, x=0, y=0, z=0, rx=0, ry=0, rz=0, b=0.03, seg=1, cuts=0):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(w, h, d), verts=bm.verts)
        b = min(b, min(w, h, d) * 0.45)
        if b > 0: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=seg, profile=0.5, affect='EDGES')
        for i in range(cuts):
            yy = -h / 2 + h * (i + 1) / (cuts + 1); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, yy, 0), plane_no=(0, 1, 0))
        return s.push(bm, color, Matrix.Translation((x, y, z)) @ Euler((rx, ry, rz)).to_matrix().to_4x4())
    def cyl(s, r1, r2, h, color, x=0, y=0, z=0, rx=0, ry=0, rz=0, seg=12, b=0.0):  # r1 alt, r2 üst; eksen y
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=max(r1, 1e-4), radius2=max(r2, 1e-4), depth=h)
        if r2 < 1e-3 or r1 < 1e-3: bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-3)
        if b > 0: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > 1.0], offset=b, segments=1, profile=0.5, affect='EDGES')
        return s.push(bm, color, Matrix.Translation((x, y, z)) @ Euler((rx, ry, rz)).to_matrix().to_4x4() @ Matrix.Rotation(-math.pi / 2, 4, 'X'))
    def ball(s, r, color, x=0, y=0, z=0, sx=1, sy=1, sz=1, sub=2, bump=0, rx=0, ry=0, rz=0, seed=0):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
        if bump:
            for v in bm.verts: v.co *= 1 + bump * noise.noise(v.co * (1.7 / r) + Vector((seed * 3.1, seed, 0)))
        return s.push(bm, color, Matrix.Translation((x, y, z)) @ Euler((rx, ry, rz)).to_matrix().to_4x4() @ Matrix.Diagonal((sx, sy, sz, 1)))
    def prism(s, pts, d, color, x=0, y=0, z=0, ry=0, b=0, rx=0):  # xy çokgeni, z yönünde kalınlık
        bm = bmesh.new(); vs = [bm.verts.new((px, py, -d / 2)) for px, py in pts]; f = bm.faces.new(vs); r = bmesh.ops.extrude_face_region(bm, geom=[f])
        bmesh.ops.translate(bm, vec=(0, 0, d), verts=[g for g in r['geom'] if isinstance(g, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        if b: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=1, profile=0.5, affect='EDGES')
        return s.push(bm, color, Matrix.Translation((x, y, z)) @ Euler((rx, ry, 0)).to_matrix().to_4x4())
    def lathe(s, prof, color, x=0, y=0, z=0, seg=16):  # (yarıçap, yükseklik) profili
        bm = bmesh.new(); rings = []
        for r, h in prof: rings.append([bm.verts.new((r * math.cos(a * 2 * math.pi / seg), h, r * math.sin(a * 2 * math.pi / seg))) for a in range(seg)] if r > 1e-4 else [bm.verts.new((0, h, 0))])
        for A, B in zip(rings, rings[1:]):
            for i in range(seg):
                q = [A[i % len(A)], A[(i + 1) % len(A)], B[(i + 1) % len(B)], B[i % len(B)]]; u = []
                for v in q:
                    if v not in u: u.append(v)
                if len(u) > 2: bm.faces.new(u)
        for rg in (rings[0], rings[-1]):
            if len(rg) > 2: bm.faces.new(rg)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return s.push(bm, color, Matrix.Translation((x, y, z)))
    def blob(s, balls, color, voxel=0.06, tris=900, smooth=6, inflate=1.0):
        """Kürelerden organik gövde: voxel remesh + yumuşatma + decimate (Blender modifier zinciri)."""
        bm = bmesh.new()
        for x, y, z, r, *sc in balls:
            t = bmesh.new(); bmesh.ops.create_icosphere(t, subdivisions=3, radius=r * inflate); sc = sc or [1, 1, 1]
            bmesh.ops.transform(t, matrix=Matrix.Translation((x, y, z)) @ Matrix.Diagonal((*sc, 1)), verts=t.verts); me = bpy.data.meshes.new('t'); t.to_mesh(me); t.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
        me = bpy.data.meshes.new('blob'); bm.to_mesh(me); bm.free(); ob = bpy.data.objects.new('blob', me); bpy.context.collection.objects.link(ob)
        m = ob.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel
        m = ob.modifiers.new('s', 'SMOOTH'); m.factor = 0.5; m.iterations = smooth
        dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg); n = len(ev.to_mesh().loop_triangles) or sum(len(p.vertices) - 2 for p in ev.to_mesh().polygons); ev.to_mesh_clear()
        m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, tris / max(1, n))
        dg = bpy.context.evaluated_depsgraph_get(); out = bmesh.new(); out.from_object(ob, dg); bpy.data.objects.remove(ob); out.normal_update()
        return s.push(out, color)
    # ---- hazır yapı parçaları ----
    def tile_roof(s, w, d, y0, rise, color, over=0.35, rows=7, tw=0.44, a=0.10, ridge=None):
        half = w / 2; ang = math.atan2(rise, half); L = math.hypot(half, rise) + over
        for sd in (-1, 1):
            for r in range(rows):
                t = (r + 0.5) / rows; dist = L * (1 - t); n = max(2, round((d + 2 * over) / tw)); ww = (d + 2 * over) / n
                cx = sd * dist * math.cos(ang); cy = y0 + rise - dist * math.sin(ang)
                for i in range(n):
                    z = -d / 2 - over + ww * (i + 0.5); lift = 0.05 + R.uniform(0, 0.015)
                    s.box(L / rows * 1.12, 0.07, ww * 0.97, jit(color, a), cx + sd * math.sin(ang) * lift, cy + math.cos(ang) * lift, z, rz=-sd * (ang - 0.045), b=0)
            s.box(L, 0.05, d + 2 * over - 0.06, jit(color, 0) if 0 else 0x5b3a22, sd * L / 2 * math.cos(ang), y0 + rise - L / 2 * math.sin(ang) - 0.01, 0, rz=-sd * ang, b=0)
            for zz in (-1, 1): s.box(L + 0.05, 0.16, 0.08, ridge or 0xf5ead6, sd * L / 2 * math.cos(ang), y0 + rise - L / 2 * math.sin(ang) - 0.02, zz * (d / 2 + over), rz=-sd * ang, b=0.02)
        s.cyl(0.12, 0.12, d + 2 * over + 0.1, ridge or jit(color, 0.1), 0, y0 + rise + 0.07, 0, rx=math.pi / 2, seg=8)
    def plank_walls(s, w, h, d, color, rise=0, pw=0.36, a=0.07, base=0.3, corner=0xf5ead6):
        s.box(w - 0.06, h, d - 0.06, 0x4a3020, 0, h / 2, 0, b=0)
        for zz in (-1, 1):
            n = round(w / pw); p = w / n
            for i in range(n):
                x0 = -w / 2 + p * i + 0.012; x1 = x0 + p - 0.024; top = lambda x: h + rise * (1 - abs(x) / (w / 2))
                s.prism([(x0, base), (x1, base), (x1, base + 0.4), (x1, top(x1)), ((x0 + x1) / 2, top((x0 + x1) / 2)), (x0, top(x0)), (x0, base + 0.4)], 0.07, jit(color, a), 0, 0, zz * (d / 2))
        for xx in (-1, 1):
            n = round(d / pw); p = d / n
            for i in range(n): s.box(0.07, h - base, p - 0.024, jit(color, a), xx * w / 2, base + (h - base) / 2, -d / 2 + p * (i + 0.5), b=0, cuts=1)
            for zz in (-1, 1): s.box(0.2, h, 0.2, corner, xx * w / 2, h / 2, zz * d / 2, b=0.03)
        s.stones(w, d, base)
    def stucco_walls(s, w, h, d, color, rise=0, beam=0x7a4b2a, base=0.35):
        for i in range(4):  # duvar AO için yatay dilimlere bölünür
            pass
        s.prism([(-w / 2, 0), (w / 2, 0), (w / 2, base + 0.3), (w / 2, h), (0, h + rise), (-w / 2, h), (-w / 2, base + 0.3)] if rise else [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], d, color)
        for xx in (-1, 1):
            for zz in (-1, 1): s.box(0.2, h, 0.2, jit(beam, 0.08), xx * w / 2, h / 2, zz * d / 2, b=0.03, cuts=1)
        for zz in (-1, 1): s.box(w + 0.1, 0.18, 0.14, jit(beam, 0.08), 0, h, zz * d / 2, b=0.03)
        for xx in (-1, 1): s.box(0.14, 0.18, d + 0.1, jit(beam, 0.08), xx * w / 2, h, 0, b=0.03)
        if rise:
            s.box(0.16, rise * 0.85, 0.12, jit(beam, 0.08), 0, h + rise * 0.42, d / 2 + 0.01, b=0.02)
        s.stones(w, d, base)
    def stones(s, w, d, h=0.3, color=0xa39c90):
        for zz in (-1, 1):
            x = -w / 2 - 0.05
            while x < w / 2 + 0.05: ln = min(R.uniform(0.32, 0.55), w / 2 + 0.06 - x + 0.02); s.box(max(0.1, ln - 0.02), h * R.uniform(0.85, 1.1), 0.2, jit(color, 0.12), x + ln / 2, h / 2, zz * (d / 2 + 0.02), b=0.04); x += ln
        for xx in (-1, 1):
            z = -d / 2
            while z < d / 2: ln = min(R.uniform(0.32, 0.55), d / 2 - z + 0.02); s.box(0.2, h * R.uniform(0.85, 1.1), max(0.1, ln - 0.02), jit(color, 0.12), xx * (w / 2 + 0.02), h / 2, z + ln / 2, b=0.04); z += ln
    def window(s, x, y, z, w=0.7, h=0.75, ry=0, shutter=None, flowers=True, frame=0xffffff):
        O = s.M; s.M = O @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(ry, 4, 'Y')
        s.box(w, h, 0.06, 0x8fd0ee, 0, 0, 0.03, b=0); s.prism([(-w * .4, -h * .3), (-w * .1, -h * .3), (w * .35, h * .4), (w * .05, h * .4)], 0.02, 0xcdeefb, 0, 0, 0.065)
        for sx in (-1, 1): s.box(0.09, h + 0.12, 0.13, frame, sx * w / 2, 0, 0.05, b=0.02)
        for sy in (-1, 1): s.box(w + 0.18, 0.09, 0.13, frame, 0, sy * h / 2, 0.05, b=0.02)
        s.box(0.05, h, 0.1, frame, 0, 0, 0.05, b=0); s.box(w, 0.05, 0.1, frame, 0, 0, 0.05, b=0)
        if shutter is not None:
            for sx in (-1, 1):
                s.box(w * 0.48, h + 0.06, 0.06, shutter, sx * (w * 0.76 + 0.05), 0, 0.05, b=0.02)
                for k in (-1, 0, 1): s.box(w * 0.36, 0.05, 0.04, jit(shutter, 0.15), sx * (w * 0.76 + 0.05), k * h * 0.27, 0.085, b=0)
        if flowers:
            s.box(w + 0.16, 0.16, 0.22, 0x8a5a2e, 0, -h / 2 - 0.14, 0.16, b=0.03)
            for i in range(5): s.ball(0.085, [0xe8476a, 0xffc93c, 0xffffff, 0xff7aa8, 0xe8476a][i], -w / 2 + w * i / 4, -h / 2 - 0.02 + R.uniform(0, 0.05), 0.18, sub=1)
            s.box(w + 0.05, 0.08, 0.18, 0x4c9a3c, 0, -h / 2 - 0.06, 0.16, b=0.03)
        s.M = O
    def door(s, x, y, z, w=0.95, h=1.4, color=0x7a4b22, frame=0xf5ead6, arch=False):
        n = 4
        for i in range(n): s.box(w / n - 0.015, h, 0.08, jit(color, 0.12), x - w / 2 + w / n * (i + 0.5), y + h / 2, z + 0.02, b=0.01)
        for sx in (-1, 1): s.box(0.13, h + 0.1, 0.16, frame, x + sx * (w / 2 + 0.05), y + h / 2, z + 0.03, b=0.03)
        s.box(w + 0.32, 0.16, 0.18, frame, x, y + h + 0.05, z + 0.04, b=0.03); s.ball(0.05, 0xf2c14e, x + w * 0.33, y + h * 0.5, z + 0.1, sub=1)
        s.box(w + 0.4, 0.12, 0.4, 0xb3aa9b, x, 0.06, z + 0.2, b=0.03)
    def chimney(s, x, y, z, h=1.2, r=0.26, color=0xb5654a):
        rows = max(3, round(h / 0.2))
        for i in range(rows):
            for k in range(2):
                off = (0.5 if (i + k) % 2 else -0.5) * r * 0.1
                s.box(r * 2, h / rows * 0.9, r * 0.98, jit(color, 0.14), x + off, y + h * (i + 0.5) / rows, z + (k - 0.5) * r, b=0.015)
        s.box(r * 2.4, 0.12, r * 2.4, 0x8c8478, x, y + h + 0.04, z, b=0.03); s.cyl(r * 0.6, r * 0.55, 0.2, 0x4b4038, x, y + h + 0.16, z, seg=10)
    def sign(s, x, y, z, w=2.0, h=0.6, color=0x9a6233, frame=0x6b3f1d):
        s.box(w, h, 0.1, color, x, y, z, b=0.04); s.box(w + 0.1, 0.09, 0.16, frame, x, y + h / 2, z, b=0.03); s.box(w + 0.1, 0.09, 0.16, frame, x, y - h / 2, z, b=0.03)
    # ---- mesh + AO + paketleme ----
    def finish(s, ao=0.62, dist=0.9, ground=True, sharp=50, rays=40, grad=0.0):
        me = bpy.data.meshes.new(s.name); me.from_pydata(s.V, [], s.F); me.update()
        at = me.attributes.new('pc', 'FLOAT_COLOR', 'FACE'); at.data.foreach_set('color', np.array([(*c, 1) for c in s.C], dtype=np.float32).ravel())
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(sharp))
        ob = bpy.data.objects.new(s.name, me); bpy.context.collection.objects.link(ob)
        ob.modifiers.new('tri', 'TRIANGULATE'); wn = ob.modifiers.new('wn', 'WEIGHTED_NORMAL'); wn.keep_sharp = True; wn.weight = 80
        dg = bpy.context.evaluated_depsgraph_get(); m2 = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), depsgraph=dg); ob.modifiers.clear(); ob.data = m2
        nt = len(m2.polygons); nv = len(m2.vertices); co = np.empty(nv * 3, np.float32); m2.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
        li = np.empty(nt * 3, np.int32); m2.loops.foreach_get('vertex_index', li); nn = np.empty(nt * 9, np.float32); m2.corner_normals.foreach_get('vector', nn); nn = nn.reshape(-1, 3)
        fc = np.empty(nt * 4, np.float32); m2.attributes['pc'].data.foreach_get('color', fc); fc = np.repeat(fc.reshape(-1, 4)[:, :3], 3, 0)
        bvh = BVHTree.FromPolygons([tuple(v) for v in co], li.reshape(-1, 3).tolist()); dirs = []
        for i in range(rays): u = (i + 0.5) / rays; ph = i * 2.399963; r = math.sqrt(u); dirs.append((r * math.cos(ph), r * math.sin(ph), math.sqrt(1 - u)))
        # dışarıdan hiçbir ışının ulaşamadığı üçgenleri at (planka altı duvar, çatı altı vb.)
        tri = li.reshape(-1, 3); keep = np.ones(nt, bool); full = [Vector((math.sqrt(1 - z * z) * math.cos(i * 2.399963), z, math.sqrt(1 - z * z) * math.sin(i * 2.399963))) for i in range(64) for z in [1 - 2 * (i + .5) / 64]]
        for t in range(nt):
            A, B, C_ = (Vector(co[k]) for k in tri[t]); fn = (B - A).cross(C_ - A)
            if fn.length < 1e-10: keep[t] = False; continue
            area = fn.length / 2; fn.normalize(); vis = area > 0.22
            for w in () if vis else ((.34, .33, .33), (.9, .05, .05), (.05, .9, .05), (.05, .05, .9)):
                o_ = A * w[0] + B * w[1] + C_ * w[2] + fn * 0.004
                for d_ in full:
                    if d_.dot(fn) > 0.05 and not (ground and d_.y < -0.05) and bvh.ray_cast(o_, d_)[0] is None: vis = True; break
                if vis: break
            keep[t] = vis
        sel = np.nonzero(np.repeat(keep, 3))[0]
        key = {}; idx = []; P = []; N = []; Cc = []; cache = {}
        for l in sel:
            p = co[li[l]]; n = nn[l]; k = (*np.round(p, 4), *np.round(n * 24), *np.round(fc[l] * 255)); j = key.get(k)
            if j is None:
                j = len(P); key[k] = j; ak = k[:6]; o = cache.get(ak)
                if o is None:
                    nv_ = Vector(n); nv_.normalize(); t = nv_.orthogonal().normalized(); bt = nv_.cross(t); org = Vector(p) + nv_ * 0.012; occ = 0
                    for a, b, c in dirs:
                        dr = t * a + bt * b + nv_ * c; h = bvh.ray_cast(org, dr, dist)
                        dd = h[3] if h[0] is not None else None
                        if ground and dr.y < -1e-3: g = org.y / -dr.y; dd = g if g < dist and (dd is None or g < dd) else dd
                        if dd is not None: occ += 1 - (max(dd, 0) / dist) * 0.7
                    o = 1 - ao * occ / rays; cache[ak] = o
                P.append(p); N.append(n); Cc.append((np.asarray(fc[l]) ** 2.2 * o) ** (1 / 2.2))
            idx.append(j)
        P = np.array(P); N = np.array(N); Cc = np.clip(np.array(Cc), 0, 1); s.P, s.N, s.Cc, s.I = P, N, Cc, np.array(idx)
        ca = m2.color_attributes.new('Color', 'BYTE_COLOR', 'CORNER'); lin = np.ones((nt * 3, 4), np.float32); lin[sel, :3] = Cc[s.I] ** 2.2; ca.data.foreach_set('color', lin.ravel())
        ob.rotation_euler = (math.pi / 2, 0, 0); s.ob = ob; return s
def pack(models, path):
    meta = {}; buf = bytearray()
    for m in models:
        lo = m.P.min(0); hi = m.P.max(0); sc = np.maximum((hi - lo) / 65535, 1e-9); n = len(m.P)
        q = np.round((m.P - lo) / sc).astype('<u2'); nq = np.round(np.clip(m.N, -1, 1) * 127).astype('i1'); c = np.round(m.Cc * 255).astype('u1')
        meta[m.name] = [len(buf), n, len(m.I), [round(float(v), 5) for v in lo], [float('%.7g' % v) for v in sc]]
        for a in (q, m.I.astype('<u2'), nq, c): buf += a.tobytes()
        if len(buf) % 2: buf += b'\0'
        assert n < 65536
    open(path, 'w').write(json.dumps({'m': meta, 'b': base64.b64encode(bytes(buf)).decode()}, separators=(',', ':')))
    print('paket', len(buf) // 1024, 'KB', sum(len(m.I) // 3 for m in models), 'üçgen'); return meta
