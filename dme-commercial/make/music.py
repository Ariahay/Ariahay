"""Original music and sound effects:  python music.py <soundfont.sf2> <work folder>"""
import sys,os,subprocess,numpy as np,soundfile as sf,mido
from scipy import signal
from plan import *
SF,W=sys.argv[1:3]; os.makedirs(W,exist_ok=True); SR=48000; N=int((SECS+.02)*SR); rng=np.random.default_rng(11)
n={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def p(s): return n[s[:-1]]+12*(int(s[-1])+1)
def stem(name,prog,notes,ch=0,loose=.008,vel=7):
    """notes: (beat, length in beats, pitch, loudness 1-127)"""
    m=mido.MidiFile(ticks_per_beat=480); t=mido.MidiTrack(); m.tracks.append(t); t.append(mido.MetaMessage('set_tempo',tempo=600000)); ev=[]
    if ch!=9: t.append(mido.Message('program_change',program=prog,channel=ch))
    for b0,l,q,v in notes:
        s=max(0,b0+rng.normal(0,loose)/BEAT); v=int(np.clip(v+rng.normal(0,vel),12,124)); q=p(q) if isinstance(q,str) else q; ev+=[(s,1,q,v),(s+l*.97,0,q,0)]
    ev.sort(); last=0
    for s,on,q,v in ev: k=int(round(s*480)); t.append(mido.Message('note_on' if on else 'note_off',note=q,velocity=v,time=k-last,channel=ch)); last=k
    m.save(f'{W}/{name}.mid'); subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.6','-r',str(SR),'-F',f'{W}/{name}.wav',SF,f'{W}/{name}.mid'],check=True,capture_output=True)
    a,_=sf.read(f'{W}/{name}.wav',always_2d=True); o=np.zeros((N,2)); k=min(N,len(a)); o[:k]=a[:k,:2]; return o
CH=[(8,4,'D2',['D3','A3','D4','F#4','A4']),(12,4,'C#2',['C#3','A3','C#4','E4','A4']),(16,4,'B1',['B2','A3','D4','F#4','A4']),(20,4,'G1',['G2','G3','B3','D4','A4']),(24,2,'F#2',['F#2','A3','D4','F#4','A4']),(26,1,'E2',['E3','G3','B3','D4','G4']),
(32,4,'D2',['D3','A3','D4','F#4','A4']),(36,2,'C#2',['C#3','A3','C#4','E4','A4']),(38,2,'B1',['B2','A3','D4','F#4','B4']),(40,2,'G1',['G2','G3','B3','D4','A4']),(42,2,'A1',['A2','A3','C#4','E4','A4'])]
piano=[(1.5,1,'A4',44),(2,1,'D5',50),(2.5,1.5,'F#5',52),(3,2,'E5',46),(0,4,'D3',38),(0,4,'A3',34)]
piano+=[(4+i*.5,1.2,q,v) for i,(q,v) in enumerate(zip(['G2','D4','G4','B4','A4','D4','B4','D5'],[46,42,46,54,48,42,52,60]))]
for b0,l,bs,v in CH: piano+=[(b0,l,v[0],50)]+[(b0+(0 if k<2 else 0),1.6,q,46) for k,q in enumerate(v[1:4])]
for b0,q in ((8,'F#5'),(10,'A5'),(12,'E5'),(14,'A5'),(16,'D5'),(18,'F#5'),(20,'B4'),(22,'D5'),(24,'F#5')): piano+=[(b0,1.8,q,58)]
piano+=[(28,2,'G2',52),(28,2,'D3',44),(28,2,'B3',50),(28,2,'G4',52),(28,1.5,'B4',62),(29,1,'A4',54),(29.5,1,'D5',60),(30,2,'A2',50),(30,2,'E3',44),(30,2,'C#4',48),(30,1.5,'E5',62),(31,1,'D5',54),(31.5,.6,'C#5',52)]
piano+=[(32,1.8,'D5',62),(34,1.8,'F#5',54),(36,1.8,'E5',56),(38,1.8,'D5',54),(40,1.8,'B4',54),(42,1.8,'C#5',56),(44,2,'D2',58),(44,2,'A2',50),(44,2,'D4',56),(44,2,'F#4',56),(44.04,2,'A4',56),(44.08,2,'D5',62)]
gtr=[]; pat=[0,2,3,4,3,2,4,3]
for b0,l,bs,v in CH:
    for i in range(int(l*2)): gtr+=[(b0+i*.5,.9,v[pat[i%8]],64 if i%4==0 else 52)]
gtr+=[(44,2,q,56) for q in ('D3','A3','D4','F#4')]
strum=[]
for b0,l,bs,v in CH:
    for i in range(int(l)):
        for k,q in enumerate(v[1:]): strum+=[(b0+i+(.5 if i%2 else 0)+k*.018,.55,q,44 if i%2 else 50)]
bass=[]
for b0,l,bs,v in CH: bass+=[(b0,1.4,bs,72)]+([(b0+1.5,.5,bs,58),(b0+2,1.4,bs,68)] if l>=4 else [])+([(b0+1.5,.5,bs,56)] if l==2 else [])
bass+=[(44,2,'D2',70)]
padc=[(0,4.1,['D3','A3','E4']),(4,4.1,['G2','D3','B3','D4']),(8,4.1,['D3','A3','F#4']),(12,4.1,['C#3','A3','E4']),(16,4.1,['B2','F#3','D4']),(20,4.1,['G2','D3','B3']),(24,2.1,['F#2','D3','A3']),(26,1.1,['E3','G3','B3']),(27,1.1,['A2','E3','A3','D4']),(28,2.1,['G2','D3','B3','G4']),(30,2.1,['A2','E3','C#4','A4']),(32,4.1,['D3','A3','F#4']),(36,2.1,['C#3','A3','E4']),(38,2.1,['B2','F#3','D4']),(40,2.1,['G2','D3','B3']),(42,2.1,['A2','E3','C#4']),(44,1.8,['D3','A3','F#4','D5'])]
pad=[(b0,l,q,50) for b0,l,v in padc for q in v]; strings=[(b0,l,q,(58 if 28<=b0<32 else 42)) for b0,l,v in padc if b0>=16 for q in v[1:]]
glock=[(27+i*.25,.4,q,60+4*i) for i,q in enumerate(('A5','D6','F#6','A6'))]+[(28,2,'D6',66)]+[(32.0+i*.25,1.2,q,70) for i,q in enumerate(('D6','F#6','A6','D7'))]+[(44+i*.17,2,q,58) for i,q in enumerate(('D6','A6','D7'))]
glock+=[(b0,.8,q,46) for b0,q in ((8,'D6'),(10,'F#6'),(12,'E6'),(14,'A6'),(16,'B6'))]
pizz=[(27+i*.25,.25,q,84) for i,q in enumerate(('A3','D4','F#4','A4'))]+[(b0,.3,q,60) for b0,q in ((8,'D4'),(10,'D4'),(12,'C#4'),(14,'C#4'),(16,'B3'))]
drums=[]
for b0 in [x for x in range(8,44) if not 27<=x<32]:
    drums+=[(b0,.2,82,46),(b0+.5,.2,82,34)]+([(b0,.2,36,62)] if b0%2==0 else [(b0,.2,37,38),(b0,.2,39,30)])
drums+=[(43.5,.2,36,46),(44,.2,36,60),(44,1.5,49,26),(32,1.5,49,34),(8,1.5,49,30)]
S={}
for name,prog,notes,ch in (('piano',0,piano,0),('guitar',24,gtr,1),('strum',25,strum,2),('bass',32,bass,3),('pad',89,pad,4),('strings',48,strings,5),('glock',9,glock,6),('pizz',45,pizz,7),('drums',0,drums,9)): S[name]=stem(name,prog,notes,ch)
def eq(a,lo=None,hi=None): 
    if lo: a=signal.sosfiltfilt(signal.butter(2,lo,'hp',fs=SR,output='sos'),a,axis=0)
    if hi: a=signal.sosfiltfilt(signal.butter(2,hi,'lp',fs=SR,output='sos'),a,axis=0)
    return a
def pan(a,x): m=a.mean(1); return np.stack([m*np.cos((x+1)*np.pi/4),m*np.sin((x+1)*np.pi/4)],1)*1.2
def level(a,db): r=np.sqrt((a[np.abs(a).max(1)>1e-3]**2).mean()+1e-12); return a*10**(db/20)/r
M=level(eq(S['piano'],60),-24)+pan(level(eq(S['guitar'],110),-27),-.45)+pan(level(eq(S['strum'],180,7000),-31),.5)+level(eq(S['bass'],38,2500),-25)+level(eq(S['pad'],120,5000),-31)+level(eq(S['strings'],160,6500),-30)+pan(level(eq(S['glock'],500),-33),.2)+pan(level(S['pizz'],-29),-.2)+level(eq(S['drums'],35,11000),-29)
t=np.arange(int(1.6*SR))/SR; ir=rng.normal(0,1,(len(t),2))*np.exp(-t/.42)[:,None]; ir=eq(ir,250,5200); ir[:int(.012*SR)]=0; ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([signal.fftconvolve(M[:,c],ir[:,c])[:N] for c in (0,1)],1); M=M+.20*eq(wet,220)
f=int(.9*SR); M[-f:]*=np.cos(np.linspace(0,np.pi/2,f))[:,None]**2; M[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR))[:,None]; sf.write(W+'/music.wav',M,SR,subtype='FLOAT'); print('music',round(len(M)/SR,2),'s peak',round(float(np.abs(M).max()),3))
# ---------- sound effects
X=np.zeros((N,2)); T=lambda d:np.arange(int(d*SR))/SR
def put(a,at,db,x=0):
    i=int(at*SR); a=a/np.abs(a).max()*10**(db/20); a=np.stack([a*np.cos((x+1)*np.pi/4),a*np.sin((x+1)*np.pi/4)],1)*1.2; k=min(len(a),N-i); X[i:i+k]+=a[:k]
def bp(a,lo,hi): return signal.sosfiltfilt(signal.butter(2,(lo,hi),'bp',fs=SR,output='sos'),a)
def thud(f0=70,d=.28): t=T(d); ph=2*np.pi*np.cumsum(f0*(1+.8*np.exp(-t/.018)))/SR; return np.sin(ph)*np.exp(-t/.06)+.45*np.sin(4*ph+.6)*np.exp(-t/.034)+.28*np.sin(7.1*ph)*np.exp(-t/.022)+.7*bp(rng.normal(0,1,len(t)),280,1500)*np.exp(-t/.014)
def moving(d,fc,width=.55,env=None):
    a=rng.normal(0,1,int(d*SR)); f,tt,Z=signal.stft(a,SR,nperseg=1024); c=np.interp(tt/d,np.linspace(0,1,len(fc)),fc); Z*=np.exp(-.5*((np.log2(np.maximum(f,20))[:,None]-np.log2(c)[None])/width)**2); _,y=signal.istft(Z,SR,nperseg=1024); y=y[:len(a)]; u=np.linspace(0,1,len(y)); return y*np.interp(u,np.linspace(0,1,len(env)),env)
whoosh=lambda d=.45:moving(d,(350,1100,500),.6,(0,.7,1,.4,.1,0))
# wheels crossing the floorboards, slowing down
def rolling(d):
    a=moving(d,(420,300,190),.7,(.2,1,.8,.4,.15,0)); u,g=.02,.045
    while u<d-.05: i=int(u*SR); q=bp(rng.normal(0,1,int(.02*SR)),300,1800)*np.exp(-T(.02)/.004); a[i:i+len(q)]+=q[:len(a)-i]*1.6*(1-u/d)*np.abs(a).max(); u+=g; g*=1.16
    return a
def motor(d): t=T(d); f=112+5*np.sin(2*np.pi*1.3*t); ph=2*np.pi*np.cumsum(f)/SR; a=sum(np.sin(k*ph+k)*.6**k for k in range(1,7))+.15*bp(rng.normal(0,1,len(t)),300,1500); return a*np.interp(t/d,(0,.12,.85,1),(0,1,1,0))
def box():                                                        # cardboard boxes set down, pitched so a phone speaker can play it
    t=T(.42); hit=lambda f,q,n:sum(np.sin(2*np.pi*f*r*t+i)*np.exp(-t/(q/(1+.5*i))) for i,r in enumerate((1,1.52,2.31,3.4)))*.5+n*bp(rng.normal(0,1,len(t)),320,1900)*np.exp(-t/.022)
    a=hit(178,.055,1.5); b=hit(236,.04,1.1); k=int(.125*SR); a[k:]+=.55*b[:-k]; return a
def tap(): t=T(.16); return sum(np.sin(2*np.pi*f*t)*np.exp(-t/q)*g for f,q,g in ((210,.03,1),(640,.016,.5),(1830,.03,.10),(2710,.035,.06)))+.3*bp(rng.normal(0,1,len(t)),300,2500)*np.exp(-t/.006)
def pat(f0): t=T(.18); return np.sin(2*np.pi*f0*t)*np.exp(-t/.03)+.8*bp(rng.normal(0,1,len(t)),250,1600)*np.exp(-t/.018)
def scribble(d=.30): a=bp(rng.normal(0,1,int(d*SR)),2200,6500); u=np.linspace(0,1,len(a)); return a*(np.exp(-((u-.18)/.10)**2)*.7+np.exp(-((u-.62)/.2)**2))*(1+.35*np.sin(u*90))
def bell(f,d,h=((1,1,1),(2.0,.35,.6),(3.01,.18,.35),(5.2,.06,.15))): t=T(d); return sum(np.sin(2*np.pi*f*r*t)*g*np.exp(-t/(d*.28*q)) for r,g,q in h)*np.minimum(1,t/.002)
def buzz(d=.17): t=T(d); return np.tanh(3*np.sin(2*np.pi*168*t))*np.interp(t/d,(0,.1,.9,1),(0,1,1,0))+.2*bp(rng.normal(0,1,len(t)),600,2500)
s=lambda k,f=0:(START[k]+f)/FPS
put(signal.sosfiltfilt(signal.butter(2,900,'lp',fs=SR,output='sos'),buzz()),.13,-27); put(signal.sosfiltfilt(signal.butter(2,900,'lp',fs=SR,output='sos'),buzz()),.36,-27); put(bell(1174.7,.5),.15,-26,.1); put(bell(1760,.7),.27,-25,.1)
put(moving(1.5,(300,900,2600),.7,(0,.15,.4,1,.0)),s('bed')-1.5,-33)
for k,x0 in (('bed',-.4),('chair',.4),('wchair',.4)): put(rolling(.55),s(k),-20,x0)
put(whoosh(.4),s('walker')-.03,-30,-.3)
put(thud(62),s('bed',14),-19); put(motor(.55),s('bed',14),-29); put(thud(66),s('chair',13),-20); put(motor(.52),s('chair',14),-28); put(tap(),s('walker',8),-20,-.2); put(tap(),s('walker',17),-18); put(thud(80),s('wchair',19),-21)
for i,(f0,x0) in enumerate(((150,-.3),(125,.3),(210,-.05),(240,.15))): put(pat(f0),s('supplies',i*4+7),-19,x0)
put(scribble(),12.26,-27,-.2); put(scribble(),14.02,-27,-.2)
put(box(),s('front')+.02,-19); put(bell(739.99,1.3),s('front')+.95,-27); put(bell(587.33,1.7),s('front')+1.25,-27)
put(whoosh(.5),s('end')-.12,-32)
X+=.12*np.stack([signal.fftconvolve(X[:,c],ir[:,c])[:N] for c in (0,1)],1); sf.write(W+'/effects.wav',X,SR,subtype='FLOAT'); print('effects peak',round(float(np.abs(X).max()),3))
