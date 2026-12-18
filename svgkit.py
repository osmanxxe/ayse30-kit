"""SVG -> PNG yardımcıları. Bütün çizimler 720x1280 koordinatında yazılır, 2x (1440x2560) PNG olarak kaydedilir.
cairosvg varsa onu, yoksa rsvg-convert'i kullanır."""
import os, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
W, H = 720, 1280
S = 2                      # çizim ölçeği: PNG'ler 2x üretilir, kamera yakınlaşınca bulanıklaşmasın diye
K = "#1b1620"              # TEK kontur rengi (siyaha yakın mürdüm). Her yerde bu kullanılır.
SW = 6                     # ana kontur kalınlığı (720-uzayında). Detay çizgileri 3-4.

def svg(body, w=W, h=H):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*S}" height="{h*S}" '
            f'viewBox="0 0 {w} {h}">{body}</svg>')

def render(folder, name, body, w=W, h=H):
    out = ROOT / folder
    out.mkdir(parents=True, exist_ok=True)
    src = svg(body, w, h)
    png = out / f"{name}.png"
    try:
        import cairosvg
        cairosvg.svg2png(bytestring=src.encode("utf-8"), write_to=str(png))
    except ImportError:
        p = out / f"{name}.svg"
        p.write_text(src, encoding="utf-8")
        subprocess.run(["rsvg-convert", str(p), "-o", str(png)], check=True)
        p.unlink()
    return png
