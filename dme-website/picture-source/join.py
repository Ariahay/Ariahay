"""Joins the 24 views of a product into one picture for the turning view:  python join.py out ../img [names]"""
import sys,os
import numpy as np
from PIL import Image,ImageFilter
src,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True); S=560; soft=lambda m,r:np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)),np.float32)[...,None]/255
get=lambda f:np.asarray(Image.open(f'{src}/{f}-photo.png').convert('RGB').resize((S,S),Image.LANCZOS),np.float32)
for n in sys.argv[3:] or ('wheelchair','power','scooter'):
    room=get(f'{n}_room'); sheet=Image.new('RGB',(6*S,4*S)); rows=np.arange(S)[:,None]
    for i in range(24):
        a=get(f'{n}_{i:02d}')
        # shiny wheels reflect in the floor below them and would flash while it turns, so the floor may not get brighter than the empty room
        dark=(a.mean(2)<75)&(rows>.3*S); low=np.where(dark.any(0),S-1-dark[::-1].argmax(0),int(.6*S)); low=np.array([low[max(0,x-6):x+7].max() for x in range(S)])
        f=soft(rows>low+3,2); up=np.maximum(a-room,0); a=a*(1-f)+(np.minimum(a,room)+8*np.tanh(up/8))*f
        # where only grain is different, use the empty room, so the background stays perfectly still
        d=Image.fromarray(np.abs(a-room).max(2).clip(0,255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3)); m=((np.asarray(d,np.float32)-4)/6).clip(0,1)[...,None]
        im=Image.fromarray((room*(1-m)+a*m).round().astype('uint8')); sheet.paste(im,(i%6*S,i//6*S))
        if i==0: im.save(f'{out}/turn-{n}.webp',quality=88,method=6)
    sheet.save(f'{out}/spin-{n}.webp',quality=84,method=6); print(n,os.path.getsize(f'{out}/spin-{n}.webp')//1024,'KB, still',os.path.getsize(f'{out}/turn-{n}.webp')//1024,'KB')
