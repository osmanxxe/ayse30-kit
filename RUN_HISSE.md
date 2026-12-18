# Hisse serisi — günlük otomasyon (TikTok ayse30_gun, akşam postu)

Zeynep dizisinden (13:30) AYRI. Zeynep dosyalarına (make_zeynep.py, bolumler/gunNN.py, durum.json, RUN.md) dokunma. Soru sorma, kod gösterme.

## Kesin kurallar
- TikTok açıklaması (text) HER ZAMAN BOŞ. metadata.tiktok.title da verme. Asla açıklama/hashtag yazma.
- SEÇİM KURALI (kullanıcı talimatı): yalnızca %40 ve üzeri yükselmiş hisseler. ABD borsasının 3 seansı da geçerli: piyasa öncesi (premarket), normal seans, piyasa sonrası (after-hours). O günün bu seanslarından birinde en az %40 yükselen, doğrulanmış bir hisse seç (kaynaklar: stockanalysis.com premarket/after-hours gainers, chartmill premarket movers, Motley Fool/Yahoo/Benzinga; sayfanın bugünün tarihli olduğunu kontrol et). %40 üstü doğrulanmış hisse bulunamazsa video üretme, paylaşma, sadece rapor yaz. Videoda hangi seans olduğunu söyle ("piyasa öncesinde", "piyasa sonrasında" ya da "seans içinde"); "önceki kapanış" ve "o anki fiyat" gerçek ve doğrulanmış olsun. Bu hisseler genelde 5 doların altındadır: aşırı oynaklık ve kayıp riski cümlesi ZORUNLU, ve bu fiyat satış fiyatı değil.
- Her gün FARKLI hisse (durum_hisse.json kullanilan_tickerlar'da olmayan), o günün yükselenlerinden; güvenilir kaynakla (Motley Fool/Yahoo/Benzinga, tarihi bugün olan sayfa) doğrula. Doğrulayamadığın fiyatı kullanma, ara fiyat UYDURMA (grafik yalnızca iki doğrulanmış fiyatı gösterir: önceki kapanış ve gün içi fiyat).
- "Zirve/kâr/giriş yaptım/aldım" yok. Ekranda ve seste "satış fiyatı değil", "kâr değil, fiyat hareketi" kalır. Yükseliş vaadi, yatırım tavsiyesi yok. Düşük fiyatlı hissede aşırı oynaklık/kayıp riskini bir cümleyle söyle.
- Bitiş kartı ve alt uyarı (disc) sonuna kadar kalır. Sonda "Yarın hangi sektöre bakalım? Teknoloji mi, enerji mi? Yorumlara yaz."
- API anahtarı dosyaya yazma. Ses/video kontrolü başarısızsa hiçbir şey paylaşma, eski videoyu tekrar yollama; sadece rapor yaz.

## Adımlar
1. osmanxxe/ayse30-kit oturumda yoksa add_repo (push) + klonla. durum_hisse.json oku. N = son_gun+1.
2. Buffer (org 6b1494829a5817de0a00fe97, TikTok channel 6b257e93b77058c0401488a6): bugüne 19:30 için zaten scheduled/sent HİSSE postu varsa dur. (13:30 Zeynep postu ayrı, ona bakma.)
3. Hisseyi seç/doğrula. hisse_cfg/gunNN.json: {"ticker","onceki","simdi","yuzde","seans"}; seans = "PİYASA ÖNCESİ" | "SEANS" | "PİYASA SONRASI" | "ÖĞLE" (grafik/uyarı kartı etiketi; kısa tut). Etiket metinlerini (bolumler/hisse_gunNN.py) ve sesi seansa göre yaz. onceki = önceki kapanış, simdi = bugünkü fiyat.
4. ses/hisse_gunNN.txt (altyazı) ve ses/hisse_gunNN_tts.txt (sesli okunacak; ticker harf harf "Bi-Bi" gibi, aynı kelime sayısı). Şablon: ses/hisse_gun01.txt (16 cümle, ~47 sn). bolumler/hisse_gunNN.py: bolumler/hisse_gun01.py'yi kopyala; "GÜN 1/YARIN GÜN 2", etiketler (KAPANIŞ ve seans fiyatı etiketleri; make_hisse.py grafiğinde 'ÖĞLE' etiketi yerine seansa uygun etiket kullan: PİYASA ÖNCESİ / SEANS / PİYASA SONRASI, haber etiketi) ve HL güncelle. Cümle sayısı = S sayısı.
5. Ses: ElevenLabs creative_generate_speech, eleven_multilingual_v2, voice_id KQTJakrZuLnQvH2n7LwW (Yelda), generations_count 1, _tts.txt tek seferde. creative_get_generations → preview_url, curl ile ses/hisse_gunNN.mp3. Süre 35-50 sn.
6. `GUN=NN STILL=1,6,9,13,18,24,30,36,42,46 python3 make_hisse.py` → chk/kontrol_hisseNN.jpg'ye Read ile bak. `GUN=NN python3 hisse_mix.py`. Render: START=0 END=16, 16-32, 32-60 (GUN=NN python3 make_hisse.py), sonra `AUDIO=ses/hisse_gunNN_mix.mp3 OUT=video/Hisse_GunNN_raw.mp4 EP=N python3 birlestir.py` (video/parcalar/ önce silinir).
7. /mnt/user-data/outputs/Hisse_GunNN.mp4'e kopyala, sync, sha256sum, upload_client_file. create_post: TikTok channel, automatic, shareNow (ya da bugün 19:30+03:00 customScheduled), assets video, text BOŞ.
8. durum_hisse.json güncelle, yeni dosyaları commit+push. En fazla 4 satır rapor.
