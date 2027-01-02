# Video kalite listesi (kullanıcı, 2 Ocak 2027)

Bu liste yalnızca İŞÇİLİKTİR. RUN dosyalarındaki kuralları (görüntü tarzı, sesler, süre, metin kalıbı, paylaşım) DEĞİŞTİRMEZ;
çelişirse RUN dosyası geçerlidir. Soru sorma, onay bekleme, ElevenLabs ile görsel/video üretme. Kotayı az harca.

## Render'dan önce (kareye bakarak)
- İlk kare sessiz ve telefon boyunda olayı anlatıyor; ilk saniyede tuhaf/tehlikeli bir şey var.
- Her planda tek net eylem; 3-4 sn'den uzun durağan görüntü yok.
- Eylem, söylendiği kelimenin karesinde olur (hareket 4-8 kare önce başlar).
- Yüzleri, tabelayı ve espriyi altyazı veya eşya kapatmıyor; kafalar üstten kesilmiyor.
- El tuttuğuna değiyor, ayaklar yerde, hiçbir şey birbirinin içinden geçmiyor.
- Yalnız sahne ortasına değil, her sahnenin SON saniyesine ve darbe/düşme anlarına da bak.

## Ses
- Asıl espriden 0,1-0,3 sn önce müzik tamamen kesilir, sonra tek küçük ses gelir.
- Darbe sesleri görüntüyle aynı karede; darbede müzik kısılır; ses (konuşma) her şeyin üstünde.
- Hedef: yaklaşık -14 LUFS, tepe -1,5 dB.

## Paylaşmadan önce
- `python3 kalite_kontrol.py <video.mp4>` çalıştır. "BAK" satırı varsa bir kez düzeltmeyi dene (yalnız değişen kısmı yeniden üret).
  Bu kontrol tek başına paylaşımı DURDURMAZ; paylaşımı durduran kurallar RUN dosyasındakilerdir.
- Bitmiş MP4'ten birkaç kareye bak.
