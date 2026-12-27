# Ayşe Bu Dünyada — günlük bölüm (TikTok ayse30_gun, her akşam 19:30 İstanbul)

Kullanıcı 25 Aralık 2026: yeni tarzı ("para yazan dünya", bolum/gun02.py) "bayağı beğendim, entegre et" diye onayladı. ŞABLON BUDUR.
Örnek aldığı videolar: "Nedim bu dünyada" tarzı (kafanın üstünde canlı sayaç/gösterge, kalabalık gerçek mekânlar, doğal konuşma).

## Kullanıcının istedikleri
- İnsansı karakterler (insan.py), 2-3 kişiyle sınırlı kalma: her bölümde farklı yan karakterler, arkada kalabalık.
- Konuşmalar gerçek insan gibi: "oğlum, kızım, abla, amca, ya, yani"; kısa, laf sokmalı, yapay cümle yok.
- Viral kural: görsel olarak anında anlaşılan (sayaç, renk, boy, rozet...). Örnek fikirler: sarı olan her şey değerli ama altın değil; boyu uzun olan saygı görür, herkes topuklu giyer.
- Süre 60-120 sn (2 dakikayı ASLA geçme).

## Gerilim + komedi (kullanıcı, 27 Aralık 2026: ZORUNLU, her bölümde)
- İlk saniye: hikâyenin en tehlikeli anından kanca (Ayşe köşeye sıkışmış), sonra "Üç dakika önce her şey normaldi" tarzı geri dönüş.
- Sürekli bir tehdit: geri sayım / azalan gösterge, tik-tak ve kalp atışı sesi, gittikçe yaklaşan yakın çekim.
- Her 10-15 saniyede bir yeni ters köşe veya gülünç an; açıklamadan önce kısa sessizlik.
- Finalde beklenmedik büyük sürpriz (en komik darbe en sonda). Keyifli kalsın, karanlık olmasın.
- Örnek: bolum/gun03.py.

## Değişmez
- Ayşe: insan.CH['ayse'] (uzun saç, kırmızı toka, sarı ceket, kot). Değiştirme.
- Ayşe'nin sesi ve sabit sesler (eleven_v4, Elevenlabs_MCP creative_generate_speech, generations_count 1; kısa İngilizce yön etiketi serbest: [shocked], [whispering]):
  - Anlatıcı n: Fuat Han `ewgzwVywwo2pwiucAGxW`
  - Ayşe a: Yelda `KQTJakrZuLnQvH2n7LwW`
  - Anne: Gizem `9qwBNIvACdPAhDJU7Ig6`
  - Teyze: Ayla `5Sv4oz4UmgctrUXTqWne`
  - Kadın arkadaş: Bade `yLicw52DLpAN2Snhr13z`
  - Genç/orta yaş erkek: Hasan Yasin `tILIOdKERNNbBHVEXk7I`
  - Yaşlı erkek: Ergun Kalbak `0DihkedLJYKoWg7H1u4d`
- ElevenLabs YALNIZCA seslendirme (bölüm başı ~1200 kredi; boşa tekrar üretme). Görüntü kodla çizilir.
- Gerçek kişi, siyaset, din, tuvalet esprisi yok. Hisse serisi dosyalarına/görevlerine dokunma.

## Senaryo
1. Kanca (ileriden 3 kısa replik: kuralın en absürt anı).
2. Anlatıcı: "Bu dünyada [kural]." + "Ve bugün Ayşe bu dünyada."
3. Evde/ilk fark ediş (aile ile komik diyalog) → dışarıda günlük mekânda tırmanış (kalabalık, herkes kurala göre davranır).
4. "Dur bir dakika ya..." → kuralı kullanır → önce harika, sonra ters teper → her şey geri döner → son darbe.
5. "Yarın Ayşe hangi dünyaya gitsin? Yorumlara yaz."
Her gün yeni dünya (durum.json'daki kullanılanlara bak).

## Üretim (Claude kotasını az harca: motoru/çizimi yeniden yazma)
1. `bolum/gunNN.py` yaz: gun02.py'yi şablon al (L=replik, P=sessiz an, a()=karakter, val=kafadaki sayaç, S/CU/SPLIT). Ortak kod sahne.py.
   Yeni mekân mekan.py'ye, yeni karakter insan.CH'ye eklenir; başka göstergeli dünya için sahne.py'deki `bub` yerine bölüm dosyasında yeni `bub(c,A,b,t,cam)` tanımla. Konuşan karakter anahtarları COL'da olmalı.
2. Konuşmacı başına TEK ses: replikler sırayla, aralarında `[long pause]`. curl ile `/tmp/bolum/<anahtar>.mp3` (anahtar: n, a, anne, teyze, sofor, amca...).
3. Kelime zamanlarından spans.json yaz ({"a":[[bas,bitis],...]}), sonra `cd /tmp/bolum && python3 <repo>/dunya/ses.py spans.json`.
4. Kurulum: `pip install cairocffi opencv-python-headless numpy scipy --break-system-packages`; yazı tipi Poppins Bold.
5. `cd /tmp/bolum && PYTHONPATH=<repo>/dunya python3 <repo>/dunya/engine.py <repo>/dunya/bolum/gunNN.py sheet` → sheet.jpg'de taşma/çakışma bak, düzelt → `render` (timeout 600000).
6. Kontrol: ffprobe 1080x1920, ses+görüntü, 60-120 sn. Geçmezse paylaşma.

## Paylaşım
- Buffer org 6b1494829a5817de0a00fe97, TikTok channel 6b257e93b77058c0401488a6. upload_asset (file) + PUT, create_post customScheduled bugün 19:30+03:00 (geçtiyse shareNow).
- Açıklama ASLA boş olmasın (hisse görevi boş açıklamalıyı kendi videosu sanıyor):
  `Ayşe bu dünyada 🌍 <tek cümlelik kanca>\nYarın hangi dünyaya gitsin? Yorumlara yaz 👇\n#aysebudunyada #çizgifilm #komedi #keşfet`
- Sonra durum.json güncelle, bölüm dosyasını commit + push.
