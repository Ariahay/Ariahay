"""Every shot: what stands where, the light and the camera."""
from sets import *; import sets
# name: product, turn, picture width in meters, height of its middle, camera tilt, where its middle sits in the picture (0 top, 1 bottom)
PROD={'bed':('bed',-40,2.35,.55,13,.60),'chair':('liftchair',-34,1.45,.58,11,.60),'walker':('walker',-32,1.12,.44,11,.60),'wchair':('wheelchair',-38,1.38,.47,12,.60),'supplies':('skincare',-6,.62,.08,15,.61)}
def look_at(co,span,tz,tilt,low,far=2.5):
    """Aim level-ish at the product, then slide the picture up so the wall above it is free for words."""
    D=span*far; e=rad(tilt); co.location=(.04*span,-D*math.cos(e),tz+D*math.sin(e)); co.rotation_euler=(V((0,0,tz))-co.location).to_track_quat('-Z','Y').to_euler()
    co.data.angle=2*math.atan(span/2/D); co.data.shift_y=(low-.5)*16/9; return D
def tidy_supplies():
    """Lay the lettering on the curve of the cream tube, and move the jar forward so it does not hide the word on the wipes."""
    kids=list(lib.ROOT.children)
    for o in kids:
        if o.type=='FONT' and o.data.body in ('Barrier','cream'):
            zc={'Barrier':.127,'cream':.109}[o.data.body]; o.data.extrude=0; o.data.offset=.00022; bpy.context.view_layer.update(); m=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
            for v in m.vertices:
                x,z=v.co.x,zc+v.co.y; t=(z-.035)/.15; w=.027+.009*t; d=.027*(1-t)+.002; v.co=(x,-d*math.sqrt(max(0,1-(x/w)**2))-.0003,z)
            q=bpy.data.objects.new('tube label',m); bpy.context.scene.collection.objects.link(q); q.parent=lib.ROOT; q.location=(-.03,-.1,0); bpy.data.objects.remove(o)
        elif o.location.y<=0 and o.location.x>=.03: o.location+=V((.012,-.032,0))
def prodshot(key,scale=1,spp=16):
    n,yaw,span,tz,tilt,low=PROD[key]; kind=real.SET[n][0]; lib.reset(); real.looks(n); prod.P[n][0](); real.after(n); lib.ROOT.rotation_euler=(0,0,rad(yaw)); root=lib.ROOT
    co=camera((0,-5,1),(0,0,.5),30,spp=spp,scale=scale); D=look_at(co,span,tz,tilt,low); wy=daylight_room(kind,span)
    if key=='supplies': real.soften(); tidy_supplies()
    q=co.data.dof; q.use_dof=True; q.focus_distance=D-.1*span; q.aperture_fstop=4 if kind!='table' else 11
    return root,co,wy
def _p(key): return lambda scale=1,spp=16: prodshot(key,scale,spp)
for _k in PROD: globals()['p_'+_k]=_p(_k)
STEPS=('bed','chair','wchair','walker','extras')
def wide(scale=1,spp=16,full=True,evening=False,upto=5,sunny=True):
    """The whole room, first empty, then ready. upto: how many pieces have arrived."""
    lib.reset(); real.looks('bed'); G={}; have=STEPS[:upto] if full else ()
    if 'bed' in have: G['bed']=group((-.10,.52,0),-58); bed_at(.62)
    if 'chair' in have: G['chair']=product('liftchair',(-1.02,-.66,0),32)
    if 'wchair' in have: G['wchair']=product('wheelchair',(1.00,-1.00,0),-36)
    if 'walker' in have: G['walker']=product('walker',(-.05,-1.55,0),-14)
    if 'extras' in have: real.looks('bed'); G['lamp']=nightstand(1.36,1.0,.46,.4,.62,on=6 if evening else 0); flowers(1.23,.92,.62,.8)
    co=camera((0,-6,2),(0,0,.5),30,spp=spp,scale=scale); look_at(co,3.55,.42,19,.60,2.3); daylight_room('room',2.75,1.42,1.75,1.7,plant_='extras' in have)
    if not sunny:
        for o in bpy.data.objects:
            if o.type=='LIGHT' and o.data.type=='SUN': o.hide_render=True
    return G
def table_base(scale,spp,span=.42,tilt=62,low=.5,wide_=1):
    co=camera((0,-1,1),(0,0,0),30,spp=spp,scale=scale); D=span*2.6; e=rad(tilt); co.location=(0,-D*math.cos(e),D*math.sin(e)); co.rotation_euler=(-co.location).to_track_quat('-Z','Y').to_euler(); co.data.angle=2*math.atan(span/2/D); co.data.shift_y=(low-.5)*16/9
    daylight_room('table',.62,None,1.6,1.7,plant_=False); q=co.data.dof; q.use_dof=True; q.focus_distance=D; q.aperture_fstop=9; return co
def mug(x,y,s=1.0,m='mug_',col='#2f4d74'):
    group((x,y,0)); mat(m,col,.3,coat=.5); mat('mugin','#efe9df',.35,coat=.4); mat('coffee','#3a2114',.12,coat=.3)
    cyl((0,0,0),(0,0,.092*s),.040*s,m,.041*s,b=.004); cyl((0,0,.0915*s),(0,0,.0935*s),.0385*s,'mugin',b=.0005); cyl((0,0,.0925*s),(0,0,.0942*s),.0362*s,'coffee',b=.0003); ring((0,0,.0935*s),(0,0,1),.0392*s,.0024*s,m,1)
    tube([(.038*s,0,.075*s),(.068*s,0,.078*s),(.072*s,0,.03*s),(.038*s,0,.02*s)],.0058*s,m,.02)
def glasses(x,y,yaw):
    group((x,y,.002),yaw); mat('rim','#5a3626',.3,coat=.4); mat('lens','#f4f8fa',.03,trans=1)
    for s in (-1,1):
        pts=[(s*.034+.0265*math.cos(t),.0,.022+.0195*math.sin(t)) for t in [2*math.pi*i/28 for i in range(28)]]; tube(pts,.0019,'rim',0,closed=True); tube([(s*.060,0,.027),(s*.066,.006,.028),(s*.067,.085,.02),(s*.064,.12,.004)],.0017,'rim',.02)
    tube([(-.0085,0,.026),(0,-.001,.0295),(.0085,0,.026)],.0016,'rim',.01)
PHONE=(.0745,.158)
def checklist(scale=1,spp=16):
    lib.reset(); real.looks('nebulizer'); table_base(scale,spp,.27,64,.5); g=group((0,0,0),4); mat('paper','#f7f3e8',.85); mat('pad','#b9b3a6',.8); mat('wire','#c9ccd0',.25,1); w,h=.182,.262
    for i in range(6): box((0,0,.0012+.0021*i),(w,h,.0019),'paper' if i%2 else 'pad',.0004)
    box((0,0,.0146),(w,h,.0008),'paper',.0002)
    for i in range(15): ring((-w/2+.0125+i*(w-.025)/14,h/2-.004,.0105),(1,0,0),.0095,.0009,'wire',1,36)
    mat('penb','#b2262b',.3,coat=.5); mat('pent','#22242a',.35); p=group((.118,-.075,.0062),14); cyl((0,-.06,0),(0,.05,0),.0052,'penb'); cyl((0,.05,0),(0,.066,0),.0052,'pent',.0045); cyl((0,-.06,0),(0,-.074,0),.0050,'pent',.0012); box((0,.034,.0062),(.0024,.036,.0012),'wire',.0005)
    mug(-.125,.150); return g
def phone(scale=1,spp=16):
    lib.reset(); real.looks('nebulizer'); co=table_base(scale,spp,.122,80,.5); g=group((0,-.012,0),-4); w,h=PHONE; mat('case_','#1b1d22',.35,.3,coat=.3); glow('screen_','#0b1626',.9); mat('bez','#050506',.12,coat=.6)
    slabs=[]
    def rr(w,h,r,n=10): return [(sx*(w/2-r)+r*math.cos(a0+i*math.pi/2/n),sy*(h/2-r)+r*math.sin(a0+i*math.pi/2/n)) for sx,sy,a0 in ((1,1,0),(-1,1,math.pi/2),(-1,-1,math.pi),(1,-1,1.5*math.pi)) for i in range(n+1)]
    real.slab(rr(w,h,.011),.0082,'case_',.0014,0,True); real.slab(rr(w-.0024,h-.0024,.0098),.0006,'bez',.0002,.0080); real.slab(rr(w-.0062,h-.0062,.008),.0003,'screen_',.00005,.0085)
    mug(.079,.083,.95); glasses(-.072,-.075,62); return g
def front(scale=1,spp=16):
    lib.reset(); real.looks('bed'); group(); mat('stucco','#dccab4',.95); real.vary('stucco','#d6c3ac','#e2d2bd',3,bump=.55,dist=.006,bs=70); mat('conc','#bdb3a6',.85); real.vary('conc','#b1a799','#c8bfb2',5,bump=.35,dist=.002,bs=120); mat('door_','#1f3a66',.42,coat=.15); real.vary('door_','#1c355e','#23406f',2.5,(14,14,.8),bump=.08); mat('trim','#f3efe6',.5)
    box((0,0,-.05),(9,9,.1),'conc',.001); box((0,.55,.06),(3.6,1.7,.12),'conc',.015); w=box((0,1.45,2.4),(9,.3,5),'stucco',.001); w.modifiers.clear(); c=box((0,1.45,1.1),(1.13,.6,2.52),'stucco',.001); c.modifiers.clear(); c.hide_render=True; q=w.modifiers.new('hole','BOOLEAN'); q.object=c; q.operation='DIFFERENCE'; q.solver='EXACT'
    for s in (-1,1): box((s*.53,1.30,1.2025),(.09,.1,2.165),'trim',.006)
    box((0,1.30,2.33),(1.15,.1,.09),'trim',.008); box((0,1.36,1.2),(.98,.06,2.17),'door_',.004); box((0,1.29,.135),(1.0,.12,.03),'steel',.004)
    tube([(.385,1.33,.84),(.385,1.265,.84)],.009,'steel',0); tube([(.385,1.33,1.10),(.385,1.265,1.10)],.009,'steel',0); cyl((.385,1.262,.78),(.385,1.262,1.16),.0135,'steel'); cyl((.385,1.335,1.27),(.385,1.31,1.27),.026,'steel')
    mat('coir','#8d6c45',1); real.vary('coir','#7d5e3a','#9c7a50',40,bump=1,dist=.004,bs=420); mat('coirb','#3a3530',.95); box((0,.72,.128),(.9,.5,.018),'coir',.006); 
    mat('card_','#a5805a',.88); real.vary('card_','#a17c56','#aa855e',2.2,bump=.12,bs=240); mat('tape_','#86643d',.28,coat=.35)
    def carton(c,s,yaw):
        R=Matrix.Rotation(yaw,3,'Z'); box(c,s,'card_',.004,rot=(0,0,yaw)); top=c[2]+s[2]/2
        box((c[0],c[1],top+.0004),(.054,s[1]*1.001,.0012),'tape_',.0004,rot=(0,0,yaw))
        for k in (-1,1): box(V((c[0],c[1],top-.035))+R@V((0,k*(s[1]/2+.0005),0)),(.054,.0012,.07),'tape_',.0004,rot=(0,0,yaw))
        box(V((c[0],c[1],top-.0006))+R@V((0,0,0)),(.0022,s[1]*.995,.003),'coirb',.0002,rot=(0,0,yaw))
    carton((.0,.80,.137+.21),(.60,.44,.42),.10); carton((-.04,.82,.137+.42+.145),(.47,.36,.29),-.13); carton((.44,.40,.12+.135),(.34,.30,.27),.42)
    px,py=-.80,.78; mat('terra','#a85c3e',.8); real.vary('terra','#a05537','#b46a49',6,bump=.2,bs=90); cyl((px,py,.12),(px,py,.44),.145,'terra',.19); cyl((px,py,.41),(px,py,.46),.2,'terra',.2); mat('agave','#6d927c',.55); real.vary('agave','#5f8570','#7fa38c',5)
    for i in range(30):
        a=i*2.399; el=.30+1.15*(i/30); scenes.leaf((px,py,.44),(math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)),.40+.10*(i%3),.036,'agave',.04)
    d=V((.80,1.0,-.92)); sun(d,5.0,(1,.90,.76),.012); area((0,-4,3.2),(0,1,1),4,60,(.92,.96,1))
    mat('frond','#5d7f4a',.6); c=V((-.1,1.3,2.35))-d.normalized()*2.6        # palm leaves out of view, for the shadows on the wall
    for i in range(15):
        a=-1.0+i*.21; o=scenes.leaf(c+V((-.9,0,.35)),(math.cos(a),.25*math.sin(i*2.1),math.sin(a)*.8-.15),1.5+.25*math.sin(i*1.7),.035,'frond',.28); o.visible_camera=False
    co=camera((0,-5,1.4),(0,.8,.98),30,spp=spp,scale=scale); co.location=(-.30,-4.4,1.32); co.rotation_euler=(V((.0,1.3,1.20))-co.location).to_track_quat('-Z','Y').to_euler(); co.data.angle=2*math.atan(1.72/2/5.3); co.data.shift_y=.02; ambient(.50); return co
def card(x,y,z,yaw,lines,size=.034,w=.178,h=.127,f='Caveat',m='ink_'):
    keep=lib.ROOT; group((x,y,z),yaw); mat('cardw','#faf6ec',.8); mat(m,'#22406f',.6); mat('heart_','#c23a3f',.6); t=.20
    box((0,0,h/2*math.cos(t)),(w,.0011,h),'cardw',.0004,rot=(-t,0,0)); box((0,h*math.sin(t)*1.0+.0,h/2*math.cos(t)),(w,.0011,h),'cardw',.0004,rot=(t,0,0))
    R=Matrix.Rotation(-t,3,'X')
    for i,s in enumerate(lines):
        o=text(s,V((0,0,h/2*math.cos(t)))+R@V((0,-.0009,(len(lines)-1)*size*.52-i*size*1.04+.004)),size,m,(math.pi/2-t,0,0),ext=.0001); o.data.font=font(f); o.data.offset=.0011
    lib.ROOT=keep
def lamp_light(p,e):
    l=bpy.data.lights.new('bulb','POINT'); l.energy=e; l.color=(1,.74,.46); l.shadow_soft_size=.07; o=bpy.data.objects.new('bulb',l); bpy.context.scene.collection.objects.link(o); o.location=p; return o
def bedside(scale=1,spp=16,on=True):
    lib.reset(); real.looks('bed'); group((-.86,-.60,-.02),0); bed_at(.62); lp=nightstand(0,.36,.62,.44,.62,on=1.5 if on else 0); flowers(-.17,.36,.62,.92,12); card(.105,.215,.62,-7,['Welcome','home, Mom!'],.0465)
    co=camera((0,-2.2,1.0),(0,.3,.8),30,spp=spp,scale=scale); look_at(co,.50,.785,8,.53,3.4); daylight_room('room',1.6,.62,1.9,1.5,plant_=False)
    M['shade_'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.66,.36,1)
    if on: lamp_light(lp+V((0,0,.02)),2.2)
    q=co.data.dof; q.use_dof=True; q.focus_distance=.50*3.4+.185; q.aperture_fstop=8; return co
def evening(scale=1,spp=16):
    G=wide(scale,spp,True,True); sc=bpy.context.scene
    for o in [o for o in sc.objects if o.type=='LIGHT']:
        if o.data.type=='SUN': o.data.energy=.9; o.data.color=(1,.55,.32); o.data.angle=.03
        else: o.data.energy*=.30; o.data.color=(.62,.72,1)
    ambient(.12); lamp_light(G['lamp']+V((0,0,.02)),58); M['shade_'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.66,.36,1); return G
