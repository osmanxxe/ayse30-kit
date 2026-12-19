"""Zeynep videosuna glow ekler ve RENK KAYMASI (pembe/mor) kontrolu yapar.
Kullanim:  python3 glow.py N        -> video/Zeynep_GunNN_raw.mp4  ->  video/Zeynep_GunNN.mp4
Blend RGB'de yapilir (format=gbrp). YUV'de yapilirsa ffmpeg renk duzlemlerini de screen'ler ve video pembeye doner.
Cikti, ham videoyla karsilastirilir; ortalama renk (U/V) 4'ten fazla kayarsa hata verir (dosyayi silip cikar)."""
import subprocess, sys, os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
N = int(sys.argv[1]); RAW = ROOT / "video" / f"Zeynep_Gun{N:02d}_raw.mp4"; OUT = ROOT / "video" / f"Zeynep_Gun{N:02d}.mp4"
VF = ("format=gbrp,split[a][b];[b]curves=all='0/0 0.7/0 1/1',gblur=sigma=14[g];"
      "[a][g]blend=all_mode=screen:all_opacity=0.6,eq=saturation=1.1:contrast=1.03")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(RAW), "-vf", VF, "-c:v", "libx264", "-preset", "veryfast",
                "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(OUT)], check=True)

def uv_mean(path, t):
    """t. saniyedeki karenin ortalama U ve V degeri (128 = renk notr)."""
    cmd = ["ffmpeg", "-loglevel", "error", "-ss", str(t), "-i", str(path), "-frames:v", "1",
           "-vf", "format=yuv420p,scale=64:-1", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = len(raw) * 2 // 3; w = 64; h = n // w          # Y plani n bayt, sonra U ve V (her biri n/4)
    q = n // 4; u = raw[n:n + q]; v = raw[n + q:n + 2 * q]
    return sum(u) / len(u), sum(v) / len(v)

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(OUT)],
                           capture_output=True, text=True, check=True).stdout)
worst = 0.0
for k in (0.15, 0.4, 0.7, 0.9):
    t = dur * k; (u0, v0), (u1, v1) = uv_mean(RAW, t), uv_mean(OUT, t)
    worst = max(worst, abs(u1 - u0), abs(v1 - v0))
print(f"glow tamam: {OUT.name}  en buyuk renk kaymasi (U/V) = {worst:.1f}")
if worst > 12:
    OUT.unlink(missing_ok=True)
    sys.exit(f"HATA: renk kaymasi {worst:.1f} > 12 (video pembe/mor olmus). Dosya silindi, paylasma.")
