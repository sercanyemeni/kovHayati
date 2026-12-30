import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
bpy.ops.wm.read_factory_settings(use_empty=True)
OUT = []; ONLY = set(sys.argv[1].split(',')) if len(sys.argv) > 1 and sys.argv[1] else None
def model(name, **kw):
    def deco(fn):
        if ONLY and name not in ONLY: return fn
        R.seed(name); m = Model(name); fn(m); m.finish(**kw); OUT.append(m); print(f'{name:14s} {len(m.I)//3:6d} üçgen {len(m.P):6d} köşe'); return fn
    return deco
pi = math.pi
WOOD, WD, CREAM = 0xb5773f, 0x7d4a1f, 0xf5ead6
# ================= BİNALAR (ön yüz +z) =================
@model('factory')
def _(m):
    m.stucco_walls(4.2, 2.6, 3.2, 0xf8dfb4, rise=1.25); m.tile_roof(4.2, 3.2, 2.62, 1.3, 0xd9512c); m.door(0, 0, 1.62, 1.15, 1.45, 0x8a5428, arch=True)
    m.window(-1.45, 1.35, 1.6, 0.7, 0.8, shutter=0x3f8f5a); m.window(1.45, 1.35, 1.6, 0.7, 0.8, shutter=0x3f8f5a)
    for z in (-0.8, 0.8): m.window(2.1, 1.4, z, 0.7, 0.8, ry=pi / 2); m.window(-2.1, 1.4, z, 0.7, 0.8, ry=-pi / 2)
    m.chimney(1.35, 2.7, -0.8, 1.35, 0.3); m.sign(0, 2.35, 1.78, 2.1, 0.62, 0xffe9b0)
    m.prism([(-0.5, -0.2), (0.5, -0.2), (0.5, 0.12), (-0.5, 0.24)], 0.14, 0xffc22e, 0, 2.34, 1.86, b=0.03)
    for x, y, r in ((-0.25, 0, .07), (0.1, 0.02, .09), (0.34, -0.06, .06)): m.cyl(r, r, 0.03, 0xe39a10, x, 2.33 + y, 1.94, rx=pi / 2, seg=8)
    m.cyl(0.42, 0.42, 1.0, 0xc7ced3, -2.55, 0.62, -1.0, seg=14, b=0.05); m.cyl(0.3, 0.44, 0.0 + 0.12, 0xaab3b9, -2.55, 0.06, -1.0, seg=14); m.ball(0.42, 0xd9dfe3, -2.55, 1.1, -1.0, sy=0.45)
@model('bakery')
def _(m):
    m.stucco_walls(4.4, 2.4, 3.0, 0xffe3ea, rise=1.2, beam=0xffffff); m.tile_roof(4.4, 3.0, 2.42, 1.25, 0xea5a8c, ridge=0xffffff); m.door(0, 0, 1.52, 1.0, 1.35, 0x7b3f55, frame=0xffffff)
    m.window(-1.45, 1.25, 1.5, 0.85, 0.85, shutter=0xf08cb0); m.window(1.45, 1.25, 1.5, 0.85, 0.85, shutter=0xf08cb0)
    m.window(2.2, 1.3, 0, 0.8, 0.8, ry=pi / 2, shutter=0xf08cb0); m.window(-2.2, 1.3, 0, 0.8, 0.8, ry=-pi / 2, shutter=0xf08cb0); m.chimney(-1.5, 2.5, -0.7, 1.35, 0.28, 0xc98a6a)
    for i in range(10): m.box(0.24, 0.05, 0.8, 0xffffff if i % 2 else 0xea5a8c, -1.08 + i * 0.24, 1.68, 1.85, rx=0.42, b=0)
    m.cyl(0.42, 0.42, 0.24, 0xf3d9a4, 0, 2.45, 1.75, rx=0, seg=16, b=0.03); m.cyl(0.43, 0.43, 0.12, 0xf48fb1, 0, 2.62, 1.75, seg=16, b=0.03); m.ball(0.12, 0xe53935, 0, 2.76, 1.75)
    for i in range(8): m.ball(0.07, 0xffffff, 0.34 * math.cos(i * pi / 4), 2.7, 1.75 + 0.34 * math.sin(i * pi / 4), sub=1)
def mill_body(m, r0, r1, h, wall, roofc):
    n = 7
    for i in range(n):
        a = r0 + (r1 - r0) * i / n; b = r0 + (r1 - r0) * (i + 1) / n; seg = 14
        for k in range(seg):
            th = 2 * pi * (k + (0.5 if i % 2 else 0)) / seg; rr = (a + b) / 2; m.box(2 * pi * rr / seg * 0.97, h / n * 0.96, 0.16, jit(wall if i else 0xa39c90, 0.06 if i else 0.1), rr * math.sin(th) * 0.97, h * (i + 0.5) / n, rr * math.cos(th) * 0.97, ry=th, rx=-math.atan2(r0 - r1, h), b=0.025)
    m.cyl(r0 * 0.93, r1 * 0.93, h, 0x8a7a68, 0, h / 2, 0, seg=14); m.cyl(r1 * 1.22, r1 * 1.16, 0.16, WD, 0, h + 0.04, 0, seg=14, b=0.03)
    rows = 5; H = r1 * 1.25
    for i in range(rows):
        ra = r1 * 1.25 * (1 - i / rows); rb = r1 * 1.25 * (1 - (i + 1) / rows); seg = max(6, 14 - i * 2)
        for k in range(seg):
            th = 2 * pi * (k + i * 0.5) / seg; rr = (ra + rb) / 2; m.box(2 * pi * ra / seg * 0.98, 0.07, math.hypot(ra - rb, H / rows) * 1.15, jit(roofc, 0.1), rr * math.sin(th), h + 0.1 + H * (i + 0.5) / rows, rr * math.cos(th), ry=th, rx=math.atan2(H / rows, ra - rb), b=0)
    m.ball(0.13, 0xf2c14e, 0, h + 0.15 + H, 0, sub=1)
@model('mill')
def _(m):
    mill_body(m, 1.6, 1.2, 3.4, 0xf1e5d0, 0xc9402e); m.door(0, 0, 1.66, 0.8, 1.3, 0x8a5428); m.window(0, 2.05, 1.42, 0.5, 0.5, flowers=False); m.cyl(0.14, 0.14, 0.7, 0x5d4037, 0, 2.9, 1.45, rx=pi / 2, seg=8)
    for x, z, c in ((1.5, 1.1, 0xe9dcc0), (1.85, 0.75, 0xdccaa5), (1.6, 0.9, 0xe9dcc0)): m.ball(0.3, c, x, 0.27 if z != 0.9 else 0.72, z, sy=0.95, bump=0.15, seed=x)
@model('sail')  # tek kanat; +y yönünde
def _(m):
    m.box(0.1, 2.5, 0.09, 0x8d6e63, -0.18, 1.3, 0, b=0.02)
    for i in range(7): m.box(0.62, 0.05, 0.05, 0x8d6e63, 0.12, 0.35 + i * 0.35, 0.02, b=0)
    for i in range(3): m.box(0.52, 0.66, 0.03, jit(0xfdf8ea, 0.03), 0.14, 0.52 + i * 0.7 + 0.18, 0.05, b=0)
    m.box(0.05, 2.3, 0.05, 0x8d6e63, 0.42, 1.35, 0.02, b=0)
@model('coophouse')
def _(m):
    for x in (-0.75, 0.75):
        for z in (-0.6, 0.6): m.box(0.16, 0.4, 0.16, WD, x, 0.2, z, b=0.03)
    O = m.M; m.M = O @ Matrix.Translation((0, 0.35, 0)); m.box(1.9, 0.1, 1.7, WD, 0, 0, 0)
    m.box(1.7, 1.0, 1.5, 0x4a2018, 0, 0.5, 0, b=0)
    for zz in (-1, 1):
        for i in range(6): x = -0.75 + i * 0.3; m.prism([(x - .14, 0), (x + .14, 0), (x + .14, 1.0 + .6 * (1 - abs(x + .14) / .9)), (x - .14, 1.0 + .6 * (1 - abs(x - .14) / .9))], 0.06, jit(0xd8432f, 0.08), 0, 0, zz * 0.77)
    for xx in (-1, 1):
        for i in range(5): m.box(0.06, 1.0, 0.29, jit(0xd8432f, 0.08), xx * 0.88, 0.5, -0.62 + i * 0.31, b=0, cuts=1)
        for zz in (-1, 1): m.box(0.13, 1.0, 0.13, CREAM, xx * 0.88, 0.5, zz * 0.77, b=0.02)
    m.tile_roof(1.8, 1.5, 1.0, 0.62, 0x7a5236, over=0.22, rows=5, tw=0.36); m.cyl(0.3, 0.3, 0.06, 0x2c1a12, 0, 0.45, 0.8, rx=pi / 2, seg=14); m.box(0.6, 0.45, 0.04, 0x2c1a12, 0, 0.22, 0.8, b=0)
    m.box(0.6, 0.06, 1.0, WOOD, 0, -0.14, 1.2, rx=0.36, b=0.02)
    for i in range(4): m.box(0.6, 0.05, 0.05, WD, 0, -0.02 - i * 0.075, 0.95 + i * 0.2, b=0)
    m.window(0, 1.05, 0.78, 0.36, 0.34, flowers=False); m.M = O
@model('barn')
def _(m):
    m.plank_walls(3.2, 1.9, 2.4, 0xcf3a2c, rise=1.0); m.tile_roof(3.2, 2.4, 1.92, 1.05, 0x6b4a38, over=0.3, rows=6)
    for x in (-0.48, 0.48):
        m.box(0.92, 1.5, 0.08, 0xb52f22, x, 0.78, 1.26, b=0.02)
        for yy in (0.08, 1.46): m.box(0.92, 0.12, 0.06, CREAM, x, yy, 1.32, b=0)
        for s in (-1, 1): m.box(0.1, 1.5, 0.06, CREAM, x + s * 0.41, 0.78, 1.32, b=0); m.box(0.1, 1.55, 0.05, CREAM, x, 0.78, 1.315, rz=s * 0.49, b=0)
    m.cyl(0.36, 0.36, 0.08, CREAM, 0, 2.2, 1.24, rx=pi / 2, seg=16); m.cyl(0.27, 0.27, 0.1, 0x3b241c, 0, 2.2, 1.25, rx=pi / 2, seg=16)
    m.cyl(0.55, 0.55, 2.7, 0xcfd6da, 2.35, 1.35, -0.4, seg=16, b=0.03)
    for i in range(5): m.cyl(0.58, 0.58, 0.07, 0xa9b3b9, 2.35, 0.3 + i * 0.55, -0.4, seg=16)
    m.ball(0.56, 0xdfe5e8, 2.35, 2.7, -0.4, sy=0.7)
@model('house')
def _(m):
    m.stucco_walls(4.4, 2.5, 3.6, 0xfff3d9, rise=1.55); m.tile_roof(4.4, 3.6, 2.52, 1.6, 0xb8472f, rows=8); m.door(0, 0, 1.82, 1.0, 1.5, 0x2f7d6b)
    for x in (-1.45, 1.45): m.window(x, 1.4, 1.8, 0.8, 0.9, shutter=0x2f8f7b)
    m.window(0, 3.0, 1.85, 0.6, 0.6, shutter=0x2f8f7b)
    for z in (-0.9, 0.9): m.window(2.2, 1.4, z, 0.75, 0.85, ry=pi / 2); m.window(-2.2, 1.4, z, 0.75, 0.85, ry=-pi / 2)
    m.chimney(-1.3, 3.0, -0.6, 1.4, 0.3)
    for i in range(8): m.box(0.36, 0.09, 1.6, jit(WOOD, 0.1), -1.26 + i * 0.36, 0.22, 2.7, b=0.02)
    for x in (-1.35, 1.35): m.box(0.14, 2.0, 0.14, CREAM, x, 1.2, 3.4, b=0.03)
    for i in range(8): m.box(0.37, 0.07, 1.85, jit(0xb8472f, 0.1), -1.3 + i * 0.37, 2.35, 2.65, rx=0.22, b=0)
@model('juice')
def _(m):
    m.plank_walls(4.2, 2.4, 3.0, 0xf2a93b, rise=1.2); m.tile_roof(4.2, 3.0, 2.42, 1.25, 0x4f9d4a); m.door(0, 0, 1.55, 1.05, 1.35, 0x6b3f1d)
    for x in (-1.45, 1.45): m.window(x, 1.3, 1.53, 0.75, 0.8, shutter=0x4f9d4a)
    m.sign(0, 2.2, 1.72, 2.0, 0.6, 0xfff3d9); m.ball(0.3, 0xe23b2e, 0, 2.25, 1.86, sy=0.92, sz=0.7); m.cyl(0.03, 0.03, 0.2, WD, 0.02, 2.58, 1.86, seg=6); m.ball(0.12, 0x5fb648, 0.14, 2.6, 1.86, sy=0.35, sz=0.6, sub=1)
    for i, x in enumerate((-2.55, -2.55)):  # meşe fıçılar
        z = -0.9 + i * 0.95; m.lathe([(0.34, 0), (0.43, 0.3), (0.45, 0.5), (0.43, 0.7), (0.34, 1.0)], jit(0xa86a34, 0.05), x, 0.02, z, seg=14)
        for h, r in ((0.15, 0.4), (0.38, 0.455), (0.62, 0.455), (0.85, 0.4)): m.cyl(r, r, 0.06, 0x5c6166, x, h + 0.02, z, seg=14)
    m.cyl(0.5, 0.5, 1.7, 0xc9d1d6, 2.6, 0.95, -0.7, seg=16, b=0.05); m.ball(0.5, 0xdfe6ea, 2.6, 1.8, -0.7, sy=0.5); m.cyl(0.07, 0.07, 0.9, 0x9aa5ac, 2.2, 1.9, -0.7, rz=pi / 2, seg=8)
@model('weave')
def _(m):
    m.stucco_walls(4.2, 2.5, 3.0, 0xdbe6f5, rise=1.2, beam=0x5f4632); m.tile_roof(4.2, 3.0, 2.52, 1.25, 0x5468b0); m.door(0, 0, 1.52, 1.05, 1.4, 0x3a4a86)
    for x in (-1.45, 1.45): m.window(x, 1.35, 1.5, 0.8, 0.85, shutter=0x5468b0)
    m.sign(0, 2.3, 1.7, 2.1, 0.62, 0xffffff)
    for x, c in ((-0.55, 0xe8476a), (0, 0xffc93c), (0.55, 0x3aa6b9)):
        m.ball(0.24, c, x, 2.32, 1.82, sz=0.8)
        for k in range(3): m.cyl(0.245, 0.245, 0.03, jit(c, 0.2), x, 2.32, 1.82, rx=0.6 + k * 0.5, rz=k * 0.8, seg=12)
    for x in (-2.8, 2.8):
        pass
    for z in (-1.0, 1.0): m.box(0.1, 1.9, 0.1, WD, 2.75, 0.95, z, b=0.02)
    m.cyl(0.03, 0.03, 2.1, WD, 2.75, 1.8, 0, rx=pi / 2, seg=6)
    for i, c in enumerate((0xe8476a, 0xffc93c, 0x3aa6b9, 0xf48fb1)): m.box(0.06, 0.95, 0.4, c, 2.75, 1.34, -0.72 + i * 0.48, b=0.02, cuts=2)
@model('cannery')
def _(m):
    m.plank_walls(4.4, 2.4, 3.2, 0x4fa3c7, rise=1.15); m.tile_roof(4.4, 3.2, 2.42, 1.2, 0x6e7f8d); m.door(0, 0, 1.65, 1.15, 1.35, 0xf5ead6, frame=0xffffff)
    for x in (-1.5, 1.5): m.window(x, 1.3, 1.63, 0.8, 0.8, shutter=0xffffff)
    m.sign(0, 2.2, 1.82, 2.2, 0.66, 0xffffff, 0x2f6f8f); m.ball(0.36, 0xff8a5c, -0.06, 2.2, 1.93, sx=1.3, sy=0.62, sz=0.4); m.prism([(0.35, 0), (0.72, 0.24), (0.64, 0), (0.72, -0.24)], 0.1, 0xff8a5c, 0, 2.2, 1.93, b=0.02); m.ball(0.05, 0x222222, -0.34, 2.26, 2.05, sub=1)
    m.chimney(-1.4, 2.5, -0.8, 1.4, 0.28, 0x9b9389)
    for i in range(3): m.lathe([(0.3, 0), (0.38, 0.3), (0.38, 0.5), (0.3, 0.8)], jit(0x9b6a3a, 0.06), 2.75, 0.02, -1.0 + i * 0.8, seg=12)
    for k in range(3):  # can simidi
        pass
    for i in range(12): a = i * pi / 6; m.box(0.2, 0.14, 0.12, 0xe53935 if (i // 3) % 2 else 0xffffff, 2.26, 1.55 + 0.32 * math.cos(a), 0.32 * math.sin(a), rx=a, ry=0, b=0.03) if False else m.ball(0.1, 0xe53935 if (i // 3) % 2 else 0xffffff, 2.3, 1.6 + 0.32 * math.cos(a), 0.32 * math.sin(a), sub=1)
@model('lighthouse')
def _(m):
    m.stones(2.6, 2.6, 0.5); m.box(2.5, 0.5, 2.5, 0x9a9388, 0, 0.25, 0, b=0.05); n = 8
    for i in range(n): a = 1.05 - i * 0.05; m.cyl(a, a - 0.05, 0.82, 0xe23b2e if i % 2 else 0xfdf8f0, 0, 0.9 + i * 0.8, 0, seg=18)
    m.cyl(1.0, 1.0, 0.14, 0x4a4f55, 0, 7.0, 0, seg=18, b=0.03); m.cyl(0.5, 0.5, 0.8, 0xfff2a8, 0, 7.45, 0, seg=12)
    for i in range(10): a = i * pi / 5; m.cyl(0.025, 0.025, 0.5, 0x4a4f55, 0.92 * math.cos(a), 7.3, 0.92 * math.sin(a), seg=5)
    for i in range(6): a = i * pi / 3; m.box(0.07, 0.8, 0.07, 0x4a4f55, 0.55 * math.cos(a), 7.45, 0.55 * math.sin(a), b=0)
    m.cyl(0.8, 0.05, 0.7, 0xc9402e, 0, 8.2, 0, seg=14); m.ball(0.1, 0xf2c14e, 0, 8.6, 0, sub=1); m.door(0, 0.5, 1.08, 0.7, 1.2, 0x2f6f8f); m.window(0, 3.6, 0.95, 0.4, 0.5, flowers=False); m.window(0, 5.2, 0.85, 0.4, 0.5, flowers=False)
# ================= TEZGÂH, RAF, YEMLİK =================
def crate(m, x, y, z, w, h, d, c=0xc58a4a):
    m.box(w - .06, 0.05, d - .06, jit(c), x, y + 0.05, z, b=0)
    for k in range(3):
        for sz in (-1, 1): m.box(w, h / 3 - 0.03, 0.05, jit(c, 0.1), x, y + h * (k + 0.5) / 3, z + sz * d / 2, b=0)
        for sx in (-1, 1): m.box(0.05, h / 3 - 0.03, d, jit(c, 0.1), x + sx * w / 2, y + h * (k + 0.5) / 3, z, b=0)
    for sx in (-1, 1):
        for sz in (-1, 1): m.box(0.09, h + 0.03, 0.09, jit(c, 0.1), x + sx * w / 2, y + h / 2, z + sz * d / 2, b=0)
def stall(m, a, b, n):
    """Pazar tezgâhı: solda n eşit bölmeli sergi (8.4 br), sağda kasa. Müşteri +z tarafında."""
    L, X0, X1 = 9.3, -4.65, 3.75; w = (X1 - X0) / n; P = 24
    m.box(L - 0.1, 0.12, 1.5, WD, 0, 0.06, 0, b=0.02)
    for i in range(P):
        x = -L / 2 + L / P * (i + .5)
        for sz in (-1, 1): m.box(L / P - 0.015, 0.8, 0.08, jit(WOOD, 0.08), x, 0.5, sz * 0.74, b=0.015, cuts=1)
    for x in (-1, 1): m.box(0.1, 0.8, 1.44, jit(WOOD, 0.08), x * (L / 2 - 0.05), 0.5, 0, b=0.02)
    m.box(L + 0.1, 0.09, 1.72, 0xe3c08a, 0, 0.94, 0, b=0.03)  # tabla
    for i in range(n): m.box(w - 0.12, 0.02, 1.46, [0xf6e7c4, 0xefdcb2][i % 2], X0 + w * (i + .5), 0.992, 0, b=0)
    for i in range(n + 1): m.box(0.1, 0.24, 1.6, jit(WD), X0 + w * i + (0.05 if i == 0 else 0), 1.08, 0, b=0.025)
    for sz in (-1, 1): m.box(X1 - X0, 0.2, 0.09, jit(WD), (X0 + X1) / 2, 1.06, sz * 0.79, b=0.025)
    k = 31
    for i in range(k):  # çizgili etek
        x = -L / 2 + L / k * (i + .5); c = a if i % 2 else b
        for sz in (-1, 1): m.box(L / k, 0.24, 0.04, c, x, 0.8, sz * 0.87, rx=-sz * 0.1, b=0); m.ball(L / k / 2, c, x, 0.68, sz * 0.885, sz=0.18, sub=1)
    for i in range(n):  # müşteri tarafında ürün tabelası (simgeyi oyun basar)
        m.box(0.74, 0.62, 0.05, WD, X0 + w * (i + .5), 0.5, 0.97, rx=-0.42, b=0.02); m.box(0.64, 0.52, 0.03, 0xfff6dc, X0 + w * (i + .5), 0.514, 1.0, rx=-0.42, b=0)
    x = 4.2  # kasa
    m.box(0.62, 0.14, 0.62, 0x465460, x, 1.06, 0, b=0.03); m.box(0.6, 0.34, 0.42, 0x5b6b78, x, 1.28, -0.08, b=0.05); m.box(0.46, 0.05, 0.3, 0x8fd0ee, x, 1.42, 0.12, rx=0.6); m.box(0.16, 0.2, 0.05, 0x465460, x, 1.52, -0.2, b=0.01); m.box(0.4, 0.2, 0.06, 0xb8f08a, x, 1.68, -0.2, b=0.02)
    x, z = 5.02, 0.35  # şemsiye
    m.cyl(0.3, 0.34, 0.16, 0x9a948a, x, 0.08, z, seg=12); m.cyl(0.05, 0.05, 2.75, CREAM, x, 1.4, z, seg=8); m.ball(0.09, 0xf2c14e, x, 2.92, z, sub=1)
    bm = bmesh.new(); N = 16; top = bm.verts.new((x, 2.85, z)); r1 = [bm.verts.new((x + 1.15 * math.cos(t * 2 * pi / N), 2.36, z + 1.15 * math.sin(t * 2 * pi / N))) for t in range(N)]; r2 = [bm.verts.new((v.co.x, 2.2, v.co.z)) for v in r1]
    for t in range(N): u = (t + 1) % N; bm.faces.new((top, r1[u], r1[t])); bm.faces.new((r1[t], r1[u], r2[u], r2[t]))
    m.push(bm, lambda c, nn: a if int((math.atan2(c.z - z, c.x - x) % (2 * pi)) / (2 * pi) * N) % 4 < 2 else b)
@model('stall')
def _(m): stall(m, 0xe53935, 0xffffff, 7)
@model('stall2')
def _(m): stall(m, 0x2f7fd1, 0xffffff, 6)
@model('shelf')
def _(m):
    for i in range(4): m.box(1.3, 0.08, 0.28, jit(WOOD, 0.1), 0, 0.76, -0.45 + i * 0.3, b=0.02)
    for x in (-0.55, 0.55):
        for z in (-0.48, 0.48): m.box(0.12, 0.74, 0.12, jit(WD), x, 0.37, z, b=0.02)
        m.box(0.08, 0.1, 1.0, jit(WD), x, 0.62, 0, b=0)
    for i in range(3): m.box(1.1, 0.05, 0.28, jit(WOOD, 0.1), 0, 0.25, -0.32 + i * 0.32, b=0)
@model('trough')  # z boyunca 2.6
def _(m):
    for x in (-1, 1): m.box(0.1, 0.5, 2.6, jit(WOOD), x * 0.45, 0.36, 0, rz=-x * 0.16, b=0.03, cuts=1)
    for z in (-1, 1): m.box(0.9, 0.5, 0.1, jit(WOOD), 0, 0.36, z * 1.26, b=0.03); m.box(1.15, 0.12, 0.14, WD, 0, 0.12, z * 0.95, b=0.03)
    m.box(0.8, 0.1, 2.45, 0xd9a93c, 0, 0.5, 0, b=0)
    for i in range(16): m.ball(0.1, jit(0xe8b93f, 0.12), R.uniform(-.3, .3), 0.54, R.uniform(-1.1, 1.1), sy=0.5, sub=1)
@model('gate')
def _(m):
    for x in (-1.9, 1.9): m.box(0.34, 2.7, 0.34, jit(WD), x, 1.35, 0, b=0.05, cuts=2); m.box(0.5, 0.2, 0.5, 0xa39c90, x, 0.1, 0, b=0.04)
    m.box(4.7, 0.26, 0.3, WD, 0, 2.75, 0, b=0.05); m.box(3.0, 0.62, 0.14, 0xc58a4a, 0, 2.28, 0, b=0.04)
    for sx in (-1, 1): m.box(0.9, 0.14, 0.14, WD, sx * 1.55, 2.4, 0, rz=sx * 0.8, b=0.02); m.ball(0.2, 0xffd84d, sx * 1.9, 3.0, 0)
# ================= DOĞA =================
def foliage(m, balls, c1, c2, vox=0.13, tris=700, amp=0.16):
    def col(c, n):
        k = max(0, min(1, (n.y * 0.55 + 0.45) * 0.75 + 0.35 * noise.noise(c * 1.7) + 0.05)); a, b = hexc(c1), hexc(c2); return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))
    out = []
    for x, y, z, r in balls:
        out.append((x, y, z, r))
        for i in range(13):
            u = R.uniform(-0.5, 1); th = R.uniform(0, 2 * pi); q = math.sqrt(1 - u * u); out.append((x + r * .86 * q * math.cos(th), y + r * .86 * u, z + r * .86 * q * math.sin(th), r * R.uniform(.34, .5)))
    m.blob(out, col, voxel=vox * .75, tris=int(tris * 1.25), smooth=0)
def trunk(m, r, h, c=0x7a4e2c):
    m.lathe([(r * 1.9, 0), (r * 1.25, 0.12), (r, 0.4), (r * .85, h * .7), (r * .7, h)], c, seg=9)
    for i in range(4): a = i * pi / 2 + 0.4; m.cyl(r * .5, r * .15, r * 2.4, c, math.cos(a) * r * 1.4, r * .35, math.sin(a) * r * 1.4, rz=-math.cos(a) * 1.25, rx=math.sin(a) * 1.25, seg=6)
@model('oak', dist=1.4)
def _(m): trunk(m, 0.2, 1.6); foliage(m, [(0, 2.3, 0, 1.0), (0.65, 2.0, 0.3, 0.65), (-0.65, 2.1, -0.2, 0.68), (0.1, 2.9, -0.1, 0.65), (-0.1, 2.0, 0.7, 0.55)], 0x2f7d2c, 0x86cf4a, tris=1100)
@model('oak2', dist=1.4)
def _(m): trunk(m, 0.17, 1.5); foliage(m, [(0, 2.2, 0, 0.85), (0.1, 3.0, 0, 0.7), (0, 3.65, 0.05, 0.42), (0.45, 2.1, -0.3, 0.5)], 0x2c8038, 0x74c95a, tris=900)
@model('pine', dist=1.2)
def _(m):
    trunk(m, 0.16, 1.2)
    for i in range(5):
        r = 1.15 - i * 0.2; y = 0.95 + i * 0.6; n = 11; bm = bmesh.new(); top = bm.verts.new((0, y + 0.95, 0)); ring = []; mid = []
        for k in range(n * 2): a = k * pi / n + i * .3; q = r * (1 if k % 2 else 0.76); ring.append(bm.verts.new((q * math.cos(a), y - (0.12 if k % 2 else 0), q * math.sin(a)))); mid.append(bm.verts.new((q * .45 * math.cos(a), y + .5, q * .45 * math.sin(a))))
        N = n * 2
        for k in range(N): j = (k + 1) % N; bm.faces.new((ring[k], mid[k], mid[j], ring[j])); bm.faces.new((mid[k], top, mid[j]))
        bm.faces.new(ring[::1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.push(bm, lambda c, nn, i=i: jit([0x1f6b45, 0x257750, 0x2c8358, 0x349060, 0x3f9d6a][i], 0.07))
@model('appletree', dist=1.3)
def _(m): trunk(m, 0.15, 1.15, 0x8a5a34); foliage(m, [(0, 1.7, 0, 0.78), (0.42, 1.55, 0.2, 0.5), (-0.42, 1.6, -0.15, 0.52), (0.05, 2.15, 0, 0.5), (0, 1.5, -.42, .42)], 0x3a8a30, 0x9bd64f, vox=0.12, tris=620)
@model('apples', ground=False)
def _(m):  # elmalar tacın dış yüzeyine oturur; çoğu yukarıdan bakan kameranın göreceği tarafta
    crown = [(0, 1.7, 0, 0.78), (0.42, 1.55, 0.2, 0.5), (-0.42, 1.6, -0.15, 0.52), (0.05, 2.15, 0, 0.5), (0, 1.5, -.42, .42)]
    for k in range(16):
        up = 0.95 - 1.15 * (k + 0.5) / 16; a = k * 2.39996; h = math.sqrt(1 - up * up); d = (h * math.cos(a), up, h * math.sin(a)); best = 0
        for x, y, z, r in crown:  # merkezden bu yöne giden ışının en dıştaki küreden çıkışı
            ox, oy, oz = -x, 1.75 - y, -z; b = ox * d[0] + oy * d[1] + oz * d[2]; c = ox * ox + oy * oy + oz * oz - r * r; q = b * b - c
            if q > 0: best = max(best, -b + math.sqrt(q))
        t = best * 1.06 + 0.03; m.ball(0.14, jit(0xe2352b, 0.08), d[0] * t, 1.75 + d[1] * t, d[2] * t, sub=1, sy=0.94)
@model('bush')
def _(m): foliage(m, [(0, 0.42, 0, 0.6), (0.5, 0.35, 0.2, 0.42), (-0.45, 0.33, -0.12, 0.4)], 0x2f7d2c, 0x7cc64c, tris=420)
@model('rock')
def _(m): m.ball(0.5, lambda c, n: jit(0xaaa79f if n.y > 0.3 else 0x8d8b86, 0.05), 0, 0.2, 0, sy=0.7, bump=0.7, sub=2); m.ball(0.24, 0x9a978f, 0.5, 0.1, 0.25, sy=0.75, bump=0.6, seed=3)
@model('hay')
def _(m):
    m.cyl(0.62, 0.62, 1.2, 0xe9bd4e, 0, 0.6, 0, rz=pi / 2, seg=20, b=0.06)
    for sx in (-1, 1):
        for r in (0.5, 0.36, 0.2): m.cyl(r, r, 0.03, jit([0xd9a63a, 0xefca68][int(r * 100) % 2], 0.05), sx * (0.6 + (0.55 - r) * 0.05), 0.6, 0, rz=pi / 2, seg=16)
    for x in (-0.3, 0.3): m.cyl(0.635, 0.635, 0.05, 0xb77b2a, x, 0.6, 0, rz=pi / 2, seg=20)
@model('sack')
def _(m):
    m.blob([(0, 0.32, 0, 0.36, 1, .95, .85), (0, 0.62, 0, 0.27), (0, 0.85, 0, 0.15), (0, 1.02, 0, 0.2, 1, .6, 1)], 0xc19a68, voxel=0.05, tris=360, smooth=3); m.cyl(0.17, 0.17, 0.06, 0x7d5a30, 0, 0.88, 0, seg=10)
@model('well')
def _(m):
    for i in range(4):
        for k in range(12): a = 2 * pi * (k + (i % 2) / 2) / 12; m.box(0.42, 0.21, 0.24, jit(0xa9a296, 0.12), 0.8 * math.sin(a), 0.11 + i * 0.21, 0.8 * math.cos(a), ry=a, b=0.035)
    m.cyl(0.7, 0.7, 0.05, 0x2f7ea8, 0, 0.6, 0, seg=14)
    for x in (-0.85, 0.85): m.box(0.13, 2.0, 0.13, WD, x, 1.4, 0, b=0.02)
    m.tile_roof(1.0, 2.0, 2.2, 0.5, 0xc9402e, over=0.2, rows=4) if False else None
    O = m.M; m.M = O @ Matrix.Rotation(pi / 2, 4, 'Y'); m.tile_roof(1.5, 1.9, 2.3, 0.6, 0xc9402e, over=0.15, rows=4); m.M = O
    m.cyl(0.07, 0.07, 1.7, WOOD, 0, 1.9, 0, rz=pi / 2, seg=8); m.cyl(0.02, 0.02, 0.7, 0xd9c7a3, 0, 1.55, 0, seg=5); m.cyl(0.14, 0.18, 0.26, 0x8a5a2e, 0, 1.12, 0, seg=10)
@model('lamp')
def _(m): m.cyl(0.13, 0.08, 0.3, 0x3b4147, 0, 0.15, 0, seg=8); m.cyl(0.05, 0.05, 2.4, 0x3b4147, 0, 1.3, 0, seg=8); m.box(0.32, 0.38, 0.32, 0xfff0a8, 0, 2.62, 0, b=0.04); m.cyl(0.28, 0.02, 0.24, 0x3b4147, 0, 2.93, 0, seg=8); m.box(0.38, 0.06, 0.38, 0x3b4147, 0, 2.42, 0)
@model('crates')
def _(m):
    crate(m, 0, 0, 0, 0.9, 0.55, 0.7); crate(m, 1.0, 0, 0.1, 0.8, 0.5, 0.7); crate(m, 0.45, 0.56, 0, 0.85, 0.5, 0.65)
    for i in range(9): m.ball(0.13, jit([0xe2352b, 0xf2a93b, 0x6fbf3f][i % 3], 0.08), 0.15 + (i % 3) * 0.28, 1.02, -0.2 + (i // 3) * 0.2, sub=1)
@model('reeds')
def _(m):
    for i in range(11): x, z, h = R.uniform(-.5, .5), R.uniform(-.4, .4), R.uniform(.8, 1.5); m.cyl(0.03, 0.012, h, jit(0x6fa844, 0.15), x, h / 2, z, rz=R.uniform(-.15, .15), rx=R.uniform(-.15, .15), seg=4); m.cyl(0.055, 0.055, 0.26, 0x7a4a24, x, h, z, seg=6) if i % 2 else None
# ================= HAYVANLAR (burun +x) =================
@model('cow')
def _(m):
    def col(c, n):
        if c.y < 0.13: return 0x3a302b
        if c.x > 1.03 and c.y < 1.12: return 0xf5b9bd
        if c.x > 0.7 and abs(c.z) < 0.12: return 0xffffff
        if -0.5 < c.x < 0.05 and c.y < 0.47 and abs(c.z) < 0.24: return 0xf5b0b8
        return 0x3b2d29 if noise.noise(Vector((c.x * 1.9 + 3.3, c.y * 1.6, c.z * 1.9 + 1.2))) > 0.10 else 0xfffaf2
    legs = [(x, y, z, 0.125 if y > 0.12 else 0.14) for x in (0.42, -0.45) for z in (0.24, -0.24) for y in (0.08, 0.2, 0.32, 0.44)]
    m.blob([(-0.35, 0.86, 0, 0.43), (0, 0.84, 0, 0.44), (0.35, 0.88, 0, 0.4), (0.62, 1.06, 0, 0.27), (0.86, 1.12, 0, 0.27), (1.06, 1.0, 0, 0.19, .9, .9, 1.15), (-0.25, 0.48, 0, 0.17)] + legs, col, voxel=0.055, tris=1500, smooth=5, inflate=1.06)
    for s in (-1, 1):
        m.ball(0.17, 0x3b2d29, 0.78, 1.25, s * 0.32, sx=0.5, sy=0.6, sz=1.0, rx=s * 0.3, sub=2); m.cyl(0.05, 0.015, 0.22, 0xe8d9b5, 0.78, 1.45, s * 0.15, rx=s * 0.35, seg=7)
        m.ball(0.052, 0x1b1b1b, 1.02, 1.2, s * 0.19, sub=2); m.ball(0.018, 0xffffff, 1.06, 1.225, s * 0.2, sub=1); m.ball(0.03, 0xc9767f, 1.235, 1.04, s * 0.09, sub=1)
    m.cyl(0.25, 0.27, 0.07, 0xd8432f, 0.68, 0.93, 0, rz=0.95, seg=14); m.ball(0.075, 0xf2c14e, 0.86, 0.74, 0)
@model('sheep')
def _(m):
    wool = [(-0.28, 0.74, 0, 0.36), (0.05, 0.76, 0, 0.38), (0.3, 0.8, 0, 0.32)]
    for i in range(46):
        u = R.uniform(-.75, 1); th = R.uniform(0, 2 * pi); q = math.sqrt(1 - u * u); wool.append((0.0 + 0.6 * q * math.cos(th), 0.77 + 0.36 * u, 0.38 * q * math.sin(th), R.uniform(.11, .16)))
    m.blob(wool, 0xfffaf0, voxel=0.05, tris=1300, smooth=1)
    m.blob([(0.66, 1.0, 0, 0.2), (0.82, 0.92, 0, 0.145)], 0x4a3a36, voxel=0.05, tris=220, smooth=3); m.ball(0.19, 0xfffaf0, 0.58, 1.18, 0, bump=0.5)
    for s in (-1, 1):
        m.ball(0.13, 0x4a3a36, 0.6, 1.02, s * 0.25, sx=0.5, sy=0.45, sz=1.1, rx=s * 0.35, sub=1); m.ball(0.05, 0xffffff, 0.8, 1.05, s * 0.12, sub=2); m.ball(0.028, 0x111111, 0.84, 1.055, s * 0.135, sub=1)
        for x in (0.3, -0.32): m.cyl(0.055, 0.07, 0.46, 0x4a3a36, x, 0.23, s * 0.19, seg=7)
@model('chicken')
def _(m):
    m.blob([(0, 0.48, 0, 0.29, 1.1, .95, 1), (-0.2, 0.56, 0, 0.2), (0.2, 0.6, 0, 0.2), (0.33, 0.74, 0, 0.14)], 0xfffaf0, voxel=0.04, tris=520, smooth=4)
    for s in (-1, 1): m.ball(0.19, 0xf1e6d2, -0.03, 0.52, s * 0.27, sx=1.25, sy=0.8, sz=0.4, rz=-0.2); m.cyl(0.026, 0.026, 0.24, 0xffa726, 0.05, 0.13, s * 0.1, seg=6)
    for s in (-1, 1):
        for k in (-1, 0, 1): m.box(0.17, 0.03, 0.035, 0xffa726, 0.12, 0.018, s * 0.1 + k * 0.045, ry=-k * 0.4, b=0)
    for i, (a, c) in enumerate(((0.5, 0x5a3a2a), (0.85, 0x3b4b46), (1.2, 0x5a3a2a))): m.ball(0.17, c, -0.4 - 0.05 * math.cos(a), 0.62 + i * 0.09, 0, sx=0.45, sy=1.2, sz=0.32, rz=a * 0.75)
@model('chickhead', ground=False)  # orijin kafa merkezi
def _(m):
    m.ball(0.19, 0xfffaf0); m.cyl(0.065, 0.005, 0.17, 0xffa726, 0.23, -0.02, 0, rz=-pi / 2, seg=7)
    for x, y, r in ((-0.06, 0.2, .06), (0.03, 0.225, .068), (0.11, 0.185, .055)): m.ball(r, 0xe2352b, x, y, 0, sz=0.6, sub=1)
    m.ball(0.055, 0xe2352b, 0.17, -0.13, 0, sy=1.3, sz=0.7, sub=1)
    for s in (-1, 1): m.ball(0.035, 0x1b1b1b, 0.13, 0.05, s * 0.115, sub=1)
@model('fox')  # ön +z
def _(m):
    O, W, K = 0xe8772e, 0xfff4e2, 0x3a2a26
    def col(c, n):
        if c.y < 0.2: return K
        if c.z > 0.5 and c.y < 0.62 or (c.y < 0.4 and abs(c.x) < 0.1): return W
        return O
    m.blob([(0, 0.46, -0.25, 0.2), (0, 0.48, 0, 0.21), (0, 0.52, 0.2, 0.19), (0, 0.7, 0.42, 0.21), (0, 0.63, 0.62, 0.11), (0, 0.61, 0.74, 0.07)] + [(x, y, z, 0.075) for x in (-0.12, 0.12) for z in (-0.28, 0.2) for y in (0.07, 0.18, 0.3)], col, voxel=0.04, tris=900, smooth=4, inflate=1.05)
    m.blob([(0, 0.52, -0.48, 0.1), (0, 0.6, -0.64, 0.15), (0, 0.72, -0.8, 0.16), (0, 0.86, -0.9, 0.1)], lambda c, n: W if c.z < -0.8 and c.y > 0.72 else O, voxel=0.045, tris=300, smooth=3)
    m.ball(0.045, 0x1b1b1b, 0, 0.64, 0.82, sub=1)
    for s in (-1, 1): m.cyl(0.085, 0.005, 0.2, O, s * 0.13, 0.95, 0.38, rz=-s * 0.18, seg=6); m.cyl(0.05, 0.004, 0.13, K, s * 0.13, 0.94, 0.42, rz=-s * 0.18, seg=5); m.ball(0.032, 0x1b1b1b, s * 0.095, 0.76, 0.6, sub=1)
@model('chest')  # gövde; kapak ayrı, menteşe arkada
def _(m):
    for i in range(5): m.box(1.0, 0.115, 0.7, jit(0x9a5b2a, 0.08), 0, 0.09 + i * 0.115, 0, b=0.015)
    for x in (-0.46, 0.46): m.box(0.1, 0.6, 0.74, 0xf2c14e, x, 0.31, 0, b=0.02)
    m.box(1.04, 0.07, 0.74, 0xf2c14e, 0, 0.59, 0, b=0.02); m.box(0.84, 0.05, 0.56, 0xffe27a, 0, 0.62, 0, b=0); m.box(0.2, 0.22, 0.07, 0xffd84d, 0, 0.5, 0.37, b=0.03); m.ball(0.035, 0x3a2a10, 0, 0.5, 0.41, sub=1)
@model('chestlid', ground=False)
def _(m):
    for i in range(6): a = pi * (i + .5) / 6; m.box(1.0, 0.07, 0.21, jit(0xa9652f, 0.08), 0, 0.3 * math.sin(a), 0.36 - 0.35 * math.cos(a), rx=(a - pi / 2), b=0.01)
    for x in (-0.46, 0.46):
        for i in range(6): a = pi * (i + .5) / 6; m.box(0.1, 0.09, 0.23, 0xf2c14e, x, 0.31 * math.sin(a), 0.36 - 0.36 * math.cos(a), rx=(a - pi / 2), b=0.01)
@model('clover', ground=False)
def _(m):
    for i in range(4):
        a = pi / 4 + i * pi / 2
        for d in (-0.28, 0.28): m.ball(0.17, 0xffd23f, 0.3 * math.cos(a + d), 0.3 * math.sin(a + d), 0, sz=0.45, sub=2)
        m.ball(0.12, 0xffe88a, 0.17 * math.cos(a), 0.17 * math.sin(a), 0, sz=0.6, sub=1)
    m.cyl(0.03, 0.045, 0.42, 0xd99a1e, 0.05, -0.42, 0, rz=0.2, seg=6)
# ================= ARAÇLAR =================
@model('tractor')  # ön +z
def _(m):
    RD, DR = 0xe03a2c, 0xb52f25
    m.box(0.95, 0.62, 1.35, RD, 0, 1.12, 0.62, b=0.12, seg=2); m.box(1.0, 0.1, 1.0, DR, 0, 1.46, 0.6, b=0.04); m.box(0.8, 0.5, 0.08, 0x2f3336, 0, 1.1, 1.3, b=0.03)
    for i in range(4): m.box(0.72, 0.035, 0.05, 0xb9c0c5, 0, 0.94 + i * 0.1, 1.345, b=0)
    for s in (-1, 1): m.cyl(0.11, 0.11, 0.08, 0xfff2b0, s * 0.36, 1.36, 1.3, rx=pi / 2, seg=12); m.box(0.42, 0.1, 1.15, RD, s * 0.85, 1.28, -0.5, b=0.045); m.box(0.42, 0.45, 0.1, RD, s * 0.85, 1.08, 0.05, rx=-0.35, b=0.04); m.box(0.42, 0.45, 0.1, RD, s * 0.85, 1.08, -1.05, rx=0.35, b=0.04)
    m.box(1.1, 0.5, 1.2, DR, 0, 0.85, -0.45, b=0.08); m.box(0.7, 0.14, 0.6, 0x33302d, 0, 1.18, -0.6, b=0.05); m.box(0.7, 0.55, 0.14, 0x33302d, 0, 1.45, -0.9, rx=-0.15, b=0.05)
    m.cyl(0.03, 0.03, 0.6, 0x333333, 0, 1.55, 0.02, rx=-0.7, seg=6); m.cyl(0.24, 0.24, 0.05, 0x2a2a2a, 0, 1.78, -0.14, rx=-0.7 + 0.0, seg=14)
    m.cyl(0.07, 0.07, 0.75, 0x55595c, -0.32, 1.8, 0.85, seg=8); m.cyl(0.1, 0.1, 0.3, 0x3b3f42, -0.32, 1.7, 0.85, seg=8)
    m.box(0.16, 0.1, 1.3, 0x555555, 0, 0.55, -1.35)
    for i in range(6): m.box(0.31, 0.09, 2.0, jit(WOOD, 0.1), -0.79 + i * 0.316, 0.62, -2.3, b=0.02)
    for k in range(2):
        for s in (-1, 1): m.box(0.07, 0.22, 2.05, jit(WOOD, 0.1), s * 0.95, 0.8 + k * 0.25, -2.3, b=0.02); m.box(1.9, 0.22, 0.07, jit(WOOD, 0.1), 0, 0.8 + k * 0.25, -2.3 + s * 1.02, b=0.02)
    for s in (-1, 1):
        for z in (-3.28, -2.3, -1.32): m.box(0.1, 0.6, 0.12, WD, s * 0.99, 0.9, z, b=0.02)
def tyre(m, r, w, rim, lugs):
    m.lathe([(r * .5, -w / 2), (r * .86, -w / 2), (r * .97, -w * .3), (r * .97, w * .3), (r * .86, w / 2), (r * .5, w / 2)], 0x2b2b2d, seg=20) ; m.cyl(r * .56, r * .56, w * 1.02, rim, seg=14, b=0.02); m.cyl(r * .2, r * .2, w * 1.16, 0x8d8f92, seg=8)
    for i in range(lugs): a = 2 * pi * i / lugs; m.box(r * .1, w * .95, r * .16, 0x232325, r * .98 * math.cos(a), 0, r * .98 * math.sin(a), ry=-a, rx=0.0, b=0)
@model('wheel', ground=False)  # eksen y, yarıçap 1, genişlik 0.66
def _(m): tyre(m, 1, 0.66, 0xf4c542, 16)
@model('wheel2', ground=False)
def _(m): tyre(m, 1, 0.66, 0xd4d8db, 0)
@model('truck')  # ön +x
def _(m):
    B = 0x1e6fd0
    m.box(2.0, 2.05, 2.25, B, 3.0, 1.75, 0, b=0.16, seg=2); m.box(0.9, 0.75, 2.1, B, 3.75, 1.05, 0, b=0.12, seg=2); m.box(0.08, 0.85, 1.85, 0x9fd8f5, 4.0, 2.1, 0, b=0.03)
    for s in (-1, 1): m.box(0.95, 0.75, 0.06, 0x9fd8f5, 3.15, 2.1, s * 1.13, b=0.03); m.box(0.3, 0.05, 0.05, 0xd4d8db, 2.75, 1.5, s * 1.15, b=0); m.cyl(0.15, 0.15, 0.08, 0xfff2b0, 4.22, 1.1, s * 0.78, rz=pi / 2, seg=12); m.box(0.14, 0.34, 0.12, 0x23272b, 4.0, 2.1, s * 1.3, b=0.03); m.cyl(0.08, 0.08, 1.5, 0xc3c9cd, 1.85, 2.3, s * 0.9, seg=8)
    m.box(0.1, 0.42, 1.2, 0x2f3336, 4.22, 1.05, 0, b=0.02)
    for i in range(3): m.box(0.05, 0.05, 1.1, 0xd4d8db, 4.28, 0.93 + i * 0.12, 0, b=0)
    m.box(0.3, 0.22, 2.3, 0xd4d8db, 4.2, 0.6, 0, b=0.05); m.box(7.4, 0.2, 1.4, 0x3b3f45, 0.4, 0.68, 0)
    m.box(5.4, 2.4, 2.3, 0xf7f4ec, -0.95, 2.0, 0, b=0.06, cuts=2)
    for i in range(11):
        for s in (-1, 1): m.box(0.1, 2.1, 0.05, 0xe5e0d4, -3.4 + i * 0.49, 2.0, s * 1.16, b=0)
    for s in (-1, 1): m.box(5.42, 0.42, 0.07, 0xe8402a, -0.95, 1.12, s * 1.17, b=0); m.ball(0.42, 0xf2c230, -0.95, 2.25, s * 1.17, sx=0.55, sy=1.35, sz=0.16); m.ball(0.35, 0x5fb648, -1.12, 1.95, s * 1.19, sx=0.45, sy=1.3, sz=0.14, rz=0.4); m.ball(0.35, 0x5fb648, -0.78, 1.95, s * 1.19, sx=0.45, sy=1.3, sz=0.14, rz=-0.4)
    for z in (-0.56, 0.56): m.box(0.05, 2.2, 1.06, jit(0xece7db, 0.03), -3.67, 2.0, z, b=0.02)
    for x, z in ((2.95, 1), (2.95, -1), (-0.6, 1), (-0.6, -1), (-2.1, 1), (-2.1, -1)):
        O = m.M; m.M = O @ Matrix.Translation((x, 0.55, z * 1.02)) @ Matrix.Rotation(pi / 2, 4, 'X'); tyre(m, 0.55, 0.38, 0xd4d8db, 0); m.M = O
@model('car')  # ön +z; kaporta "elbise" kanalı ile boyanır
def _(m):
    P = (1, 0, 0); m.box(1.15, 0.45, 2.4, P, 0, 0.55, 0, b=0.13, seg=2); m.prism([(-0.75, 0), (0.6, 0), (0.28, 0.5), (-0.55, 0.5)], 1.0, 0xa9dcf2, 0, 0.74, -0.1, ry=-pi / 2, b=0.05); m.box(0.95, 0.08, 0.86, P, 0, 1.26, -0.24, b=0.035)
    for s in (-1, 1): m.cyl(0.1, 0.1, 0.08, 0xfff6c8, s * 0.38, 0.62, 1.19, rx=pi / 2, seg=10); m.box(0.2, 0.1, 0.06, 0xc62828, s * 0.4, 0.64, -1.2, b=0.02); m.box(0.05, 0.05, 0.9, P, s * 0.5, 1.0, -0.1, b=0) ; m.box(0.06, 0.5, 0.07, P, s * 0.48, 0.98, -0.15, b=0)
    for z in (-1.2, 1.2): m.box(1.1, 0.13, 0.12, 0xdfe3e6, 0, 0.4, z, b=0.04)
    for x in (-0.52, 0.52):
        for z in (-0.72, 0.72): O = m.M; m.M = O @ Matrix.Translation((x, 0.28, z)) @ Matrix.Rotation(pi / 2, 4, 'Z'); tyre(m, 0.28, 0.2, 0xd4d8db, 0); m.M = O
def hull(m, L, W, H, col, trim, deck, stern=0.75):
    n = 12; bm = bmesh.new(); rows = []
    for i in range(n + 1):
        t = i / n; x = -L / 2 + L * t; w = W / 2 * min(1, stern + t * 0.9) * (1 - max(0, (t - 0.5) / 0.5) ** 2.2); sh = H * (1 + 0.45 * max(0, t - 0.55) ** 1.4 * 2.2); w = max(w, 0.02)
        rows.append([bm.verts.new(v) for v in ((x, sh, w), (x, sh * .55, w * .93), (x + (t > .9) * -0.12 * L * .3, 0.02, w * .55), (x + (t > .9) * -0.12 * L * .3, 0.02, -w * .55), (x, sh * .55, -w * .93), (x, sh, -w))])
    for a, b in zip(rows, rows[1:]):
        for k in range(5): bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
    bm.faces.new(rows[0]); 
    for a, b in zip(rows, rows[1:]): bm.faces.new((a[0], b[0], b[5], a[5]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.push(bm, lambda c, nn: deck if nn.y > 0.8 else (trim if c.y > H * .62 else col))
    for i in range(n):
        for s in (0, 5):
            A = Vector(m.V[-(n + 1) * 6 + i * 6 + s]) if False else None
    for s in (-1, 1):
        for i in range(n):
            def pt(j): t = j / n; w = max(0.02, W / 2 * min(1, stern + t * 0.9) * (1 - max(0, (t - 0.5) / 0.5) ** 2.2)); return Vector((-L / 2 + L * t, H * (1 + 0.45 * max(0, t - 0.55) ** 1.4 * 2.2), s * w))
            a, b = pt(i), pt(i + 1); d = b - a; c = (a + b) / 2; m.box(d.length * 1.04, 0.14, 0.12, WD, c.x, c.y + 0.06, c.z, ry=-math.atan2(d.z, d.x), rz=math.asin(d.y / d.length), b=0.02)
@model('boat', ground=False)
def _(m):
    hull(m, 4.6, 1.9, 0.75, 0xe8402a, 0xffffff, 0xc58a4a); m.box(1.15, 1.05, 1.1, 0xffffff, 0.25, 1.25, 0, b=0.06); m.box(1.4, 0.12, 1.35, 0x2f7fd1, 0.25, 1.83, 0, b=0.04)
    m.box(0.05, 0.45, 0.8, 0x9fd8f5, 0.84, 1.42, 0, b=0)
    for s in (-1, 1): m.box(0.7, 0.42, 0.05, 0x9fd8f5, 0.25, 1.42, s * 0.56, b=0); m.ball(0.17, 0xffa726, -0.6 + 0, 0.6, s * 0.98, sy=1.1)
    m.cyl(0.045, 0.045, 1.7, WD, -0.55, 1.65, 0, seg=6); m.cyl(0.03, 0.03, 1.5, WD, -1.15, 2.15, 0, rz=1.15, seg=6); crate(m, -1.45, 0.76, 0, 0.8, 0.35, 1.0)
    for i in range(6): m.ball(0.13, jit(0x8fb7c9, 0.1), -1.7 + (i % 3) * 0.25, 1.05, -0.2 + (i // 3) * 0.4, sx=1.5, sy=0.6, sz=0.6, sub=1)
@model('ship', ground=False)
def _(m):
    hull(m, 11, 3.6, 1.7, 0x23486f, 0xfdf8f0, 0xc99a5e); m.box(2.6, 1.3, 2.4, 0xfdf8f0, -3.2, 2.3, 0, b=0.08, cuts=1); m.box(1.9, 1.0, 2.0, 0xfdf8f0, -3.1, 3.4, 0, b=0.08); m.box(2.3, 0.14, 2.4, 0xe8402a, -3.1, 3.97, 0, b=0.04); m.box(3.0, 0.14, 2.8, 0xe8402a, -3.2, 2.98, 0, b=0.04)
    for s in (-1, 1):
        for x in (-3.9, -3.2, -2.5): m.cyl(0.2, 0.2, 0.06, 0x8fd0ee, x, 2.35, s * 1.21, rx=pi / 2, seg=12)
        m.box(1.5, 0.45, 0.05, 0x8fd0ee, -3.1, 3.5, s * 1.01, b=0)
        for x in (-4, -1.6, 0.8, 2.6): m.ball(0.22, 0x33302d, x, 1.1, s * (1.8 if x < 1.5 else 1.55), sy=1.2, sz=0.6)
    m.box(0.05, 0.45, 1.6, 0x8fd0ee, -2.14, 3.5, 0, b=0); m.cyl(0.42, 0.38, 1.3, 0xe8402a, -3.6, 4.6, 0, seg=14); m.cyl(0.4, 0.4, 0.3, 0x23272b, -3.6, 5.3, 0, seg=14); m.cyl(0.08, 0.06, 4.2, WD, 1.2, 3.8, 0, seg=8); m.cyl(0.05, 0.05, 2.8, WD, 2.2, 4.4, 0, rz=-0.9, seg=6)
    m.box(2.6, 0.12, 1.9, 0x8a5a2e, 0.6, 1.78, 0, b=0.03)
    m.prism([(0, 0), (0.9, -0.22), (0, -0.45)], 0.03, 0xffc93c, 1.25, 5.9, 0)
# ================= ÜRÜNLER =================
@model('i_apple', ground=False)
def _(m): m.ball(0.15, lambda c, n: 0xe2352b if c.y < 0.09 or n.y < .8 else 0xf08a3a, 0, 0.16, 0, sy=0.95, sub=2); m.cyl(0.015, 0.012, 0.09, WD, 0.01, 0.33, 0, seg=5); m.ball(0.06, 0x5fb648, 0.06, 0.34, 0, sy=0.3, sz=0.55, sub=1)
@model('i_juice', ground=False)
def _(m): m.lathe([(0.15, 0), (0.17, 0.05), (0.17, 0.27), (0.08, 0.38), (0.075, 0.44)], 0xf79a1e, seg=12); m.cyl(0.09, 0.09, 0.07, 0x4f9d4a, 0, 0.47, 0, seg=10); m.cyl(0.174, 0.174, 0.13, 0xfff3d9, 0, 0.17, 0, seg=12); m.ball(0.05, 0xe2352b, 0, 0.17, 0.17, sz=0.4, sub=1)
@model('i_wool', ground=False)
def _(m): m.blob([(0, 0.2, 0, 0.2)] + [(0.14 * math.cos(i * 1.05) * (1 if i % 2 else .8), 0.2 + 0.1 * math.sin(i * 2.3), 0.14 * math.sin(i * 1.05), 0.1) for i in range(9)], 0xfffaf0, voxel=0.045, tris=200, smooth=1)
@model('i_sweater', ground=False)
def _(m):
    m.box(0.46, 0.2, 0.42, 0xe8476a, 0, 0.11, 0, b=0.06, seg=2); m.box(0.47, 0.05, 0.43, 0xfff3d9, 0, 0.08, 0, b=0); m.box(0.47, 0.025, 0.43, 0x3aa6b9, 0, 0.14, 0, b=0)
    m.cyl(0.11, 0.1, 0.06, 0xfff3d9, 0, 0.22, -0.08, seg=10)
    for s in (-1, 1): m.box(0.13, 0.07, 0.34, 0xe8476a, s * 0.12, 0.235, 0.04, ry=s * 0.25, b=0.03)
@model('i_fish', ground=False)
def _(m): m.ball(0.17, lambda c, n: 0x4f8fb5 if n.y > .25 else 0xdfeaf0, 0, 0.11, 0, sx=1.7, sy=0.62, sz=0.75, sub=2); m.prism([(0.22, 0), (0.42, 0.13), (0.37, 0), (0.42, -0.13)], 0.05, 0x3f7fa5, 0, 0.11, 0, b=0.01); m.prism([(-0.1, 0), (0.1, 0), (0.06, 0.09)], 0.03, 0x3f7fa5, 0, 0.19, 0); m.ball(0.025, 0x111111, -0.2, 0.14, 0.08, sub=1); m.ball(0.025, 0x111111, -0.2, 0.14, -0.08, sub=1)
@model('i_can', ground=False)
def _(m):
    m.cyl(0.24, 0.24, 0.2, 0x2f7fd1, 0, 0.12, 0, seg=16)
    for y in (0.02, 0.22): m.cyl(0.25, 0.25, 0.035, 0xd4d8db, 0, y, 0, seg=16)
    m.ball(0.09, 0xffd84d, 0, 0.12, 0.23, sx=1.5, sy=0.7, sz=0.2, sub=1); m.box(0.1, 0.02, 0.05, 0x9aa5ac, 0.05, 0.25, 0, b=0)
@model('i_cheese', ground=False)
def _(m):
    a0 = -0.63; pts = [(0, 0)] + [(0.36 * math.cos(a0 + i * 1.26 / 6), 0.36 * math.sin(a0 + i * 1.26 / 6)) for i in range(7)]
    O = m.M; m.M = O @ Matrix.Translation((-0.18, 0.13, 0)) @ Matrix.Rotation(pi / 2, 4, 'X'); m.prism(pts, 0.24, 0xffc93c, b=0.012); m.M = O
    for x, y, z, r in ((0.02, .16, .13, .035), (0.0, .1, -.12, .04), (-0.05, .25, 0.02, .04), (.08, .25, -.06, .035), (.06, .25, .09, .03)): m.ball(r, 0xe09a12, x, y, z, sy=0.4 if y > .2 else 1, sub=1)
@model('i_cake', ground=False)
def _(m):
    m.cyl(0.3, 0.3, 0.13, 0xf0cf94, 0, 0.065, 0, seg=16); m.lathe([(0.31, 0.12), (0.32, 0.16), (0.3, 0.21), (0, 0.22)], 0xf78fb3, seg=16); m.ball(0.065, 0xe2352b, 0, 0.28, 0, sub=1)
    for i in range(8): a = i * pi / 4; m.ball(0.05, 0xffffff, 0.23 * math.cos(a), 0.225, 0.23 * math.sin(a), sub=1)
    m.cyl(0.33, 0.33, 0.02, 0xffffff, 0, 0.01, 0, seg=16)
@model('i_milk', ground=False)
def _(m): m.lathe([(0.15, 0), (0.17, 0.04), (0.17, 0.26), (0.09, 0.37), (0.085, 0.43)], 0xfdfdfb, seg=12); m.cyl(0.1, 0.1, 0.07, 0x3b82f6, 0, 0.46, 0, seg=10); m.cyl(0.174, 0.174, 0.1, 0x8cc3f7, 0, 0.16, 0, seg=12)
@model('i_flour', ground=False)
def _(m): m.blob([(0, 0.17, 0, 0.19, 1, .9, .85), (0, 0.32, 0, 0.15), (0, 0.46, 0, 0.1, 1, .6, 1)], 0xf6f0e2, voxel=0.04, tris=190, smooth=2); m.cyl(0.085, 0.085, 0.04, 0xb5773f, 0, 0.42, 0, seg=8); m.box(0.2, 0.14, 0.03, 0x5b8def, 0, 0.2, 0.165, b=0.01)
# ================= İNSAN: renk kanalları (elbise R, ten G, saç B, şapka RG, pantolon RB) =================
DR, SK, HR, HT, PN = (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1)
@model('h_torso', ground=False, ao=0.5, dist=0.5)
def _(m):  # orijin kalça (dünya y=0.44)
    m.blob([(0, 0.08, 0, 0.27, 1.05, .8, .85), (0, 0.32, 0, 0.27, 1, 1, .85), (0, 0.55, 0, 0.21, 1.2, .8, .85), (-0.25, 0.57, 0, 0.12), (0.25, 0.57, 0, 0.12)], lambda c, n: PN if c.y < 0.17 or (abs(c.x) < 0.15 and c.y < 0.5 and c.z > 0.1) or (0.1 < abs(c.x) < 0.17 and c.y > 0.2) else DR, voxel=0.045, tris=620, smooth=3)
    m.cyl(0.09, 0.09, 0.14, SK, 0, 0.72, 0, seg=9)
    for s in (-1, 1): m.ball(0.03, 0xf2c14e, s * 0.135, 0.49, 0.2, sub=1)
@model('h_head', ground=False, ao=0.35, dist=0.4)
def _(m):  # torso uzayında; kafa merkezi y=1.06
    m.blob([(0, 1.08, 0, 0.31, 1, 1, .95), (0, 0.98, 0.04, 0.26, 1.05, .85, .95)], SK, voxel=0.05, tris=420, smooth=3)
    m.ball(0.05, SK, 0, 1.03, 0.32, sub=1)
    for s in (-1, 1): m.ball(0.075, SK, s * 0.31, 1.05, 0, sx=0.6, sub=1); m.ball(0.05, 0x26201e, s * 0.12, 1.1, 0.275, sy=1.25, sz=0.55, sub=2); m.ball(0.016, 0xffffff, s * 0.12 + 0.015, 1.13, 0.305, sub=1); m.ball(0.055, 0xf2918a, s * 0.2, 1.0, 0.245, sy=0.7, sz=0.4, sub=1); m.box(0.09, 0.022, 0.03, HR, s * 0.12, 1.2, 0.285, rz=-s * 0.12, b=0.005)
    for i in range(5): a = (i - 2) * 0.32; m.box(0.045, 0.024, 0.03, 0x9c3d35, 0.105 * math.sin(a), 0.935 - 0.045 * math.cos(a) + .02, 0.283, rz=a, b=0)
@model('h_hair', ground=False, ao=0.4, dist=0.4)
def _(m): m.blob([(0, 1.2, -0.06, 0.33, 1.03, .78, .95), (0, 1.05, -0.15, 0.27, 1.1, 1, .8), (0.13, 1.3, 0.13, 0.15), (-0.13, 1.3, 0.13, 0.15), (0, 1.33, 0.12, 0.15)], HR, voxel=0.055, tris=340, smooth=2)
@model('h_tail', ground=False, ao=0.4, dist=0.4)
def _(m): m.blob([(0, 1.12, -0.38, 0.12), (0, 0.98, -0.45, 0.13), (0, 0.8, -0.46, 0.1), (0, 0.68, -0.44, 0.06)], HR, voxel=0.045, tris=170, smooth=2); m.cyl(0.09, 0.09, 0.05, 0xffd84d, 0, 1.13, -0.36, rx=1.0, seg=8)
@model('h_hat', ground=False, ao=0.4, dist=0.4)
def _(m): m.lathe([(0.3, 1.27), (0.52, 1.24), (0.53, 1.27), (0.31, 1.32), (0.29, 1.46), (0.2, 1.54), (0, 1.55)], HT, seg=16); m.cyl(0.315, 0.305, 0.07, 0xc0392b, 0, 1.35, 0, seg=16)
@model('h_arm', ground=False, ao=0.4, dist=0.4)
def _(m): m.blob([(0, -0.02, 0, 0.1), (0, -0.12, 0, 0.095), (0, -0.22, 0, 0.08), (0, -0.32, 0, 0.072), (0, -0.42, 0, 0.07), (0, -0.5, 0.01, 0.095)], lambda c, n: DR if c.y > -0.2 else SK, voxel=0.035, tris=210, smooth=2)
@model('h_leg', ground=False, ao=0.4, dist=0.4)
def _(m): m.blob([(0, 0, 0, 0.13), (0, -0.12, 0, 0.12), (0, -0.24, 0, 0.11), (0, -0.33, 0, 0.11)], PN, voxel=0.04, tris=150, smooth=2); m.blob([(0, -0.36, 0, 0.11), (0, -0.39, 0.09, 0.1, 1, .8, 1.2)], 0x4a3020, voxel=0.035, tris=150, smooth=1)
# ================= ÇIKTI =================
here = os.path.dirname(os.path.abspath(__file__)); pack(OUT, os.path.join(here, 'models.json'))
if not ONLY:
    mt = bpy.data.materials.new('Koy'); mt.use_nodes = True; nt = mt.node_tree; bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); vc = nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name = 'Color'; nt.links.new(vc.outputs['Color'], bsdf.inputs['Base Color'])
    for i, m in enumerate(OUT): m.ob.location = ((i % 9) * 8, (i // 9) * -9, 0); m.ob.data.materials.append(mt)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(here, 'koy_modelleri.blend'), compress=True)
