// Çevrimdışı oynama: yalnızca oyunun kendi sayfası ve ikonları. Aynı adresteki diğer sayfalara (ör. eses/) ve version.json'a karışmaz.
const CACHE = 'kove-1', ROOT = new URL('./', self.location).pathname, FILES = ['./', 'manifest.webmanifest', 'ikon/ikon-192.png', 'ikon/ikon-512.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('kove-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url); if (e.request.method !== 'GET' || u.origin !== location.origin) return; const p = u.pathname.slice(ROOT.length);
  if (p === '' || p === 'index.html') { // önce ağ (yeni sürüm hemen gelsin), ağ yoksa ya da 4 sn'de cevap vermezse önbellek
    const net = fetch(e.request, { cache: 'no-cache' }).then(async r => { if (r.ok) { const k = r.clone(); await (await caches.open(CACHE)).put('./', k); } return r; }); e.waitUntil(net.catch(() => { }));
    e.respondWith(Promise.race([net, new Promise((_, no) => setTimeout(no, 4000))]).catch(async () => (await caches.match('./')) || net)); return;
  }
  if (p === 'manifest.webmanifest' || p.startsWith('ikon/')) e.respondWith(caches.match(e.request).then(r => r || fetch(e.request)));
});
