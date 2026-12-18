# Zeynep serisi — günlük otomasyon talimatı (TikTok: ayse30_gun, Buffer)

Her gün 13:30 (Europe/Istanbul) için yeni bölüm üretilir ve Buffer'a TikTok'a planlanır. Kod gösterme, kullanıcıya soru sorma.

## Kesin kurallar
- Seri ergen/genç izleyiciye hitap eder, okul-uyumlu kalır. Hisse senedi, yatırım, kazanç vaadi, para kazandırma reklamı ASLA girmez.
- Hikâyeyi yorumlara bakmadan SEN seç (kullanıcı onayladı). Açıklamada "en çok yazılanla devam ediyorum" deme, "hepsini okuyorum" de.
- Her bölüm: ilk cümle merak uyandıran KANCA; sonra "N. gün."; sonda oylama (iki seçenek) ve takip çağrısı; 17 cümle = 17 sahne; ses 35-50 sn; metin yaklaşık 90-100 kelime.
- osmanxxe/onurbey-2 ve osmanxxe/nasdaqmete-video repolarına DOKUNMA. API anahtarlarını dosyaya yazma.
- Ses veya video kontrolü başarısızsa o gün HİÇBİR ŞEY paylaşma, eski videoyu tekrar yollama. Sadece rapor yaz.

## Adımlar
1. Repo osmanxxe/ayse30-kit oturumda yoksa add_repo (access: push) çağır ve klonla. `durum.json` oku: son_bolum, hikaye_ozeti.
2. Buffer (organizationId 6b1494829a5817de0a00fe97, TikTok channelId 6b257e93b77058c0401488a6): list_posts ile bugün 13:30'a ya da bugüne ait zaten `scheduled` veya `sent` gönderi var mı bak. Varsa üretme, "bugün zaten planlı" diye rapor ver ve dur.
3. N = son_bolum + 1. Hikâyeyi hikaye_ozeti'ne devam ettirerek yaz. `ses/zeynep_gunNN.txt` ve `bolumler/gunNN.py` oluştur (örnek: bolumler/gun08.py, gun09.py ve ses/zeynep_gun08.txt, gun09.txt). Cümle sayısı regex `[^.?!]+[.?!]+` ile sahne (S) sayısına eşit olmalı. `engine.py` ve `rig.py`'ye dokunma.
4. Ses: ElevenLabs bağlayıcısı creative_generate_speech, model eleven_multilingual_v2, voice_id eUUtjbi66JcWz3T4Gvvo (Ayça), generations_count 1, tüm metin tek seferde. Bitince creative_get_generations ile preview_url'i al, curl ile `ses/zeynep_gunNN.mp3` indir. Süre 35-50 sn olmalı (kit/ff.py duration); değilse metni kısalt/uzat, en fazla 1 kez yeniden üret.
5. Önizleme: `EP=N HANDLE=@ayse30_gun STILL=0.6,6,14,22,30,38 python3 make_zeynep.py` → chk/kontrol_zeyN.jpg; Read ile bak, sorun varsa planı düzelt (sadece değişen sahneyi yeniden render et).
6. Render: `EP=N HANDLE=@ayse30_gun START=0 END=21 python3 make_zeynep.py`, sonra `START=21 END=60`; `AUDIO=ses/zeynep_gunNN.mp3 OUT=video/Zeynep_GunNN_raw.mp4 EP=N python3 birlestir.py`.
7. Glow (tek kodlama). ÖNEMLİ: blend mutlaka RGB'de yapılmalı (`format=gbrp` ile başla); yoksa ffmpeg YUV renk düzlemlerini de screen'leyip videoyu PEMBE/MOR yapar (19 Aralık hatası). `ffmpeg -y -i video/Zeynep_GunNN_raw.mp4 -vf "format=gbrp,split[a][b];[b]curves=all='0/0 0.7/0 1/1',gblur=sigma=14[g];[a][g]blend=all_mode=screen:all_opacity=0.6,eq=saturation=1.1:contrast=1.03" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart video/Zeynep_GunNN.mp4`. ffmpeg ile video+ses akışını doğrula.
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
