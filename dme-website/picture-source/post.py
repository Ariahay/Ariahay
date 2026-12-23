import os,sys; from PIL import Image; import numpy as np
R='out/'; O='../img/'
names='wheelchair transport power scooter walker rollator cane bed airmattress showerchair tubbench commode raisedseat briefs underpads skincare liftchair patientlift nebulizer cushions trapeze baby armsling'.split()
def fade(im,pad=.09):
    a=np.asarray(im.convert('RGBA')).astype(float); h,w=a.shape[:2]
    y,x=np.mgrid[0:h,0:w]; d=np.minimum(np.minimum(x/w,1-x/w),np.minimum(y/h,1-y/h)); f=np.clip(d/pad,0,1); f=f*f*(3-2*f)
    al=a[...,3]; solid=np.clip((al/255-.86)/.1,0,1); a[...,3]=al*(solid+(1-solid)*f*.8); return Image.fromarray(a.astype('uint8'))
for n in names:
    f=R+f'final/{n}.png'; f=f if os.path.exists(f) else R+f'test/{n}.png'
    im=fade(Image.open(f)); im.save(O+n+'.webp',quality=84,method=4)
for n,q in (('room',84),('door',82)):
    f=R+f'final/{n}.png'; f=f if os.path.exists(f) else R+f'test/{n}.png'; Image.open(f).convert('RGB').save(O+n+'.webp',quality=q,method=4)
for n in ('wheelchair','power','scooter'):
    fs=[R+f'spin/{n}_{i:02d}.png' for i in range(24)]
    if not all(map(os.path.exists,fs)): print('spin pending',n); continue
    s=460; W=Image.new('RGBA',(s*6,s*4))
    for i,f in enumerate(fs): W.paste(fade(Image.open(f),.14),((i%6)*s,(i//6)*s))
    W.save(O+f'spin-{n}.webp',quality=78,method=4)
print(sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'KB')
