"""Mix narration, music and effects:  python mix.py <narration folder> <work folder> <out.wav>"""
import sys,subprocess,re,numpy as np,soundfile as sf
from scipy import signal
from plan import *
VD,W,OUT=sys.argv[1:4]; SR=48000; N=int(SECS*SR); rng=np.random.default_rng(3)
def flt(a,kind,f,order=2): return signal.sosfiltfilt(signal.butter(order,f,kind,fs=SR,output='sos'),a,axis=0)
def peak(a,f0,db,q=1.0):                                         # gentle bell-shaped tone control
    A=10**(db/40); w=2*np.pi*f0/SR; al=np.sin(w)/(2*q); return signal.lfilter([1+al*A,-2*np.cos(w),1-al*A],[1+al/A,-2*np.cos(w),1-al/A],a)
def squeeze(a,th=-24,ratio=2.6,att=.004,rel=.09):                 # evens out loud and quiet words
    e=np.abs(a); g=np.exp(-1/(att*SR)),np.exp(-1/(rel*SR)); k=48; m=e[:len(e)//k*k].reshape(-1,k).max(1); s=0.; o=np.empty(len(m)); ga,gr=np.exp(-k/(att*SR)),np.exp(-k/(rel*SR))
    for i,x in enumerate(m): s=(ga if x>s else gr)*s+(1-(ga if x>s else gr))*x; o[i]=s
    db=20*np.log10(np.interp(np.arange(len(a)),np.arange(len(o))*k+k/2,o)+1e-6); return a*10**(-np.maximum(0,db-th)*(1-1/ratio)/20)
V=np.zeros(N+SR)
for n,at in VO:
    a,sr=sf.read(f"{VD}/{'ef_dora' if n=='es' else 'af_heart'}_{n}.wav"); a=signal.resample_poly(a,SR,sr); a=flt(a,'hp',75); a=peak(a,240,-1.5); a=peak(a,3400,2.2,.9); a=peak(a,10500,1.5,.8); a=squeeze(a/np.abs(a).max()*.7)
    act=np.abs(a)>.02; a=a/np.sqrt((a[act]**2).mean())*10**(-19/20); f=int(.006*SR); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f); i=int(at*SR); V[i:i+len(a)]+=a
V=V[:N]; M=sf.read(W+'/music.wav')[0][:N]; X=sf.read(W+'/effects.wav')[0][:N]
e=np.sqrt(signal.sosfiltfilt(signal.butter(1,5,'lp',fs=SR,output='sos'),V**2).clip(0)); duck=np.clip(e/10**(-24/20),0,1); duck=signal.sosfiltfilt(signal.butter(1,2.2,'lp',fs=SR,output='sos'),duck).clip(0,1)
M=M/np.sqrt((M**2).mean())*10**(-22.5/20); hole=np.stack([peak(M[:,c],1900,-3.5,.7) for c in (0,1)],1); d=duck[:,None]; M=(M*(1-d)+hole*d)*10**(-7.5*d/20)
t=np.arange(int(.35*SR))/SR; ir=rng.normal(0,1,(len(t),2))*np.exp(-t/.07)[:,None]; ir=flt(ir,'bp',(350,6000)); ir/=np.sqrt((ir**2).sum(0)); room=np.stack([signal.fftconvolve(V,ir[:,c])[:N] for c in (0,1)],1)
v=V[:,None]*np.ones((1,2))+.055*room; X=X*2.3; mix=v+M+X
for n,q in (('voice',v),('music_under',M),('effects_in',X)): sf.write(f'{W}/part_{n}.wav',q,SR,subtype='FLOAT')      # kept so the balance can be checked
def loud(a,f): sf.write(f,a,SR,subtype='FLOAT'); r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
def limit(a,c=10**(-1.6/20)):                                      # catches peaks without audible pumping
    p=np.abs(a).max(1); k=int(.004*SR); from scipy.ndimage import maximum_filter1d,uniform_filter1d; g=np.minimum(1,c/np.maximum(maximum_filter1d(p,2*k+1),1e-9)); return a*uniform_filter1d(g,k)[:,None]
g=0
for _ in range(3): I,P=loud(limit(mix*10**(g/20)),W+'/t.wav'); g+=-14-I
out=limit(mix*10**(g/20)); I,P=loud(out,OUT); print('loudness',I,'LUFS, highest peak',P,'dB')
on=duck>.6; r=lambda a:10*np.log10((flt(a.mean(1) if a.ndim>1 else a,'bp',(300,4000))[on]**2).mean()); print('narration above music while speaking:',round(r(v)-r(M),1),'dB; above effects:',round(r(v)-r(X),1),'dB')
