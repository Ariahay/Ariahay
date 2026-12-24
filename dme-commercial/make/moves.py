"""How each piece arrives. pose(key, f) puts the scene at picture f (30 a second); LAST is the picture where it stops moving."""
from shots import *; import sets
LAST={'bed':27,'chair':28,'walker':18,'wchair':20,'supplies':24}
BAND={'bed':(.30,.86),'chair':(.24,.93),'walker':(.30,.93),'wchair':(.32,.90),'supplies':(.10,.80)}       # part of the picture that changes, from the top
out=lambda t:1-(1-max(0,min(1,t)))**3
io=lambda t:(lambda x:x*x*(3-2*x))(max(0,min(1,t)))
class Act:
    def __init__(s,key,scale,spp):
        s.key=key; s.root,s.co,s.wy=prodshot(key,scale,spp); s.home=s.root.location.copy(); s.yaw=PROD[key][1]; getattr(s,'prep_'+key,lambda:None)()
    def prep_chair(s): s.body=next(o for o in s.root.children if o.type=='EMPTY')
    def prep_wchair(s):
        s.wheels=[]
        for side in (-1,1):
            c=V((side*(.225+.055),.17,.3)); e=bpy.data.objects.new('wheel',None); bpy.context.scene.collection.objects.link(e); e.parent=s.root; e.location=c
            for o in list(s.root.children):
                if o.type!='MESH': continue
                p=o.location-c
                if abs(p.x)<.062 and math.hypot(p.y,p.z)<.29: m=o.location.copy(); o.parent=e; o.location=m-c
            s.wheels.append(e)
    def prep_supplies(s):
        s.items=[]; kids=[o for o in s.root.children]
        for inside,x,y,yaw0 in ((lambda p:p.y>0 and p.x<-.02,-.17,.1,0),(lambda p:p.y>0 and p.x>=-.02,.15,.12,0),(lambda p:p.y<=0 and p.x<.03,-.03,-.1,0),(lambda p:p.y<=0 and p.x>=.03,.09,-.12,0)):
            e=bpy.data.objects.new('it',None); bpy.context.scene.collection.objects.link(e); e.parent=s.root
            for o in kids:
                if o.parent==s.root and inside(o.location): o.parent=e
            s.items.append(e)
        for o in kids:
            if o.parent==s.root: o.parent=s.items[0]
    def key_(s,o,f): o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    def at(s,f):
        """position at time f (may be a fraction)"""
        k=s.key; R=Matrix.Rotation(rad(s.yaw),3,'Z')
        if k=='bed': s.root.location=s.home+R@V((0,-2.3*(1-out(f/15)),0))
        if k=='chair': s.root.location=s.home+V((1.35*(1-out(f/14)),0,0)); s.body.rotation_euler=(.27*io((f-12)/15),0,0)
        if k=='walker':
            d=V((-.86,-.24,0)); t=max(0,min(1,f/17)); h=t*2; i=min(1,int(h)); u=h-i; go=(i+io(u))/2; lift=math.sin(math.pi*u) if t<1 else 0
            s.root.location=s.home+d*(1-go)+V((0,0,.055*lift*(1 if i==0 else .7))); s.root.rotation_euler=(rad(7*lift*(1 if i==0 else .7)),0,rad(s.yaw+10*(1-go)))
        if k=='wchair':
            e=out(f/19); s.root.location=s.home+V((1.38*(1-e),.10*(1-e)**2,0)); s.root.rotation_euler=(0,0,rad(s.yaw-46*(1-e)**.8 if e<1 else s.yaw)); roll=1.38*(1-e)/.3
            for w in s.wheels: w.rotation_euler=(-roll,0,0)
        if k=='supplies':
            for i,e in enumerate(s.items):
                t=(f-i*4)/7; 
                if t<0: z=.34; 
                elif t<1: z=.34*(1-t*t)
                else: b=(t-1)*7/5; z=.022*4*b*(1-b) if b<1 else 0
                e.location=(0,0,z)
        return [s.root]+([s.body] if k=='chair' else [])+(s.wheels if k=='wchair' else [])+(s.items if k=='supplies' else [])
    def pose(s,f):
        sc=bpy.context.scene; r=sc.render; r.use_motion_blur=True; r.motion_blur_shutter=.45
        for o in bpy.data.objects:
            if o.animation_data: o.animation_data_clear()
        for g in (f-1,f,f+1):
            for o in s.at(max(0,g) if g<0 else g): s.key_(o,g+10)
        for o in bpy.data.objects:
            if o.animation_data and o.animation_data.action:
                try: cs=o.animation_data.action.fcurves
                except AttributeError: cs=[c for l in o.animation_data.action.layers for st in l.strips for cb in st.channelbags for c in cb.fcurves]
                for c in cs:
                    for q in c.keyframe_points: q.interpolation='LINEAR'
        if s.key=='bed': s.raise_bed(.05+.57*io((f-11)/16))
        if s.key=='supplies':
            for i,e in enumerate(s.items):
                hid=f<i*4
                for o in e.children: o.hide_render=hid
        sc.frame_set(f+10)
    def raise_bed(s,a):
        if getattr(s,'a',None)==a: return
        s.a=a
        for o in list(s.root.children): bpy.data.objects.remove(o)
        lib.ROOT=s.root; sets.bed_at(a)
def band(key,on=True,pad=0):
    r=bpy.context.scene.render; r.use_border=on; r.use_crop_to_border=False
    if on: t,b=BAND[key]; r.border_min_x=0; r.border_max_x=1; r.border_min_y=1-b; r.border_max_y=1-t
