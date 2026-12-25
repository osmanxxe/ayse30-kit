"""Ses hazırlığı: cd /tmp/bolum && python3 <repo>/dunya/ses.py spans.json
spans.json = kelime zamanlarından çıkarılan orijinal aralıklar. Sesleri 1.07x hızlandırır, aralıkları ölçekler (bir kez çalıştır)."""
import json,sys,subprocess
H=1.07
d=json.load(open(sys.argv[1]))
for k in d:
    subprocess.run(['ffmpeg','-v','error','-y','-i',k+'.mp3','-af',f'atempo={H}','-b:a','192k','_t.mp3'],check=True);subprocess.run(['mv','_t.mp3',k+'.mp3'],check=True)
json.dump({k:[[round(x/H,2) for x in p] for p in v] for k,v in d.items()},open(sys.argv[1],'w'))
