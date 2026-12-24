"""How far each sound effect stands above the music, in the range a phone speaker plays:  python levels.py <work folder>"""
import sys,numpy as np,soundfile as sf
from scipy import signal
from plan import *
W=sys.argv[1]; f=lambda n:(lambda q:signal.sosfiltfilt(signal.butter(4,(300,8000),'bp',fs=q[1],output='sos'),q[0].mean(1)))(sf.read(f'{W}/part_{n}.wav')); v,m,x=f('voice'),f('music_under'),f('effects_in'); sr=48000; s=lambda k,fr=0:(START[k]+fr)/FPS
def lvl(a,t,d=.05): i=int(t*sr); w=int(d*sr); return max(10*np.log10((a[j:j+w]**2).mean()+1e-12) for j in range(i,i+int(.16*sr),w//2))
for n,t in (('message',.15),('bed',s('bed',14)),('chair',s('chair',13)),('walker step 1',s('walker',8)),('walker step 2',s('walker',17)),('wheelchair stop',s('wchair',19)),('gloves',s('supplies',7)),('jar',s('supplies',19)),('check mark',12.28),('boxes',s('front')+.02),('doorbell',s('front')+.95)):
    print(f'{n:16s} {lvl(x,t)-lvl(m,t):+4.0f} dB against the music, {lvl(x,t)-10*np.log10((v[np.abs(v)>.01]**2).mean()):+4.0f} dB against the narration')
