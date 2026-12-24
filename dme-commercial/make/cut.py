"""Put the film together.
  python cut.py <renders> <fonts> <graphics> <out folder> frames 10,40,...     save single pictures to check
  python cut.py <renders> <fonts> <graphics> <out folder> movie sound.wav film.mp4"""
import sys,os,json,subprocess,functools,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from plan import *
cv2.setNumThreads(1); R,FN,G,OUT=sys.argv[1:5]; W,H=1080,1920; WHERE=json.load(open(R+'/where.json'))
hexc=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)],np.float32)/255
NAVY,RED,INK,SOFT=hexc('#1b3f7a'),hexc('#c9252b'),hexc('#16233b'),hexc('#33415a'); BTN=hexc('#ae1b21')
lin=lambda c:np.power(np.clip(c,0,1),2.2); disp=lambda c:np.power(np.clip(c,0,1),1/2.2)
clamp=lambda x,a=0.,b=1.:max(a,min(b,x)); ease=lambda t:(lambda x:x*x*(3-2*x))(clamp(t)); eout=lambda t:1-(1-clamp(t))**3
def back(t,s=1.4): t=clamp(t)-1; return t*t*((s+1)*t+s)+1
@functools.lru_cache(None)
def font(name,size,wght=None):
    f=ImageFont.truetype(f'{FN}/{name}.ttf',size)
    if wght: f.set_variation_by_axes([wght])
    return f
def grade(a):
    l=(a@np.array([.2126,.7152,.0722],np.float32))[...,None]; a=l+(a-l)*1.10; return np.clip(a+.055*np.sin((np.clip(a,0,1)-.5)*2*np.pi)*.9,0,1).astype(np.float32)
@functools.lru_cache(24)
def pic(n,raw=False):
    a=cv2.imread(f'{R}/{n}.png',cv2.IMREAD_UNCHANGED); assert a is not None,n
    a=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2RGB).astype(np.float32)/(65535 if a.dtype==np.uint16 else 255)
    if a.shape[:2]!=(H,W): a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC); a=np.clip(a+.55*(a-cv2.GaussianBlur(a,(0,0),1.3)),0,1)
    return grade(a)
def push(a,s,cx=540,cy=1000,dx=0,dy=0):
    if abs(s-1)<1e-5 and not dx and not dy: return a
    return cv2.warpAffine(a,np.float32([[s,0,cx*(1-s)+dx],[0,s,cy*(1-s)+dy]]),(a.shape[1],a.shape[0]),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# ---- words painted on a wall: they take the light and shadow of the surface
def mask(draw,size=(W,H)): m=Image.new('L',size,0); draw(ImageDraw.Draw(m)); return np.asarray(m,np.float32)/255
def onwall(name,anchor):
    """turns flat page coordinates into picture coordinates on the wall of that shot"""
    q=np.float32(WHERE[name]); h=cv2.getPerspectiveTransform(np.float32([[-1,-2],[1,-2],[1,-1],[-1,-1]]),q); hi=np.linalg.inv(h); a=hi@np.array([*anchor,1.]); a=a[:2]/a[2]
    e=hi@np.array([anchor[0]+1,anchor[1],1.]); e=e[:2]/e[2]; k=np.hypot(*(e-a)); return h@np.array([[k,0,a[0]-anchor[0]*k],[0,k,a[1]-anchor[1]*k],[0,0,1.]])
def paint(a,m,ink,wall,strength=.96):
    ratio=lin(ink)/lin(wall); m=(m*strength)[...,None]; return a*(1-m)+disp(lin(a)*ratio)*m
@functools.lru_cache(16)
def wallmask(name,lines,size,x,y,lead,align='left',wght=600):
    out=[]; f=font('Outfit',size,wght)
    for i,t in enumerate(lines):
        def d(q,t=t,i=i): q.text((x,y+i*lead),t,font=f,fill=255,anchor='ls' if align=='left' else 'ms')
        out.append(cv2.warpPerspective(mask(d),onwall(name,(540,y+(len(lines)-1)*lead/2-size*.35)).astype(np.float32),(W,H),flags=cv2.INTER_LINEAR))
    return out
GX=np.arange(W,dtype=np.float32)[None]
def wipe(t,soft=260): return np.clip((t*(W+soft)-GX)/soft,0,1)
def wordson(a,name,lines,size,x,y,lead,times,f,wall='#d6d0c4',ink=NAVY,align='left',front=None):
    """front: where something stands in front of the wall, so the words stay behind it"""
    for m,t0 in zip(wallmask(name,lines,size,x,y,lead,align),times):
        t=(f-t0)/12
        if t>0:
            m=m*wipe(ease(t)) if t<1 else m
            a=paint(a,m if front is None else m*(1-front),ink,hexc(wall))
    return a
# ---- shot 1: the message
def rounded(sz,r,fill=255): m=Image.new('L',sz,0); ImageDraw.Draw(m).rounded_rectangle((0,0,sz[0]-1,sz[1]-1),r,fill=fill); return m
def heart(d,x,y,s,fill):
    t=np.linspace(0,2*np.pi,60); d.polygon([(x+s*16*np.sin(k)**3/17,y-s*(13*np.cos(k)-5*np.cos(2*k)-2*np.cos(3*k)-np.cos(4*k))/17) for k in t],fill=fill)
@functools.lru_cache(4)
def screen_back():
    w,h=1000,2222; y=np.linspace(0,1,h)[:,None,None]; stops=[(0,'#17345f'),(.42,'#4d6f9f'),(.72,'#e6a987'),(1,'#f4d3a8')]; c=np.stack([np.interp(y[...,0],[s for s,_ in stops],[hexc(v)[k] for _,v in stops]) for k in range(3)],-1); a=Image.fromarray((np.repeat(c,w,1)*255).astype('uint8')); d=ImageDraw.Draw(a)
    for base,amp,col,sd in ((1650,90,'#b07a72',1.),(1790,70,'#7d5f73',2.2),(1930,60,'#43466b',3.7)): d.polygon([(0,h)]+[(x,base+amp*np.sin(x/190+sd)+amp*.5*np.sin(x/83+2*sd)) for x in range(0,w+10,10)]+[(w,h)],fill=col)
    d.text((500,330),'10:12',font=font('Outfit',250,500),fill='white',anchor='mm'); d.text((500,500),'Tuesday',font=font('Outfit',66,500),fill='white',anchor='mm'); return a
@functools.lru_cache(4)
def note_card():
    w,h=920,392; c=Image.new('RGBA',(w,h)); c.putalpha(rounded((w,h),64)); f=Image.new('RGBA',(w,h),(250,251,253,246)); f.putalpha(Image.eval(rounded((w,h),64),lambda v:int(v*.965))); d=ImageDraw.Draw(f)
    d.ellipse((38,40,158,160),fill='#c9252b'); d.text((98,101),'M',font=font('Outfit',74,600),fill='white',anchor='mm'); d.text((188,78),'Mom',font=font('Outfit',64,600),fill='#16233b',anchor='lm'); d.text((w-48,76),'now',font=font('Outfit',44,500),fill='#5b6679',anchor='rm')
    d.text((188,176),'Doctor says I can',font=font('Outfit',77,500),fill='#16233b',anchor='lm'); d.text((188,276),'come home!',font=font('Outfit',77,500),fill='#16233b',anchor='lm'); x=188+d.textlength('come home!',font=font('Outfit',77,500))+62; heart(d,x,274,36,'#c9252b'); return f
def shot_phone(f,n):
    a=pic('phone'); t=back((f-3)/11); s=screen_back().copy(); q=note_card()
    if f>=3: k=int(round(790+(1-t)*300)); m=q.getchannel('A').point(lambda v:int(v*clamp((f-3)/5))); s.paste(q.convert('RGB'),(40,k),m)
    s=np.asarray(s,np.float32)/255; mk=np.asarray(rounded((1000,2222),112),np.float32)/255; h=cv2.getPerspectiveTransform(np.float32([[0,0],[1000,0],[1000,2222],[0,2222]]),np.float32(WHERE['phone.screen'])); ss=cv2.GaussianBlur(s,(0,0),.8)
    u=cv2.warpPerspective(ss,h,(W,H),flags=cv2.INTER_LINEAR); m=cv2.warpPerspective(mk,h,(W,H))[...,None]
    base=np.median(a[900:1100,450:650].reshape(-1,3),0); glare=np.clip(a-base,-.10,1); u=np.clip(u*.97+glare*.55,0,1); a=a*(1-m)+u*m
    j=2.2*np.sin(f*2.4)*(1 if 3<=f<9 or 11<=f<16 else 0); return push(a,1+.06*ease(f/n),520,960,j)
# ---- shot 2 and the finished room
def shot_empty(f,n):
    t=ease((f-2)/34); a,b=pic('dim'),pic('empty'); m=np.clip((t*(W+900)-GX)/900,0,1)[...,None]; m=m*m*(3-2*m); a=a*(1-m)+b*m
    a=wordson(a,'empty.wall',("Let’s get","the house","ready."),176,96,520,178,(4,15,25),f); return push(a,1+.035*f/n,540,900)
def shot_steps(f,n): k=min(4,1+int(f/4.5)); return pic(f'step{k}')
def shot_ready(f,n):
    a=pic('ready')
    if f<4: a=pic('step4')*(1-f/4)+a*(f/4) if f else pic('step4')*.4+a*.6
    a=wordson(a,'ready.wall',('So home','is ready'),176,96,560,178,(3,11),f); return push(a,1+.05*ease(f/n),540,1000)
# ---- shot 3: the pieces arrive
LAST={'bed':27,'chair':28,'walker':18,'wchair':20,'supplies':24}; BAND={'bed':(.30,.86),'chair':(.24,.93),'walker':(.30,.93),'wchair':(.32,.90),'supplies':(.10,.80)}
WORDS={'bed':(('A hospital','bed'),156,(4,12)),'chair':(('A lift chair',),156,(5,)),'walker':(('A walker',),172,(5,)),'wchair':(('A wheelchair',),150,(5,)),'supplies':(('Everyday','supplies'),160,(4,11))}
def shot_piece(k,f,n):
    a=pic(k); L=LAST[k]; front=None
    if f<=L+4:
        g=pic(f'{k}_{min(f,L):02d}'); t,bt=BAND[k]; y=np.arange(H,dtype=np.float32)/H; m=(np.clip((y-t)/.02,0,1)*np.clip((bt-y)/.02,0,1))[:,None,None]
        if f>L: m=m*(1-(f-L)/5)
        w=ease((f-L*.35)/(L*.6)); a=a if w>=1 else pic(k+'_plate')*(1-w)+a*w      # floor and wall beyond that part: from the empty set to the finished one
        if k=='supplies' and f<=20: front=cv2.GaussianBlur(np.clip((np.abs(g-pic(k+'_plate')).max(2)-.035)/.05,0,1),(0,0),1.2)      # items falling past the words
        a=a*(1-m)+g*m
    ls,size,times=WORDS[k]; y0={'bed':430,'chair':402,'walker':470,'wchair':470,'supplies':430}[k]
    a=wordson(a,k+'.wall',ls,size,84,y0,int(size*1.0),times,f,front=front); land={'bed':14,'chair':13,'walker':17,'wchair':19,'supplies':11}[k]; q=f-land; bump=3.0*np.exp(-q/3)*np.cos(q*1.5) if q>=0 else 0
    return push(a,1+.045*f/n,40 if k=='bed' else 540,1100,0,bump)
# ---- shot 4: the checklist and the door
def hand(d,x,y,t,size,fill=255,name='Kalam-Bold'): d.text((x,y),t,font=font(name,size),fill=fill,anchor='ls')
PW,PH=1456,2096
@functools.lru_cache(4)
def list_mask():
    def d(q):
        hand(q,150,440,"Before Mom’s home",134)
        for k in range(3): q.line([(152+i*24,492+7*np.sin(i*.55+k)+k*1.2) for i in range(48)],fill=255,width=6)
        for i,t in enumerate(("Check her coverage","Doctor’s paperwork","Delivery")):
            y=775+i*285; q.line([(158,y-96),(266,y-101),(270,y+6),(154,y+10),(158,y-98)],fill=255,width=11,joint='curve'); hand(q,330,y,t,118)
    return mask(d,(PW,PH))
def tick(i,t):
    y=775+i*285; P=np.array([(168,y-58),(212,y-6),(330,y-168)],float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,clamp(t),40)*L[-1]; X=np.interp(u,L,P[:,0]); Y=np.interp(u,L,P[:,1])+5*np.sin(u/22); return mask(lambda q:[q.ellipse((x-13,yy-13,x+13,yy+13),fill=255) for x,yy in zip(X,Y)]+[q.line(list(zip(X,Y)),fill=255,width=26,joint='curve')],(PW,PH))
def shot_checklist(f,n):
    a=pic('checklist'); h=cv2.getPerspectiveTransform(np.float32([[0,0],[PW,0],[PW,PH],[0,PH]]),np.float32(WHERE['checklist.paper'])).astype(np.float32); w=lambda m:cv2.warpPerspective(cv2.GaussianBlur(m,(0,0),.7),h,(W,H),flags=cv2.INTER_LINEAR); paper=hexc('#f7f3e8')
    a=paint(a,w(list_mask()),NAVY,paper,.93); s=START['checklist']/FPS
    for i,at in enumerate((12.26,14.02)):
        t=(f/FPS-(at-s))/.24
        if t>0: a=paint(a,w(tick(i,ease(t) if t<1 else 1)),RED,paper,.95)
    return push(a,1+.05*f/n,540,900)
def shot_front(f,n):
    a=pic('front'); q=np.float32(WHERE['front.door']); dw,dh=980,2170; h=cv2.getPerspectiveTransform(np.float32([[0,0],[dw,0],[dw,dh],[0,dh]]),q).astype(np.float32)
    rows=[('We deliver to',74,250,500)]+[(t,112,392+i*138,600) for i,t in enumerate(('Las Vegas','North Las Vegas','Henderson','Summerlin'))]
    for i,(t,sz,y,wg) in enumerate(rows):
        k=(f-3-i*4)/10
        if k>0: m=cv2.warpPerspective(mask(lambda d:d.text((78,y),t,font=font('Outfit',sz,wg),fill=255,anchor='ls'),(dw,dh)),h,(W,H)); m=(m*(wipe(ease(k)) if k<1 else 1)*.97)[...,None]; shade=np.clip(cv2.GaussianBlur(a,(0,0),3).mean(2,keepdims=True)/.42,.55,1.15); a=a*(1-m)+np.clip(np.array([.975,.965,.94],np.float32)*shade,0,1)*m
    q=f-1; return push(a,1+.05*f/n,540,1100,0,3*np.exp(-q/3)*np.cos(q*1.5) if q>=0 else 0)
def shot_bedside(f,n): return push(pic('bedside'),1.0+.07*ease(f/n),660,1080)
# ---- end card
@functools.lru_cache(8)
def logo(k): return cv2.cvtColor(cv2.imread(f'{G}/logo_{k}.png',cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA).astype(np.float32)/255
def over(a,rgba,op=1.):
    m=rgba[...,3:]*op; a[:]=a*(1-m)+rgba[...,:3]*m
def place(img,s,rot,cx,cy,X,Y): m=cv2.getRotationMatrix2D((cx,cy),rot,s); m[0,2]+=X-cx; m[1,2]+=Y-cy; p=img.copy(); p[...,:3]*=p[...,3:]; o=cv2.warpAffine(p,m,(W,H),flags=cv2.INTER_AREA); o[...,:3]=np.where(o[...,3:]>1e-3,o[...,:3]/np.maximum(o[...,3:],1e-3),0); return o
@functools.lru_cache(8)
def small_logo(k): i=logo(k); p=i.copy(); p[...,:3]*=p[...,3:]; o=cv2.resize(p,(1425,473),interpolation=cv2.INTER_AREA); o[...,:3]=np.where(o[...,3:]>1e-3,o[...,:3]/np.maximum(o[...,3:],1e-3),0); return o
def label(a,t,x,y,size,col,wght=600,name='Outfit',op=1.,s=1.):
    if op<=0: return
    m=mask(lambda d:d.text((x,y),t,font=font(name,size,wght),fill=255,anchor='mm'))
    if abs(s-1)>1e-3: m=cv2.warpAffine(m,np.float32([[s,0,x*(1-s)],[0,s,y*(1-s)]]),(W,H),flags=cv2.INTER_CUBIC)
    m=np.clip(m*op,0,1)[...,None]; a[:]=a*(1-m)+col*m
PHONE_S=(21.72,((.30,1.05,'702'),(1.25,2.22,'733'),(2.34,3.15,'3030')))
def shot_end(f,n):
    s0=START['end']/FPS; now=s0+f/FPS; e=ease((now-22.6)/2.6); room=pic('ready')*(1-e)+pic('evening')*e if e>0 else pic('ready'); room=push(room,1.0+.05*f/n,540,1180)
    a=np.ones((H,W,3),np.float32); a[1280:]=room[862:862+640]; a[1272:1280]=RED
    # four figures turn into place, then the name
    c=(240.75,236.25); X,Y,k=266,404,.58
    for i,p in enumerate(('red','navy')):
        t=eout((f-3-3*i)/16); over(a,place(small_logo(p),k*(.72+.28*back((f-3-3*i)/16)),(1-t)*(110 if i==0 else -110),*c,X,Y),clamp((f-3-3*i)/6))
    t=(f-14)/12
    if t>0: q=place(small_logo('word'),k,0,*c,X,Y); q[...,3]*=np.clip((ease(t)*(W+200-380)+380-GX)/200,0,1); over(a,q)
    y0=lambda d,k=10:(1-eout((f-d)/k))*26
    label(a,'Home medical equipment in Las Vegas',540,628+y0(22),50,SOFT,500,op=clamp((f-22)/8))
    t=back((f-30)/12)
    if f>=30:
        w,h=int(930*(.9+.1*t)),int(176*(.9+.1*t)); m=np.zeros((H,W),np.float32); r=np.asarray(rounded((w*2,h*2),h).resize((w,h),Image.LANCZOS),np.float32)/255; x1,y1=540-w//2,786-h//2; m[y1:y1+h,x1:x1+w]=r; m=(m*clamp((f-30)/5))[...,None]; a=a*(1-m)+BTN*m
        fo=font('Outfit',114,600); parts=('(702) ','733','-','3030'); ws=[fo.getlength(p) for p in parts]; x=540-sum(ws)/2
        for p,wd in zip(parts,ws):
            z=1.
            for t0,t1,g in PHONE_S[1]:
                if g in p: u=(now-PHONE_S[0]-t0)/(t1-t0); z=1+.055*np.sin(np.pi*clamp(u))**.8 if 0<u<1 else 1.
            label(a,p.strip() if p!='(702) ' else '(702)',x+(wd if p!='(702) ' else fo.getlength('(702)'))/2,786,114,np.ones(3,np.float32),600,op=clamp((f-32)/6),s=z); x+=wd
    label(a,'Monday to Friday, 9 am to 5 pm',540,934+y0(38),46,SOFT,500,op=clamp((f-38)/8))
    label(a,'We accept Medicare, Medicaid and private pay',540,1022+y0(44),43,INK,600,op=clamp((f-44)/8))
    g=(now-VO[-1][1])/.35; label(a,'Se habla español',540,1104,56,NAVY,600,op=clamp((f-50)/8),s=1+.10*np.sin(np.pi*clamp(g/3)) if g>0 else 1)
    for i,t in enumerate(('Coverage depends on your plan, your medical need','and your doctor’s order.')): label(a,t,540,1184+i*42,33,hexc('#46536b'),500,'AtkinsonHyperlegibleNext',op=clamp((f-56)/8))
    return a
SHOT={'phone':shot_phone,'empty':shot_empty,'checklist':shot_checklist,'front':shot_front,'steps':shot_steps,'ready':shot_ready,'bedside':shot_bedside,'end':shot_end,**{k:functools.partial(shot_piece,k) for k in LAST}}
NOISE=[cv2.GaussianBlur(np.random.default_rng(i).normal(0,1,(H,W)).astype(np.float32),(0,0),.7)[...,None]*1.9 for i in range(6)]
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); VIG=(1-.13*np.clip(((XX/W-.5)**2*1.1+(YY/H-.5)**2*1.5)*2,0,1)**1.3)[...,None]
def frame(i):
    k=[c for c in CUTS if c[1]<=i][-1]; j=CUTS.index(k); n=CUTS[j+1][1]-k[1]; a=SHOT[k[0]](i-k[1],n)
    if k[0]=='end':
        t=eout((i-k[1])/9)
        if t<1: b=SHOT['bedside'](35,36)*VIG; y=int(H*(1-t)); a=np.vstack([b[:y],a[:H-y]]) if y else a
    else: a=a*VIG+NOISE[i%6]*(2.0/255)*(1.1-.5*a.mean(2,keepdims=True))
    return (np.clip(a,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    if sys.argv[5]=='frames':
        for i in sys.argv[6].split(','): Image.fromarray(frame(int(i))).save(f'{OUT}/f{int(i):04d}.png')
    else:
        from multiprocessing import Pool
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',sys.argv[6],'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf','17','-profile:v','high','-level','4.1','-maxrate','16M','-bufsize','24M','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-t',str(SECS),sys.argv[7]],stdin=subprocess.PIPE)
        with Pool(4) as p:
            for k,a in enumerate(p.imap(frame,range(TOTAL),chunksize=6)): ff.stdin.write(a.tobytes())
        ff.stdin.close(); print('film',ff.wait(),TOTAL,'pictures')
