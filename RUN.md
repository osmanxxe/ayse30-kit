# Zeynep serisi — günlük otomasyon talimatı (TikTok: ayse30_gun, Buffer)

Her gün 13:30 (Europe/Istanbul) için yeni bölüm üretilir ve Buffer'a TikTok'a planlanır. Kod gösterme, kullanıcıya soru sorma.

## Kesin kurallar
- Seri ergen/genç izleyiciye hitap eder, okul-uyumlu kalır. Hisse senedi, yatırım, kazanç vaadi, para kazandırma reklamı ASLA girmez.
- Hikâyeyi yorumlara bakmadan SEN seç (kullanıcı onayladı). Açıklamada "en çok yazılanla devam ediyorum" deme, "hepsini okuyorum" de.
- ÖNCELİK: videonun keşfete (For You) düşüp tutması. Kanca, tempo, izlenme süresi ve doğal dil her kuralın önünde gelir; 2b'deki performans kontrolünü atlama.
- ENTRİKA VE YORUM (kullanıcı istedi): Seri sıkıcı olmamalı; her bölüm bir entrika/dram bombasıyla ilerler. Lise dramasında işe yarayan kalıplar: sevgilinin başkasıyla aldatması ve yakalanması, kıskandırma planları, ortaya çıkan gizli mesaj/fotoğraf/ses kaydı, ikili oynayan arkadaş, yalanın ortaya çıkması, sürpriz ittifak, yanlış anlaşılma. Her bölüm sonunda cevapsız bir tuhaf an (cliffhanger) kalsın. Okul-uyumlu kal: cinsellik, şiddet, bedensel detay, küfür YOK; dram duygusal ve diyalog odaklı olsun. Hikâyeyi şu hattan sür: Lara ve Zeynep çevresine bir sevgili üçgeni ekle (biri aldatıyor, biri yakalıyor, biri kıskandırmaya çalışıyor), sonra tek tek ortaya çıkar. Yorum getirmek için: sonda iki taraflı, insanları TARAF TUTTURAN soru sor ("Kim haklı: A mı B mi?", "Sen olsan ne yapardın?", "Sence kim yapıyor? Tahminini yaz"); soruyu hem sesle hem ekranda göster; tahmin sorusu ver ki izleyici tekrar bakıp yorum yazsın. Açıklamada da aynı soruyu kısaca yaz.
- Her bölüm: ilk cümle merak uyandıran KANCA; sonra "N. gün."; sonda oylama (iki seçenek) ve takip çağrısı; 17 cümle = 17 sahne; ses 35-50 sn; metin yaklaşık 90-100 kelime (KEŞFET MODU açıksa 2b(b) geçerli: 12-14 cümle, 25-35 sn, sahne sayısı cümle sayısına eşit kalır).
- osmanxxe/onurbey-2 ve osmanxxe/nasdaqmete-video repolarına DOKUNMA. API anahtarlarını dosyaya yazma.
- Ses veya video kontrolü başarısızsa o gün HİÇBİR ŞEY paylaşma, eski videoyu tekrar yollama. Sadece rapor yaz.

## Adımlar
1. Repo osmanxxe/ayse30-kit oturumda yoksa add_repo (access: push) çağır ve klonla. `durum.json` oku: son_bolum, hikaye_ozeti.
2. Buffer (organizationId 6b1494829a5817de0a00fe97, TikTok channelId 6b257e93b77058c0401488a6): list_posts ile bugün 13:30'a ya da bugüne ait zaten `scheduled` veya `sent` gönderi var mı bak. Varsa üretme, "bugün zaten planlı" diye rapor ver ve dur.
2b. PERFORMANS KONTROLÜ (yeni video üretmeden ÖNCE, her gün): Buffer list_posts (aynı organizationId + TikTok channelId, status sent, sort dueAt desc, first 3, includeMetrics true) ile bir önceki Zeynep bölümünün metriklerine bak (views, averageTimeWatched, reactions, comments, shares; metrikler ~24 saat gecikmeli güncellenir). Gönderi metni "N. GÜN" ile başlayan en son bölümü al. Sonucu durum.json'daki `performans` listesine yaz (bolum, views, ort_izleme_sn, begeni, yorum, tarih).
   - views >= 5000: aynı formülle devam et, neyin tuttuğunu (kanca türü, süre) kısaca not al.
   - views < 5000: KEŞFET MODU. Şunları uygula: (a) İlk 1-2 saniyede en güçlü kanca: ig-reel becerisindeki kanca formüllerinden 3 aday yaz, en merak uyandıranı seç; ilk cümle kısa (en fazla 8 kelime) ve cevapsız bir soru ya da şok olsun; ekranda da aynı kanca büyük yazıyla görünsün. (b) ort_izleme_sn düşükse (süreye göre %40'ın altında) bölümü kısalt: ses 25-35 sn, 12-14 cümle, hızlı sahne değişimi, her 2-3 saniyede yeni görsel olay. (c) Sonu döngü kur: son cümle ilk kancaya bağlansın ki izleyici tekrar izlesin; oylama sorusunu yorum bırakmaya zorlayacak kadar net ve iki seçenekli tut. (d) Açıklamayı kısalt: ilk satır kanca + tek arama kelimesi cümlesi, en fazla 3-4 alakalı etiket (#zeynep #çizgifilm #hikaye #keşfet gibi), etiket yığma. (e) Açıklama ve ekran yazılarını ig-human becerisiyle yapay zekâ kalıplarından temizle (uzun tire, klişe kelime yok), doğal ve samimi Türkçe kullan. (f) Video kalitesini kontrol et: renk kayması, pembe/mor ton, okunmayan yazı, ses-dudak uyumu, sessiz kalan boşluk varsa düzelt; kontrol karelerine Read ile bak. (g) Bir önceki videoda en çok izlenme düşüşü nerede olduysa (ort_izleme_sn bunu gösterir) o tür sahneyi yeni bölümde bilinçli şekilde daha hareketli yap. Hangi önlemleri uyguladığını raporda tek satırla yaz.
   - Becerilere (ig-reel, ig-human) erişemiyorsan aynı ilkeleri kendin uygula, durma.
3. N = son_bolum + 1. Hikâyeyi hikaye_ozeti'ne devam ettirerek yaz. `ses/zeynep_gunNN.txt` ve `bolumler/gunNN.py` oluştur (örnek: bolumler/gun08.py, gun09.py ve ses/zeynep_gun08.txt, gun09.txt). Cümle sayısı regex `[^.?!]+[.?!]+` ile sahne (S) sayısına eşit olmalı. `engine.py` ve `rig.py`'ye dokunma.
4. Ses: ElevenLabs bağlayıcısı creative_generate_speech, model eleven_multilingual_v2, voice_id eUUtjbi66JcWz3T4Gvvo (Ayça), generations_count 1, tüm metin tek seferde. Bitince creative_get_generations ile preview_url'i al, curl ile `ses/zeynep_gunNN.mp3` indir. Süre 35-50 sn olmalı (kit/ff.py duration); değilse metni kısalt/uzat, en fazla 1 kez yeniden üret.
5. Önizleme: `EP=N HANDLE=@ayse30_gun STILL=0.6,6,14,22,30,38 python3 make_zeynep.py` → chk/kontrol_zeyN.jpg; Read ile bak, sorun varsa planı düzelt (sadece değişen sahneyi yeniden render et).
6. Render: `EP=N HANDLE=@ayse30_gun START=0 END=21 python3 make_zeynep.py`, sonra `START=21 END=60`; `AUDIO=ses/zeynep_gunNN.mp3 OUT=video/Zeynep_GunNN_raw.mp4 EP=N python3 birlestir.py`.
7. Glow: `python3 glow.py N` (video/Zeynep_GunNN_raw.mp4 -> video/Zeynep_GunNN.mp4). Betik blend'i RGB'de yapar ve ham videoyla renk karşılaştırır; renk kayması (pembe/mor) varsa dosyayı SİLİP hata verir. Hata verirse o videoyu ASLA paylaşma; glow'suz raw'ı da paylaşma, sorunu çöz. Glow komutunu elle yazma, glow.py kullan. ffmpeg ile video+ses akışını doğrula.
8. Buffer'a yükle: videoyu /mnt/user-data/outputs/ altına kopyala, `sync`, `sha256sum`, sonra upload_client_file (file-sha256:<hash>:<yol>). Olmazsa upload_asset (file) + PUT dene.
9. create_post: channelId TikTok, schedulingType automatic, mode customScheduled, dueAt bugün 13:30+03:00 (13:30 geçtiyse mode shareNow), assets video, metadata.tiktok.title kısa başlık. Açıklama şablonu:
```
N. GÜN 😱 <kanca cümlesi>
<merak cümlesi> 👀
<A> mı, <B> mi? Yorumlara yaz, hepsini okuyorum 👇 Yarın devam için takip et!
#çizgifilm #hikaye #okul #zeynep #keşfet
```
10. `durum.json` güncelle (son_bolum, hikaye_ozeti: önceki özet + bu bölümün 2-3 cümlelik özeti, son oylama seçenekleri ve senin seçtiğin yön), bolumler/gunNN.py + ses/zeynep_gunNN.txt ile birlikte commit edip push et.
11. En fazla 5 satır Türkçe rapor: bölüm no, kanca, oylama, post durumu, harcanan ElevenLabs kredisi, hata varsa ne olduğu ve neyin paylaşılmadığı.
