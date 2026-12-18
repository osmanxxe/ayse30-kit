"""ffmpeg bulucu: sistemde ffmpeg yoksa  pip install imageio-ffmpeg  ile gelen ffmpeg kullanılır. ffprobe gerekmez."""
import re, shutil, subprocess
def _find():
    p = shutil.which("ffmpeg")
    if p: return p
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        raise SystemExit("ffmpeg yok: 'pip install imageio-ffmpeg' çalıştır.")
FFMPEG = _find()
def duration(path):
    err = subprocess.run([FFMPEG, "-i", str(path)], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)
