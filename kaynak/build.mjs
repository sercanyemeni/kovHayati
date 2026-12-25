// Tek dosyalık oyunu üretir: three.js + oyun kodu + Blender modelleri + ikon hepsi index.html içinde, dışarıdan hiçbir şey yüklenmez.
// Çıktılar: ../index.html (web uygulaması) · ../mobil/www (Android/iOS) · dist/index.html (yalın, gömülü yayın için)
import { build } from 'esbuild'; import { readFileSync as rd, writeFileSync as wr, mkdirSync, existsSync } from 'fs'; import { dirname, join } from 'path'; import { fileURLToPath } from 'url';
const here = dirname(fileURLToPath(import.meta.url)), at = (...p) => join(here, ...p);
const src = rd(at('index.src.html'), 'utf8'), open = '<script type="module">', i = src.indexOf(open), j = src.indexOf('</script>', i);
const r = await build({ stdin: { contents: src.slice(i + open.length, j), resolveDir: here, loader: 'js' }, bundle: true, minify: true, format: 'esm', target: ['es2020', 'safari15'], charset: 'utf8', write: false, legalComments: 'inline' });
const js = r.outputFiles[0].text.replaceAll('</script', '<\\/script'), icon = rd(at('ikon.txt'), 'utf8').trim(), models = rd(at('blender/models.json'), 'utf8');
const page = (src.slice(0, i) + open + '\n__JS__\n' + src.slice(j)).replaceAll('__ICON__', () => icon).replace('__MODELS__', () => models).replace('__JS__', () => js);
const ver = +src.match(/GAME_VERSION = (\d+)/)[1], out = (f, head) => { mkdirSync(dirname(f), { recursive: true }); wr(f, page.replace('<!--HEAD-->', () => head)); };
const pwa = `<meta name="description" content="Çiftliğini kur, hasadı topla, pazarda sat, göle kadar büyüt. 3D çiftlik oyunu.">
<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="ikon/ikon-192.png"><link rel="apple-touch-icon" href="ikon/ikon-180.png">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Köve Gidem"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta property="og:title" content="KÖVE GİDEM HACIM"><meta property="og:image" content="https://sercanyemeni.github.io/kovHayati/ikon/ikon-512.png">
<script>if("serviceWorker"in navigator&&location.protocol==="https:")addEventListener("load",function(){navigator.serviceWorker.register("sw.js").catch(function(){})});</script>`;
out(at('../index.html'), pwa); out(at('dist/index.html'), ''); wr(at('../version.json'), `{"v":${ver}}\n`);
if (existsSync(at('../mobil/node_modules/@capacitor/core'))) { const n = await build({ entryPoints: [at('../mobil/native.js')], bundle: true, minify: true, format: 'iife', target: ['es2020', 'safari15'], write: false }); out(at('../mobil/www/index.html'), '<script>' + n.outputFiles[0].text.replaceAll('</script', '<\\/script') + '</script>'); console.log('mobil/www hazır'); }
console.log('v' + ver, Math.round(page.length / 1024) + ' KB');
