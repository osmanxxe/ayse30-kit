"""Yumuşak 3D render: render(timeline, ses, cikti.mp4) | stills=[sn..] -> kontrol karesi"""
import base64, glob, math, os, subprocess, tempfile
from pathlib import Path
from multiprocessing import Process
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent; FPS = 30
ARGS = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
def _open(p, tl):
    try: b = p.chromium.launch(args=ARGS)
    except Exception:
        exe = [e for e in ["/opt/pw-browsers/chromium", *glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome")] if os.path.isfile(e)]
        b = p.chromium.launch(executable_path=exe[0], args=ARGS)
    pg = b.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: print("JS:", m.text[:300]) if m.type == "error" else None)
    f = lambda n: base64.b64encode((HERE / n).read_bytes()).decode()
    pg.set_content(f"""<style>@font-face{{font-family:Baloo;font-weight:800;src:url(data:font/woff2;base64,{f('baloo-2-latin-ext-800-normal.woff2')});unicode-range:U+0100-02FF,U+1E00-1EFF,U+20A0-20CF}}
@font-face{{font-family:Baloo;font-weight:800;src:url(data:font/woff2;base64,{f('baloo-2-latin-800-normal.woff2')});unicode-range:U+0000-00FF,U+0131,U+2000-206F,U+2190-2193}}</style><body></body>""")
    pg.add_script_tag(path=str(HERE.parent / "r3d" / "three.min.js")); pg.add_script_tag(path=str(HERE / "stage.js"))
    if errs: raise RuntimeError(errs)
    pg.evaluate("tl => window.setup(tl)", tl); return b, pg
def _jpg(pg, t): return base64.b64decode(pg.evaluate("t => window.frame(t)", t).split(",", 1)[1])
def _part(tl, n0, n1, out):
    with sync_playwright() as p:
        b, pg = _open(p, tl)
        f = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for n in range(n0, n1): f.stdin.write(_jpg(pg, n / FPS))
        f.stdin.close(); f.wait(); b.close()
def stills(tl, ts, out, cols=4, w=480):
    tmp = Path(tempfile.mkdtemp())
    with sync_playwright() as p:
        b, pg = _open(p, tl)
        for i, t in enumerate(ts): (tmp / f"k{i:03d}.jpg").write_bytes(_jpg(pg, t))
        b.close()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "1", "-i", str(tmp / "k%03d.jpg"), "-vf", f"scale={w}:-2,tile={cols}x{math.ceil(len(ts)/cols)}", "-frames:v", "1", "-q:v", "3", str(out)], check=True)
def render(tl, audio, out, t0=0, t1=None, workers=3):
    """t0/t1 verilirse yalnızca o aralığın sessiz görüntüsü (sahne düzeltmek için)"""
    tmp = Path(tempfile.mkdtemp()); a, z = round(t0 * FPS), round((t1 or tl["dur"]) * FPS); n = z - a; parts = [str(tmp / f"p{i}.mp4") for i in range(workers)]
    ps = [Process(target=_part, args=(tl, a + n * i // workers, a + n * (i + 1) // workers, parts[i])) for i in range(workers)]
    [x.start() for x in ps]; [x.join() for x in ps]; assert all(x.exitcode == 0 for x in ps), "render parçası başarısız"
    (tmp / "l.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    au = ["-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k"] if audio else []
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "l.txt"), *au, "-c:v", "copy", "-movflags", "+faststart", str(out)], check=True)
