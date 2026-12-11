> **İç not (web'e taşırken bu kutuyu kaldır):** Bu doküman şablondur, hukuki danışmanlık yerine geçmez; yayın öncesi hukukçu incelemesi önerilir.
> Önerilen adres: https://babydayspace.com/bump-space/gizlilik (henüz yayında değil). Veri listesi 11 Aralık 2026 kod durumuna göre çıkarıldı (`lib/data/depo.dart`, `lib/ui/araclar.dart`, `lib/ui/ayarlar.dart`, `lib/services/bildirim.dart`, `pubspec.yaml`, Android/iOS manifestleri).
> Yayın koşulu: "Saklama ve silme" bölümündeki karın albümü fotoğraf dosyalarının silinmesi kodda henüz yok — `store/veri-formlari.md` §7 bloker 1 kapanmadan yayımlama.

# Bump Space Gizlilik Politikası

Son güncelleme: 11 Aralık 2026

## Özet

- Bump Space'te hesap, giriş ya da sunucu yok. Girdiğin her şey yalnız telefonunda kalır.
- Reklam yok, analitik yok, izleme yok. Verini satmıyoruz ve kimseyle paylaşmıyoruz; çünkü verine hiç erişmiyoruz.
- Sağlıkla ilgili kayıtların (gebelik tarihi, kilo, belirtiler, kasılma, tekme) cihazından çıkmaz.
- Tüm verilerini uygulama içinden istediğin an kalıcı olarak silebilirsin.

## Veri sorumlusu ve iletişim

Bump Space, Baby Day Space ailesinin bir uygulamasıdır ve bağımsız bir geliştirici tarafından sunulur. Gizlilikle ilgili tüm sorular ve talepler için: hakkitabak209@gmail.com

## Toplamadığımız veriler

Bump Space hiçbir kişisel veriyi bize ya da üçüncü bir tarafa göndermez. Özellikle:

- Hesap, e-posta, telefon numarası, ad istemez.
- Konum, kişiler, cihaz kimliği ya da reklam kimliği okumaz.
- Analitik, reklam, çökme raporlama ya da izleme aracı (SDK) içermez.
- Kendi sunucumuz yoktur; uygulama veri göndermek için ağ bağlantısı kullanmaz.

Uygulama mağazaları (Apple App Store, Google Play), indirme sayıları ve — senin cihaz ayarlarında izin verdiğin ölçüde — çökme istatistikleri gibi bilgileri kendi politikalarına göre toplayıp bize toplu ve kimliksiz olarak gösterebilir. Bu işlemler mağazaların kendi gizlilik politikalarına tabidir.

## Yalnız cihazında tutulan veriler

Aşağıdaki veriler yalnız telefonundaki uygulama alanında saklanır. Biz bu verileri görmeyiz, işlemeyiz ve bunlara erişemeyiz.

| Veri | Ne zaman oluşur | Amaç |
|---|---|---|
| Gebelik bilgisi: hesaplama yolu (son adet tarihi, tahmini doğum tarihi, ultrason veya IVF transferi), girdiğin tarih, ultrason gün farkı, embriyo günü ve hesaplanan tahmini doğum tarihi | İlk kurulumda ve Ayarlar'dan değiştirdiğinde | Gebelik haftasını ve günü hesaplamak |
| Tekme sayacı kayıtları (başlangıç zamanı, tekme sayısı, süre) | Tekme sayacını kullandığında | Geçmişini göstermek |
| Kasılma kayıtları (başlangıç zamanı, süre) | Kasılma ölçeri kullandığında | Süre ve aralığı hesaplamak |
| Kilo kayıtları (tarih, kilogram) | Kilo eklediğinde | Grafik göstermek |
| Günlük: ruh hali, seçtiğin belirtiler (ör. mide bulantısı, bel ağrısı, uykusuzluk), serbest not | Günlüğe kaydettiğinde | Kendi günlüğün |
| Randevular (tarih, saat, açıklama) ve "Doktoruma soracaklarım" listesi | Eklediğinde | Hatırlatma listesi |
| Su (günlük bardak sayısı) ve vitamin (aldım / almadım) | İşaretlediğinde | Günlük takip |
| Hastane çantası işaretleri | İşaretlediğinde | Kontrol listesi |
| Karın albümü fotoğrafları (hafta başına bir fotoğraf) | Fotoğraf eklediğinde | Haftalık albüm |
| Ayarlar: dil, tema, bildirim açık/kapalı, ekran kalibrasyonu | Değiştirdiğinde | Uygulamanın çalışması |

Bu kayıtların bir kısmı sağlık verisidir (KVKK md. 6 ve GDPR md. 9 anlamında özel nitelikli veri). Bu veriler bizim tarafımızdan toplanmaz ve işlenmez; tamamen senin cihazında ve senin denetimindedir.

## İzinler

- **Bildirimler:** Yalnız her yeni gebelik haftasının ilk günü sabah gönderilen yerel "yeni hafta" bildirimi için. Bildirim telefonunda zamanlanır, sunucudan gelmez. Ayarlar › Bildirim'den kapatabilirsin.
- **Kamera ve fotoğraflar:** Yalnız karın albümüne fotoğraf çektiğinde ya da galeriden seçtiğinde, o an için. Seçtiğin fotoğrafın bir kopyası uygulamanın kendi klasörüne kaydedilir; galerinin geri kalanına erişilmez ve fotoğraf hiçbir yere yüklenmez.

## Senin başlattığın aktarımlar

- **Verilerimi dışa aktar (Ayarlar › Gizlilik):** Kayıtların metin (JSON) olarak telefonunun paylaşım ekranına verilir; nereye göndereceğini (ör. kendine e-posta, not uygulaması) sen seçersin. Bu aktarım bize ulaşmaz; seçtiğin hizmetin kendi gizlilik koşulları geçerlidir. Dışa aktarılan metin fotoğrafların kendisini içermez.
- **Baby Day Space'i aç (Ayarlar › Bebeğim doğdu):** Baby Day Space'in mağaza sayfası telefonunun mağaza uygulamasında ya da tarayıcısında açılır. Bump Space bu sırada hiçbir veri göndermez.
- **Cihaz yedeği:** Telefonunda iCloud ya da Google yedeklemesi açıksa işletim sistemi uygulama verilerini kendi hesabına yedekleyebilir. Bu yedekleme Apple veya Google'ın koşullarına tabidir; bizim erişimimiz yoktur.

## Güvenlik

Veriler, işletim sisteminin her uygulamaya ayırdığı korumalı alanda saklanır; başka uygulamalar bu alana erişemez. Bump Space bu verileri ayrıca şifrelemez; telefonunda ekran kilidi kullanmanı öneririz.

## Saklama ve silme

Veriler sen silene kadar cihazında kalır. Hesap olmadığı için silinecek bir hesap ya da sunucu kaydı yoktur.

- **Tüm verilerini silmek için:** Ayarlar › Gizlilik › Tüm verilerimi sil › Sil. Gebelik bilgin, tüm kayıtların, karın albümü fotoğrafların ve ayarların cihazdan kalıcı olarak silinir, zamanlanmış bildirimler iptal edilir. Geri alınamaz.
- **Yalnız bu gebeliğin kayıtlarını silmek için:** Ayarlar › Gebeliği sonlandır › Sonlandır. Bu gebeliğe ait kayıtlar ve fotoğraflar silinir, bildirimler durur; dil ve tema ayarların kalır.
- **Tek bir kaydı silmek için:** İlgili araçta kaydı kaldır; albümde fotoğrafa dokunup "Fotoğrafı kaldır"ı seç.
- **Uygulamayı kaldırmak** da tüm verileri cihazdan siler (cihaz yedeğindeki kopya Apple/Google hesabındaki yedekleme ayarlarına bağlıdır).

## Hakların (KVKK / GDPR)

KVKK md. 11 ve GDPR md. 15–22 kapsamında verilerine erişme, düzeltme, silme, işlemeye itiraz ve taşınabilirlik hakların vardır. Verilerini biz tutmadığımız için bu hakları doğrudan uygulamada kullanırsın: kayıtlarını görür, düzenler, "Verilerimi dışa aktar" ile taşır, "Tüm verilerimi sil" ile silersin. Sorun için hakkitabak209@gmail.com adresine yazabilir; ayrıca Kişisel Verileri Koruma Kurulu'na veya yaşadığın ülkenin veri koruma otoritesine şikâyette bulunabilirsin.

## Çocuklar

Bump Space hamile kişiler ve yakınları içindir; 18 yaşından küçüklere yönelik değildir. 13 yaşından küçük çocuklardan (ABD COPPA) ya da herhangi bir kullanıcıdan bilerek veri toplamayız; zaten hiçbir veriyi cihazdan almayız.

## Tıbbi uyarı

Bump Space'teki bilgiler genel bilgilendirme amaçlıdır ve tıbbi tavsiye yerine geçmez. Ayrıntı: Kullanım Koşulları.

## Değişiklikler

Bu politikayı güncellersek yukarıdaki tarihi değiştiririz. Uygulama veri toplamaya başlayacak şekilde değişirse bunu önceden uygulamada duyururuz.
