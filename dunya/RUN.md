# Ayşe Bu Dünyada — günlük bölüm (TikTok ayse30_gun, her akşam 19:30 İstanbul)

Kullanıcı (25 Aralık 2026): bölüm 1'e bayıldı. "30 Günde Yeni Ben" iptal, yerine bu seri. Her gün YENİ dünya/senaryo, AYNI Ayşe, AYNI sesler.

## Değişmez
- Ayşe'nin görünüşü: `draw.py` içindeki CH['ayse'] ve çizim stili DEĞİŞTİRİLMEZ. (Yeni yan karakter CH'ye bölüm dosyasında eklenebilir.)
- Sesler yalnızca bunlar (eleven_v4, Elevenlabs_MCP creative_generate_speech, tek take, neredeyse etiketsiz doğal okuma):
  - Anlatıcı (n): Fuat Han `ewgzwVywwo2pwiucAGxW`
  - Ayşe (a): Yelda `KQTJakrZuLnQvH2n7LwW`
  - Yaşlı kadın / teyze (t): Ayla `5Sv4oz4UmgctrUXTqWne`
  - Arkadaş Elif (e): Bade `yLicw52DLpAN2Snhr13z`
  - Anne (m): Gizem `9qwBNIvACdPAhDJU7Ig6`
  - Erkek karakterler konuşmaz (görünür); gerekiyorsa sözü anlatıcı aktarır. Başka ses KULLANMA.
- ElevenLabs yalnızca seslendirme. Görüntü kodla çizilir.
- Hisse serisi dosyalarına ve görevlerine dokunma.

## Senaryo formülü (60-70 sn)
1. Anlatıcı: "Bu dünyada [kural]. Ve bugün Ayşe bu dünyada."
2. Ayşe'nin acil, sıradan bir hedefi var. Kuralı ANLAMAZ, saf davranır; her denemede durum katlanır (en az 2 tırmanış).
3. Elif'le bölünmüş ekran telefon; Ayşe "Dur bir dakika..." deyip çözer, kuralı kullanmaya kalkar, ters teper.
4. Sonda anne (veya önceki espriye geri dönüş) ile son darbe.
5. Anlatıcı: "Yarın Ayşe hangi dünyaya gitsin? Yorumlara yaz."
Espriler neden-sonuç içinde olsun; alakasız/tuvalet esprisi yok (kullanıcı reddetti). Gerçek kişi, siyaset, din yok.
Yorumlarda iyi bir dünya önerisi varsa kullanabilirsin.

## Üretim (Claude kotasını az harca: motoru yeniden yazma, sadece bölüm dosyası yaz)
1. `durum.json`dan sıradaki no ve kullanılmış dünyaları oku.
2. `bolum/gunNN.py` yaz; şablon `bolum/gun01.py` (SPANS, OUT, sahneler, props). Yeni mekân: fonksiyon yazıp BG['ad']=fonk ekle.
3. Her konuşmacı için TEK ses üretimi: replikleri sırayla, aralarına `[long pause]` koy. İndir (curl) `/tmp/bolum/<harf>.mp3`.
4. SPANS: `cd /tmp/bolum && PYTHONPATH=<repo>/dunya python3 -c "from engine import split_spans; print(split_spans('a', REPLİK_SAYISI))"`.
   Üretim cevabında kelime zamanları varsa onları kullan. Her aralığın süresi repliğin uzunluğuyla uyumlu olmalı.
5. Kurulum gerekirse: `pip install cairocffi opencv-python-headless numpy scipy --break-system-packages`; yazı tipi Poppins Bold.
6. Önizleme: `python3 <repo>/dunya/engine.py <repo>/dunya/bolum/gunNN.py sheet` (PYTHONPATH aynı), sheet.jpg'ye bak, taşma/çakışma düzelt. Sonra `... render`.
7. Kontrol: ffprobe ses+görüntü var, 1080x1920, süre 50-90 sn. Geçmezse paylaşma.

## Paylaşım
- Buffer org 6b1494829a5817de0a00fe97, TikTok channel 6b257e93b77058c0401488a6. upload_asset (file) + PUT, create_post customScheduled bugün 19:30+03:00 (saat geçtiyse shareNow).
- Açıklama ASLA boş olmasın (hisse görevi boş açıklamalı videoyu kendi videosu sanıyor):
  `Ayşe bu dünyada 🌍 <bu bölümün tek cümlelik kancası>\nYarın hangi dünyaya gitsin? Yorumlara yaz 👇\n#aysebudunyada #çizgifilm #komedi #keşfet`
- Sonra `durum.json`u güncelle, bölüm dosyasını commit + push.
