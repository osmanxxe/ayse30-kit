"""3D render: render(timeline, ses_dosyasi, cikti.mp4)  |  stills=[sn,...] ile kontrol karesi (cikti .jpg).
Gerekenler: pip install playwright (chromium ortamda hazır değilse: python3 -m playwright install chromium), ffmpeg."""
import base64, glob, math, subprocess, sys, json, tempfile, os
from pathlib import Path
from multiprocessing import Process
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent; FPS = 24
ARGS = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
def _open(p, tl):
    kw = dict(args=ARGS)
    try: b = p.chromium.launch(**kw)
    except Exception:
        exe = [e for e in ["/opt/pw-browsers/chromium", *glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome")] if os.path.isfile(e)]
        b = p.chromium.launch(executable_path=exe[0], **kw)
    pg = b.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    font = base64.b64encode((ROOT.parent / "fonts" / "Anton.ttf").read_bytes()).decode()
    pg.set_content(f"<style>@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{font})}}</style><body></body>")
    pg.add_script_tag(path=str(ROOT / "three.min.js")); pg.add_script_tag(path=str(ROOT / "stage.js"))
    if errs: raise RuntimeError(errs[0])
    pg.evaluate("tl => window.setup(tl)", tl); return b, pg
def _jpg(pg, t): return base64.b64decode(pg.evaluate("t => window.frame(t)", t).split(",", 1)[1])
def _part(tl, n0, n1, out):
    with sync_playwright() as p:
        b, pg = _open(p, tl)
        f = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for n in range(n0, n1): f.stdin.write(_jpg(pg, n / FPS))
        f.stdin.close(); f.wait(); b.close()
def render(tl, audio, out, stills=None, workers=2):
    out = str(out); os.makedirs(os.path.dirname(out) or ".", exist_ok=True); tmp = Path(tempfile.mkdtemp())
    if stills:
        with sync_playwright() as p:
            b, pg = _open(p, tl)
            for i, t in enumerate(stills): (tmp / f"k{i:03d}.jpg").write_bytes(_jpg(pg, min(t, tl["dur"] - .01)))
            b.close()
        cols = min(6, len(stills))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "1", "-i", str(tmp / "k%03d.jpg"), "-vf", f"scale=360:640,tile={cols}x{math.ceil(len(stills)/cols)}", "-frames:v", "1", out], check=True)
        print("kontrol:", out); return
    n = int(tl["dur"] * FPS); parts = [str(tmp / f"p{i}.mp4") for i in range(workers)]
    ps = [Process(target=_part, args=(tl, n * i // workers, n * (i + 1) // workers, parts[i])) for i in range(workers)]
    [x.start() for x in ps]; [x.join() for x in ps]
    assert all(x.exitcode == 0 for x in ps), "render parçası başarısız"
    (tmp / "l.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "l.txt"), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    print("bitti:", out, round(tl["dur"], 1), "sn")
