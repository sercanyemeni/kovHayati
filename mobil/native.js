// Mağaza uygulamasındaki yerel köprü: titreşim, Android geri tuşu ve kaydın cihaz deposunda yedeği
import { Capacitor } from '@capacitor/core'; import { App } from '@capacitor/app'; import { Haptics, ImpactStyle, NotificationType } from '@capacitor/haptics'; import { Preferences } from '@capacitor/preferences'; import { StatusBar } from '@capacitor/status-bar'; import { SplashScreen } from '@capacitor/splash-screen';
const KEY = 'ciftlik-kosusu-v2', quiet = (p) => p && p.catch && p.catch(() => { });
if (Capacitor.isNativePlatform()) {
  let last = '';
  window.KoyNative = {
    haptic: (k) => quiet(k === 'success' ? Haptics.notification({ type: NotificationType.Success }) : Haptics.impact({ style: k === 'medium' ? ImpactStyle.Medium : ImpactStyle.Light })),
    backup: (json) => { if (json === last) return; last = json; return json ? quiet(Preferences.set({ key: KEY, value: json })) : quiet(Preferences.remove({ key: KEY })); },
    onBack: (closeTop) => quiet(App.addListener('backButton', () => { if (!closeTop()) App.minimizeApp(); })),
  };
  // iOS yer açmak için web deposunu silebilir: kayıt yoksa yedekten geri yükle
  let had = null; try { had = localStorage.getItem(KEY); } catch (e) { }
  if (!had) quiet(Preferences.get({ key: KEY }).then(({ value }) => { if (value) { localStorage.setItem(KEY, value); location.reload(); } }));
  quiet(StatusBar.hide()); addEventListener('load', () => setTimeout(() => { quiet(SplashScreen.hide()); const g = window.__game; if (g) console.log('KOVE HAZIR v' + g.version + ' ' + Capacitor.getPlatform() + ' ucgen=' + g.info.triangles); }, 1500));
}
