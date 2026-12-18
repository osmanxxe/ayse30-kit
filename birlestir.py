"""Parça parça render edilen videoları birleştirip sesi ekler.
Kullanım: EP=4 python3 birlestir.py   (video/parcalar/*.mp4 + ses -> video/Zeynep_Gun04.mp4)"""
from ff import FFMPEG, duration as _ffdur
import os, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parent
EP = int(os.environ.get("EP", "4"))
AUDIO = os.environ.get("AUDIO", str(ROOT / "ses" / f"zeynep_gun{EP:02d}.mp3"))
OUT = os.environ.get("OUT", str(ROOT / "video" / f"Zeynep_Gun{EP:02d}.mp4"))
parts = sorted((Path(OUT).parent / "parcalar").glob("parca_*.mp4"))
lst = Path(OUT).parent / "parcalar" / "liste.txt"
lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
subprocess.run([FFMPEG, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", AUDIO,
                "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                "-movflags", "+faststart", OUT], check=True)
print("bitti:", OUT, len(parts), "parça")
