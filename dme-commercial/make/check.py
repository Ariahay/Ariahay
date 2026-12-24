"""Check the finished film:  python check.py <film.mp4> <out folder>     (also saves sheet_1.png, sheet_2.png ... with small pictures of the whole film)"""
import sys,subprocess,json,re,os,numpy as np,cv2
from plan import *
F,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True)
p=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',F],capture_output=True,text=True).stdout)
for s in p['streams']: print({k:s.get(k) for k in ('codec_name','profile','width','height','pix_fmt','r_frame_rate','color_space','color_range','sample_rate','channels','duration') if s.get(k)})
print('size',round(int(p['format']['size'])/2**20,1),'MB, length',p['format']['duration'],'s')
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',F,'-af','ebur128=peak=true','-vf','scale=540:-2,blackdetect=d=0.05:pix_th=0.05,freezedetect=n=-70dB:d=0.5','-f','null','-'],capture_output=True,text=True).stderr
print('loudness',re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1],'LUFS, peak',re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1],'dB; black moments',len(re.findall('black_start',r)),'; frozen moments',re.findall(r'freeze_start: ([\d.]+)',r))
c=cv2.VideoCapture(F); prev=None; d=[]; n=0; small=[]
while True:
    ok,a=c.read()
    if not ok: break
    q=cv2.resize(a,(270,480),interpolation=cv2.INTER_AREA); g=cv2.cvtColor(q,cv2.COLOR_BGR2GRAY).astype(np.float32); d.append(0 if prev is None else float(np.abs(g-prev).mean())); prev=g
    if n%9==0: small.append((n,cv2.resize(q,(180,320),interpolation=cv2.INTER_AREA)))
    n+=1
d=np.array(d); planned=[x for _,x in CUTS[1:-1]]; jumps=[i for i in range(1,n) if d[i]>6]
print('pictures',n,'expected',TOTAL); print('sudden changes at',jumps); print('planned cuts     ',planned); print('changes that are not planned cuts:',[(i,round(d[i],1)) for i in jumps if min(abs(i-x) for x in planned)>1])
print('steadiness between cuts (average change per picture, out of 255):',{k:round(float(np.mean([d[i] for i in range(a+2,b)])),2) for (k,a),(_,b) in zip(CUTS,CUTS[1:])})
for i in range(0,len(small),32):
    t=[]
    for k,q in small[i:i+32]: q=q.copy(); cv2.putText(q,f'{k/FPS:.1f}s',(6,312),cv2.FONT_HERSHEY_SIMPLEX,.5,(0,0,0),3); cv2.putText(q,f'{k/FPS:.1f}s',(6,312),cv2.FONT_HERSHEY_SIMPLEX,.5,(255,255,255),1); t.append(cv2.copyMakeBorder(q,2,2,2,2,cv2.BORDER_CONSTANT,value=(255,255,255)))
    t+=[np.full_like(t[0],255)]*(-len(t)%16); cv2.imwrite(f'{O}/sheet_{i//32+1}.png',np.vstack([np.hstack(t[j:j+16]) for j in range(0,len(t),16)]))
