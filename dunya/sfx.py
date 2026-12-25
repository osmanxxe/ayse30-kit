import numpy as np,subprocess
from scipy.signal import butter,sosfilt
SR=44100
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def tone(f0,f1,d,g,decay=6):
    t=np.arange(int(d*SR))/SR;f=np.linspace(f0,f1,len(t))
    return g*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-decay*t)
rng=np.random.default_rng(3)
def noise(d,lo,hi,g,env):
    n=int(d*SR);z=sosfilt(butter(2,[lo,hi],'bandpass',fs=SR,output='sos'),rng.standard_normal(n));return g*z*env(np.linspace(0,1,n))
SFX={'pop':tone(300,900,.14,.25,14),'squeak':tone(2300,2900,.35,.07,5),'whoosh':noise(.35,300,3000,.12,lambda u:np.sin(np.pi*u)**2),
'slap':noise(.18,200,5000,.6,lambda u:np.exp(-12*u)),'clap':noise(1.8,800,6000,.22,lambda u:(np.sin(u*190)>0.3)*.6+rng.random(len(u))*.7*(1-u)),
'gasp':noise(.6,500,2500,.14,lambda u:u**2*(u<.9)),'ding':tone(1320,1320,.6,.18,6),'boom':tone(120,45,.8,.7,4)}
