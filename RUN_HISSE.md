# Hisse serisi — günlük otomasyon (TikTok ayse30_gun, seans içi çalışır)

Zeynep dizisinden (13:30) AYRI. Zeynep dosyalarına (make_zeynep.py, bolumler/gunNN.py, durum.json, RUN.md) dokunma. Soru sorma, kod gösterme (otomatik çalışmada).

## Zamanlama ve seçim (kullanıcı talimatı)
- Görev piyasa saatinde (~22:20 Europe/Istanbul = 14:20 ET) çalışır, videoyu hazırlar ve hemen paylaşır (shareNow).
- Yalnızca %40 ve üzeri yükselmiş hisse. Önce O ANKİ canlı seans (piyasa öncesi / normal seans / piyasa sonrası; hangisindeysek) en yüksek yükselenler; yoksa günün diğer seansları; yoksa haftalık (son 5 işlem günü); yoksa aylık. Dönemi videoda söyle, "önceki kapanış" yerine dönem başı fiyatını kullan. Hiçbirinde doğrulanmış hisse yoksa video üretme, paylaşma, sadece rapor yaz.
- İLK BAKILACAK YER: veri/yukselenler.json en üstündeki `en_yukselenler` (tüm seansların birleşik listesi, en çok yükselen en üstte). Sıradan git; `iki_kaynak_uyumlu` false ise başka kaynakla doğrula, doğrulanamazsa sonrakine geç.
- SEÇİM (kullanıcı, 1 Ocak 2027; üstteki seans sırasının YERİNE geçer): üç seans listesinin HEPSİNE bak ve doğrulanabilen (tekrar kuralına uyan) EN ÇOK yükselen hisseyi seç (örnek: önceki kapanıştan yüzlerce/binlerce % gidenler, WNW gibi). "simdi" = o hissenin doğrulanmış en güncel fiyatı (piyasa sonrası varsa o), "yuzde" önceki kapanışa göre hesaplanır. 1 Ocak 22:21 videosu: WNW (0,61 → piyasa sonrası yaklaşık 7,5; veriden doğrula).
- Her gün FARKLI hisse; aynı hisse yalnızca YENİ bir günde %100 ve üzeri yeni bir yükseliş yaptıysa tekrar kullanılabilir (durum_hisse.json kullanilan_tickerlar; kullanıcı, 1 Ocak 2027). Hafta sonu/tatilde son işlem gününe bak.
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

## Hikâye şablonu + küp kafalı oyuncak dünya (kullanıcı, 2 Ocak 2027: ZORUNLU; 2D ve eski 3D Roblox KULLANILMAZ)
- Görüntü YALNIZCA `make_hisse_kup.py`. `make_hisse.py`, `hisse_mix.py`, `make_hisse3d.py` kullanılmaz. Kaynak promptlar: `promptlar/video_promptlari.md`.
- Plan: `bolumler/kup_gunNN.py`; en uygun örnekten kopyala (kup_ornek1 ofis, kup_ornek2 gece mutfak, kup_ornek3 sevgili). ÖRNEK HİKÂYELERİ AYNEN TEKRARLAMA: her gün farklı gündelik durum, ana karakter, mekân ve final; son 5 bölümün konusuna bak.
- Tam 10 cümle = 8 sahne (5. ve 8. sahne ikişer cümle), 25-32 sn, hem gerilim hem komedi:
  1. Kanca, 8 kelimeden az. 2. Durum. 3. Önceki fiyat ve "<Gün Ay> <seansında> <fiyat> oldu". 4. "Hangi hisse?" sorusu (hikâyenin içinden)
  5. "<TICKER harf harf okunuşu>, yaklaşık yüzde <Z> hareket." + "Bu <seans> fiyatı, satış fiyatı değil."
  6. Biyografideki kanal olayın doğal parçası olarak ortaya çıkar. 7. Sonucu. 8. Arkadaşa gönderilecek sürpriz son + "Sıradaki hisseyi yorumlara yaz."
- İLK SANİYE (2 Ocak 2027 analizi, küp tarzında deneniyor): 1. cümle en fazla 5 kelime; 1. sahne iki çekim, 1,2. saniyeye yakın ana karakterin yüzüne yakın plana kes (`cekim` 2. öğe, `bas` ile). Gerekçe: eski tarzda ortalama izlenme 2-4 sn.
- Her sahnede en çok 6 kelimelik yazı. Ticker'ı seslendirme metninde harf harf yaz (COPR = "Ce O Pe Re").
- Kanal PARA SORUNU ÇÖZMEZ: kazandı, kurtuldu, zengin oldu, girdi/aldı YOK; giriş ve uyarı kuralları aynen geçerli.

## Veri kaynağı
- FİYAT-SEANS EŞLEŞMESİ (2 Ocak 2027, KESİN): `en_yukselenler` içindeki `son_fiyat`/`yuzde` çoğu zaman PİYASA SONRASI fiyattır, seans fiyatı DEĞİLDİR. "seansında" diyorsan yalnızca `listeler.seans` satırındaki "Stock Price" ve "% Change" (= yahoo.seans_fiyati) kullanılır. "piyasa sonrasında" diyorsan yahoo.son_fiyat ve yüzdesi önceki kapanışa göre hesaplanır; seans zamanından sonra olduğu doğrulanmalı. Fiyat, yüzde ve seans adı aynı satırdan gelmeli; render öncesi tekrar karşılaştır.
- bolumler/kup_ornek1-3'teki rakamlar bu hatayı taşır: yalnızca hikâye ve çekim kalıbı kopyalanır, rakam KOPYALANMAZ.
0. İşe başlarken verinin tazeliğine bak: alindi_utc 1 saatten eskiyse `date -u > veri/tetik; git add veri/tetik; git commit -m "veri tetik"; git push` yap (botu hemen çalıştırır), 2-3 dakika sonra `git pull --rebase`. Gelmezse eldeki veriyle devam et.

### Notlar (25 Aralık 2026: tarayıcı/WebFetch olmadığı için 24 Aralık akşamı video çıkmadı)
1. ÖNCE repodaki `veri/yukselenler.json` (klondan sonra oku). GitHub Actions hafta içi 12:00-03:00 (İstanbul) arasında yarım saatte bir günceller. Listeler: piyasa_oncesi, seans, piyasa_sonrasi, hafta. Her listede stockanalysis satırları ("sayfa_tarihi" dahil) + hissenin Yahoo rakamları ("yahoo"). Stockanalysis ile Yahoo rakamı uyuşuyorsa bu iki kaynak sayılır; uyuşmuyorsa o hisseyi geç.
2. Üç seansın ÜÇÜNE de bak (piyasa öncesi, seans, piyasa sonrası); önce o anki seans, sonra diğerleri, sonra hafta (hafta yalnızca dönem başı fiyatı ayrıca doğrulanabiliyorsa).
3. Güncellik: "alindi_utc" hafta içi 2 saatten eskiyse dosya bayattır. "sayfa_tarihi" son işlem günü olmalı ve videoda o tarih söylenmeli.
4. Dosya bayat veya boşsa: bulut tarayıcı (varsa), sonra WebFetch/WebSearch. Canlı veri doğrulanamazsa son KAPANMIŞ seansın %40+ yükselenini kullan. Uydurma yok.
5. Haber nedeni dosyada yoktur: WebSearch ile doğrula; doğrulanamazsa haber cümlesini ve "news" sahnesini çıkar.
6. Push öncesi `git pull --rebase` (veri botu da bu repoya yazıyor).

## Adımlar
1. osmanxxe/ayse30-kit oturumda yoksa add_repo (push) + klonla. durum_hisse.json oku; N = son_gun+1 (seri GÜN 3'ten başlar; durum_hisse.json son_gun=2). Bugün saat 12:00'den (İstanbul) sonra paylaşılmış/planlı HİSSE postu (metni boş olan) varsa hiçbir şey yapma ve dur (23:21 yedek çalışması için) (Buffer org 6b1494829a5817de0a00fe97, TikTok channel 6b257e93b77058c0401488a6; Zeynep 13:30 postu ayrı).
2. Hisseyi seç/doğrula. hisse_cfg/gunNN.json: {"ticker","onceki","simdi","yuzde","seans"}; seans = "PİYASA ÖNCESİ" | "SEANS" | "PİYASA SONRASI" | "HAFTALIK" | "AYLIK" (kısa etiket).
3. Metni ses/hisse_gunNN.txt dosyasına yaz (hikâye şablonu).
4. Ses: ElevenLabs creative_generate_speech, eleven_v4, generations_count 1, duygu etiketleriyle ([nervous], [excited], [whispering]). Ses ana karaktere göre: Yelda KQTJakrZuLnQvH2n7LwW, Ayça eUUtjbi66JcWz3T4Gvvo, erkek Fuat Han ewgzwVywwo2pwiucAGxW. creative_get_generations → preview_url, curl; ffmpeg -filter:a atempo=1.05 → ses/hisse_gunNN.mp3.
5. Gerekirse `pip install playwright numpy --break-system-packages`. `GUN=NN STILL=1 python3 make_hisse_kup.py` → chk/kup_NN.jpg'ye Read ile bak (yüz kapanmasın, yazı taşmasın). Yazdırdığı sahne saatlerini sesteki duraklarla (align.silences) karşılaştır; kayıksa plana `BASLAR = {cümle no: saniye}` ekle. Sonra `GUN=NN python3 make_hisse_kup.py` → video/Hisse_GunNN.mp4 (yaklaşık 2 dk; timeout 600000), `python3 kalite_kontrol.py`.
6. /mnt/user-data/outputs/Hisse_GunNN.mp4'e kopyala, sync, sha256sum, upload_client_file. create_post: TikTok channel, automatic, shareNow, assets video, text BOŞ.
7. durum_hisse.json güncelle, yeni dosyaları commit+push. En fazla 4 satır rapor.
- Ses/video kontrolü başarısızsa hiçbir şey paylaşma. API anahtarı dosyaya yazma. osmanxxe/onurbey-2 ve nasdaqmete-video'ya dokunma.

## Her çalışmada kayıt ve bildirim (kullanıcı onayı, 23 Aralık 2026)
- Sonuç ne olursa olsun `hisse_log.md` dosyasına tek satır ekle: tarih saat | PAYLAŞILDI veya PAYLAŞILMADI | hisse | neden (hangi adım, hangi hata ya da hangi kaynaklara bakıldı). Commit + push et.
- Video paylaşılamadıysa PushNotification aracıyla (ToolSearch ile yükle) kısa nedeni bildir.

## Kalite
Render öncesi ve paylaşım öncesi `KALITE.md` (depo kökü) listesini uygula.
