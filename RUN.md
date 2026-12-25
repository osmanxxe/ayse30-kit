> İPTAL (25 Aralık 2026, kullanıcı): "30 Günde Yeni Ben" serisi durduruldu. Yerine dunya/RUN.md.

# 30 Günde Yeni Ben (Ayşe) — günlük otomasyon (TikTok: ayse30_gun, Buffer)

Zeynep serisi 13. bölümde (23 Aralık 2026) final yaptı. 14. bölümden itibaren bu seri. Kod gösterme, kullanıcıya soru sorma.

## Seri
- Kahraman: Ayşe (art_ayse, at kuyruğu, mor kapüşonlu). Rakip/arkadaş: Asya (art_asya). Yardımcılar: anne_z, mudur, mert yerine yeni isim kullanma.
- Hedef kitle: genç kızlar. Her gün TEK küçük, uygulanabilir değişiklik + kısa bir dram + cevapsız bir an.
- Değişiklik sırası (GÜN = bölüm - 13): 1 telefonsuz sabah, 2 odanı 10 dakikada topla, 3 hayır diyebilmek, 4 erken uyku, 5 aynada kendine güzel söz, 6 ertelenen ödevi bitir, 7 dedikodusuz gün, 8 su şişeni yanında taşı, 9 derste söz al, 10 yeni biriyle tanış, 11 kıyaslamayı bırak, 12 günlük yaz, 13 teşekkür notu, 14 kendine bir saat, 15 eski küslüğü bitir, 16 planlı çalış, 17 dışarıda yürü, 18 ekran sınırı, 19 kendi tarzını giy, 20 korktuğun şeyi dene, 21 yardım iste, 22 birine yardım et, 23 harçlığını yaz (para kazanma içeriği YOK), 24 bir sayfa kitap alışkanlığı, 25 özür dile, 26 sınır koy, 27 yeni hobi, 28 kendine mektup, 29 büyük yüzleşme, 30 final.
- Süren gizem: Ayşe'nin defterine imzasız notlar geliyor ("30. güne varamayacaksın"). Kim yazdığı 29-30. günde çıkar; ipuçlarını tutarlı ver.
- YASAK: diyet, kilo, kalori, beden/yüz kusuru, "güzelleşmek için" dış görünüş baskısı, önce/sonra beden karşılaştırması, sevgili bulma taktiği, cinsellik, şiddet, küfür, hisse/yatırım/kazanç.

## Bölüm yapısı
- 11-13 cümle = aynı sayıda sahne, ses 30-35 sn.
- 1. cümle en fazla 8 kelimelik şok/merak kancası, olayın ortasından. "Gün N" sesli söylenmez.
- Sonra bugünün değişikliği net söylenir ve ekranda etiketle gösterilir ("BUGÜN: TELEFONSUZ SABAH").
- Hiçbir sahne 2,5 saniyeden uzun durağan kalmasın.
- Sonda: "Sen de yapar mısın?" tarzı soru + oylama + takip; son cümle ilk kancaya bağlansın.

## Adımlar
1. Repo osmanxxe/ayse30-kit oturumda yoksa add_repo (access: push) çağır ve klonla. durum.json oku (son_bolum, hikaye_ozeti).
2. Buffer (organizationId 6b1494829a5817de0a00fe97, TikTok channelId 6b257e93b77058c0401488a6): bugün (Europe/Istanbul) için açıklaması "GÜN" ile başlayan `scheduled` ya da `sent` gönderi varsa üretme, rapor ver ve dur. (Açıklaması boş akşam hisse gönderileri sayılmaz.)
3. Performans: son 3 gönderinin views ve averageTimeWatched değerine bak, durum.json `performans` listesine yaz. 5000 altındaysa kancayı ve tempoyu güçlendir; erişebiliyorsan ig-reel ve ig-human becerilerini kullan.
4. N = son_bolum + 1, GÜN = N - 13. `ses/zeynep_gunNN.txt` ve `bolumler/gunNN.py` yaz (örnek: bolumler/gun13.py). Bölüm dosyasının başına `IK = "ayse"` ve `DAY = <GÜN>` koy. Asya için: `ASY = lambda p="scheme", x=520, s=0.95: ("asya", x, s, p, True)`. `ses/zeynep_gunNN_w.json` varsa SİL (eski paketten kalma zamanlar).
5. Ses: ElevenLabs creative_generate_speech, eleven_multilingual_v2, voice_id eUUtjbi66JcWz3T4Gvvo (Ayça), generations_count 1; creative_get_generations → preview_url, curl ile ses/zeynep_gunNN.mp3.
6. Önizleme: `EP=N HANDLE=@ayse30_gun STILL=0.6,6,12,18,24,30 python3 make_zeynep.py`, chk/kontrol_zeyN.jpg'ye Read ile bak.
7. Render: `START=0 END=17` ve `START=17 END=60` ile iki parça (önce video/parcalar silinmiş olsun), `AUDIO=ses/zeynep_gunNN.mp3 OUT=video/Zeynep_GunNN_raw.mp4 EP=N python3 birlestir.py`, `python3 glow.py N`. Glow hata verirse paylaşma.
8. /mnt/user-data/outputs/ altına kopyala, sync, sha256sum, upload_client_file. create_post: automatic, customScheduled, bugün 13:30+03:00 (geçtiyse shareNow). Açıklama: "<GÜN>. GÜN ✨ <kanca>\nSen de yapar mısın? Yorumlara yaz 👇\n#30gün #yeniben #çizgifilm #keşfet"
9. durum.json güncelle (son_bolum, hikaye_ozeti, verilen ipuçları), yeni dosyaları commit + push.
10. En fazla 5 satır Türkçe rapor. Ses/video kontrolü başarısızsa hiçbir şey paylaşma. API anahtarlarını dosyaya yazma. osmanxxe/onurbey-2 ve nasdaqmete-video'ya dokunma. Hisse serisi dosyalarına (RUN_HISSE.md, durum_hisse.json, make_hisse.py) dokunma.
