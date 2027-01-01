# Hisse serisi — günlük otomasyon (TikTok ayse30_gun, seans içi çalışır)

Zeynep dizisinden (13:30) AYRI. Zeynep dosyalarına (make_zeynep.py, bolumler/gunNN.py, durum.json, RUN.md) dokunma. Soru sorma, kod gösterme (otomatik çalışmada).

## Zamanlama ve seçim (kullanıcı talimatı)
- Görev piyasa saatinde (~22:20 Europe/Istanbul = 14:20 ET) çalışır, videoyu hazırlar ve hemen paylaşır (shareNow).
- Yalnızca %40 ve üzeri yükselmiş hisse. Önce O ANKİ canlı seans (piyasa öncesi / normal seans / piyasa sonrası; hangisindeysek) en yüksek yükselenler; yoksa günün diğer seansları; yoksa haftalık (son 5 işlem günü); yoksa aylık. Dönemi videoda söyle, "önceki kapanış" yerine dönem başı fiyatını kullan. Hiçbirinde doğrulanmış hisse yoksa video üretme, paylaşma, sadece rapor yaz.
- Her gün FARKLI hisse; bir hisse asla tekrar kullanılmaz (durum_hisse.json kullanilan_tickerlar). Hafta sonu/tatilde son işlem gününe bak.
- Kaynaklar: stockanalysis.com gainers/premarket/after-hours, Yahoo, Benzinga, Motley Fool. Sayfa bugünün tarihli/saatli olmalı; mümkünse iki kaynakla doğrula; kaynaklar çelişirse o hisseyi geç. Ara fiyat UYDURMA (grafik yalnızca iki doğrulanmış fiyatı gösterir). Haber nedenini doğrulayamıyorsan söyleme.

## GİRİŞ KURALI (kullanıcı notu, kesin)
"Giriş yaptım / girdim / aldım" cümlesi YALNIZCA kullanıcı o gün sohbette gerçek işlemini (TICKER, giriş fiyatı, zirve fiyatı) yazdıysa ve onun rakamlarıyla kurulur. Otomatik çalışmada (kullanıcı bilgisi yok) ASLA "giriş yaptım" deme: nötr "Bugünün öne çıkan hissesi X" anlatımı kullan. Bu iki hâlde de aşağıdaki tarz geçerli.

## ANLATIM TARZI (kullanıcı notu, kesin)
- Sade, özgüvenli, kısa. Korkutucu/uyarı dolu değil: "çok kıvrak", "çok düşebilir", "riskin gerçek yüzü", "dikkat et", "risk hep var", "yatırım tavsiyesi değil", "aşırı oynaklık" gibi cümleler YOK. Geri düşüş/kırmızı grafik anlatılmaz.
- Videoda TEK uyarı cümlesi: "Bu <seans/zirve> fiyatı, satış fiyatı değil." Başka uyarı cümlesi ekleme.
- Risk uyarısı yalnızca bitiş kartında ve alt uyarı yazısında ("Yatırımlar risk içerir. Geçmiş performans gelecekteki getirileri garanti etmez."), anlatıma sokulmaz. Bitiş kartı "ABD BORSASI | ANALİZLER | EĞİTİM". Alt yazı (disc) sona kadar görünür.
- "Zirve/kâr/kazandım" yok; yükseliş vaadi yok.
- Sondaki kanal çağrısı: "Girdiğimiz hisseleri kaçırmamak için biyografideki bağlantıdan kanala gelin." (Girdiğim işlemleri paylaştığım kanal cümlesi sadece kullanıcının gerçek işlemi olan videoda.) Sonda: "Yarın hangi hisseyi analiz edelim? Yorumlara yaz."

## TikTok açıklaması: HER ZAMAN BOŞ (text yok, metadata.tiktok.title yok, hashtag yok). Kullanıcı notundaki caption şablonu TikTok'ta KULLANILMAZ.

## Merak şablonu (25 Aralık 2026) — örnek sahne planı: bolumler/hisse_sablon.py (bolumler/hisse_gunNN.py olarak kopyala)
Neden: HTCR videosu (23,1 sn) ort. 3,6 sn izlendi, 198 izlenme; hisse adı 2. cümlede söylendiği için merak hemen bitiyordu. Tek değişiklik: ad geç söylenir.
- 9 cümle = 9 sahne (haber yoksa 8), yaklaşık 15-20 sn (bu şablonda aşağıdaki 25-50 sn kuralı geçmez). İlk kare dev yüzde ("hook"), sonda "KANAL LİNKİ BİYODA" bandı ("cta"). Gün cümlesi okunmaz (GÜN rozeti ekranda).
- Metin: <Kanca = fiyat hikâyesi, iki kısa cümle: "Bu hisse <önceki> dolardı. <Gün Ay> <seansında/kapanışında> <fiyat> dolar oldu!" (haftalıkta "Bu hisse bir hafta önce <önceki> dolardı. ...")>. Haberde <kısa neden>. Peki hangi hisse? <TICKER harf harf>, yaklaşık yüzde <Z> hareket. Bu <seans/kapanış> fiyatı, satış fiyatı değil. Girdiğimiz hisseleri kaçırmamak için biyografideki bağlantıdan kanala gelin. Yarın hangi hisseyi analiz edelim? Yorumlara yaz.
- Genel "Bir günde yüzde X!" kanca cümlesi artık YOK (1 Ocak 2027). Neden: CPOP ort. 3,47 sn / 23,7 sn, 102 izlenme; somut fiyat hikâyesi ilk saniyede başlar.
- Adı söylenene kadarki sahnelerde ticker ne seste, ne etikette, ne grafikte görünür ("gizli" etiketi grafikte ???? yazar).
- cfg alanları: "haber" (kısa, BÜYÜK harf; kaynakta doğrulanmadıysa haber cümlesini ve "news" sahnesini çıkar; haberde ticker/şirket adı geçmesin), "donem" (kanca üst yazısı; varsayılan "1 GÜNDE", haftalıkta "1 HAFTADA"), "seans" ("SEANS", "KAPANIŞ" vb.).
- Seslendirme mp3'ü indirildikten sonra hızlandır: ffmpeg -filter:a atempo=1.08.
- Kazanç vaadi, "kaçırdın", "kesin", sahte giriş/kâr YOK. Rakamlar yalnızca doğrulanmış gerçek rakam.

## İlk kare (31 Aralık 2026)
- DFLI: 88 izlenme, ort. 2,1 sn. Eski ilk karede dev kart karakterin yüzünü kapatıyordu. Tek değişiklik: kanca kartı küçüldü ve üste alındı; ilk karede şaşkın yüz + yeşil grafik görünür (make_hisse.py "hook"). Kartı tekrar yüzün üstüne indirme.

## Veri kaynağı (25 Aralık 2026: tarayıcı/WebFetch olmadığı için 24 Aralık akşamı video çıkmadı)
1. ÖNCE repodaki `veri/yukselenler.json` (klondan sonra oku). GitHub Actions hafta içi 12:00-03:00 (İstanbul) arasında yarım saatte bir günceller. Listeler: piyasa_oncesi, seans, piyasa_sonrasi, hafta. Her listede stockanalysis satırları ("sayfa_tarihi" dahil) + hissenin Yahoo rakamları ("yahoo"). Stockanalysis ile Yahoo rakamı uyuşuyorsa bu iki kaynak sayılır; uyuşmuyorsa o hisseyi geç.
2. Üç seansın ÜÇÜNE de bak (piyasa öncesi, seans, piyasa sonrası); önce o anki seans, sonra diğerleri, sonra hafta (hafta yalnızca dönem başı fiyatı ayrıca doğrulanabiliyorsa).
3. Güncellik: "alindi_utc" hafta içi 2 saatten eskiyse dosya bayattır. "sayfa_tarihi" son işlem günü olmalı ve videoda o tarih söylenmeli.
4. Dosya bayat veya boşsa: bulut tarayıcı (varsa), sonra WebFetch/WebSearch. Canlı veri doğrulanamazsa son KAPANMIŞ seansın %40+ yükselenini kullan. Uydurma yok.
5. Haber nedeni dosyada yoktur: WebSearch ile doğrula; doğrulanamazsa haber cümlesini ve "news" sahnesini çıkar.
6. Push öncesi `git pull --rebase` (veri botu da bu repoya yazıyor).

## Adımlar
1. osmanxxe/ayse30-kit oturumda yoksa add_repo (push) + klonla. durum_hisse.json oku; N = son_gun+1 (seri GÜN 3'ten başlar; durum_hisse.json son_gun=2). Bugün saat 12:00'den (İstanbul) sonra paylaşılmış/planlı HİSSE postu (metni boş olan) varsa hiçbir şey yapma ve dur (23:21 yedek çalışması için) (Buffer org 6b1494829a5817de0a00fe97, TikTok channel 6b257e93b77058c0401488a6; Zeynep 13:30 postu ayrı).
2. Hisseyi seç/doğrula. hisse_cfg/gunNN.json: {"ticker","onceki","simdi","yuzde","seans"}; seans = "PİYASA ÖNCESİ" | "SEANS" | "PİYASA SONRASI" | "HAFTALIK" | "AYLIK" (kısa etiket).
3. Metin + sahne planı: hisse_gun01 dosyalarını kopyalayıp güncelle (cümle sayısı = S sayısı). hisse_mix.py efekt indeksleri 11 sahneli şablona (oy sahneleri yok, VOTE=None) göredir (ticker=5, uyarı=6, geçiş=7, kapanış=8).
4. Ses: ElevenLabs creative_generate_speech, eleven_multilingual_v2, voice_id KQTJakrZuLnQvH2n7LwW (Yelda), generations_count 1; creative_get_generations → preview_url, curl ile ses/hisse_gunNN.mp3. Süre 25-50 sn.
5. `GUN=NN STILL=1,5,9,13,18,24,30 python3 make_hisse.py` → chk/kontrol_hisseNN.jpg'ye Read ile bak. `GUN=NN python3 hisse_mix.py`. Önce `rm -rf video/parcalar`, sonra render: START=0 END=12, START=12 END=40; `AUDIO=ses/hisse_gunNN_mix.mp3 OUT=video/Hisse_GunNN.mp4 EP=N python3 birlestir.py`.
6. /mnt/user-data/outputs/Hisse_GunNN.mp4'e kopyala, sync, sha256sum, upload_client_file. create_post: TikTok channel, automatic, shareNow, assets video, text BOŞ.
7. durum_hisse.json güncelle, yeni dosyaları commit+push. En fazla 4 satır rapor.
- Ses/video kontrolü başarısızsa hiçbir şey paylaşma. API anahtarı dosyaya yazma. osmanxxe/onurbey-2 ve nasdaqmete-video'ya dokunma.

## Her çalışmada kayıt ve bildirim (kullanıcı onayı, 23 Aralık 2026)
- Sonuç ne olursa olsun `hisse_log.md` dosyasına tek satır ekle: tarih saat | PAYLAŞILDI veya PAYLAŞILMADI | hisse | neden (hangi adım, hangi hata ya da hangi kaynaklara bakıldı). Commit + push et.
- Video paylaşılamadıysa PushNotification aracıyla (ToolSearch ile yükle) kısa nedeni bildir.
