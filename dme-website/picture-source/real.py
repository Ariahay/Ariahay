"""Lifelike room pictures:  python real.py walker,commode 900 40 out/real   or all the way around:  python real.py spin scooter 560 32 out/turn   or for the home page:  python real.py home wheelchair,liftchair 1300 40 out/home"""
import sys,time,math; sys.path.insert(0,'.')
from lib import *; import lib, prod, prod2, scenes
from scenes import planks
sub=prod2.sub
def noise_in(n,scale,detail=6,stretch=(1,1,1),coord='Object'):
    tc=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=detail
    n.links.new(tc.outputs[coord],mp.inputs[0]); n.links.new(mp.outputs[0],t.inputs['Vector']); return t
def rough(name,lo,hi,scale=30,stretch=(1,1,1)):                # uneven shine: smudges and wear instead of one clean gloss
    n=M[name].node_tree; t=noise_in(n,scale,8,stretch); r=n.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=lo; r.inputs[4].default_value=hi
    n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],n.nodes['Principled BSDF'].inputs['Roughness'])
def vary(name,a,b,scale=6,stretch=(1,1,1),bump=0,dist=.001,bs=None):    # two close shades mixed, plus surface relief
    n=M[name].node_tree; p=n.nodes['Principled BSDF']; t=noise_in(n,scale,8,stretch); c=n.nodes.new('ShaderNodeValToRGB'); c.color_ramp.elements[0].position=.32; c.color_ramp.elements[0].color=srgb(a); c.color_ramp.elements[1].position=.68; c.color_ramp.elements[1].color=srgb(b)
    n.links.new(t.outputs[0],c.inputs[0]); n.links.new(c.outputs[0],p.inputs['Base Color'])
    if bump:
        q=noise_in(n,bs,5) if bs else t; k=n.nodes.new('ShaderNodeBump'); k.inputs['Strength'].default_value=bump; k.inputs['Distance'].default_value=dist; n.links.new(q.outputs[0],k.inputs['Height']); n.links.new(k.outputs[0],p.inputs['Normal'])
def looks(name):
    mat('alu','#b4b7bb',.3,1); rough('alu',.2,.4,16,(1,1,.2)); mat('steel','#85898f',.35,1); rough('steel',.24,.5,40); mat('chrome','#d4d6d9',.12,1); rough('chrome',.07,.2,14)
    mat('vinyl','#15161a',.45); vary('vinyl','#121317','#1c1d22',5,bump=.5,dist=.0012,bs=380); rough('vinyl',.36,.56,9)
    mat('black','#141416',.6); vary('black','#101012','#1b1b1e',12,bump=.3,bs=420); mat('rubber','#19191b',.8); vary('rubber','#161617','#252527',20,bump=.3,bs=260)
    mat('plastic','#e9e7e1',.38,sss=.05); rough('plastic',.28,.48,12); mat('white','#e4e2dc',.42); rough('white',.34,.5,12); mat('grey','#5d6167',.55); mat('tip','#4a4b4e',.85); mat('lgrey','#a3a7aa',.5); rough('lgrey',.36,.56,26)
    mat('sheet','#e9e6df',.9,sheen=.2); vary('sheet','#e4e0d8','#efece6',4,bump=.7,dist=.004,bs=9); mat('soft','#ecebe7',.92,sss=.1,sheen=.3); vary('soft','#e6e4df','#f2f1ed',7,bump=.6,dist=.0025,bs=60)
    mat('blanket','#5b7089',.95,sheen=.4); vary('blanket','#4d627c','#6a7f97',30,bump=.9,dist=.003,bs=130); mat('wood','#855636',.45,coat=.15); vary('wood','#6f4529','#9b6b45',3,(14,14,1.2),bump=.12); rough('wood',.32,.52,8)
    mat('padblue','#8fb4cf',.8); vary('padblue','#86abc7','#9cbfd8',9,bump=.4,bs=90); mat('cream','#e6e2d9',.35,coat=.2)
    mat('film','#c3d5e3',.28,coat=.35); vary('film','#b9cddd','#cfdeea',5,bump=.75,dist=.006,bs=16)
    if name in ('wheelchair','commode','transport'): mat('navy','#8b9095',.35,1); rough('navy',.2,.42,18)
    else: mat('navy','#1f3a66',.45); rough('navy',.34,.55,12)
    if name in ('power','scooter','rollator'): mat('red','#8c1a1e',.3,coat=.55); vary('red','#821619','#961f23',4)
    else: mat('red','#a12a2c',.45); rough('red',.35,.55,14)
    mat('vinylblue','#3b5f86',.5); vary('vinylblue','#34587f','#476c93',5,bump=.35,bs=200)
def after(name):                                               # products that bring their own colors
    if name=='liftchair':
        for k,a,b in (('plush','#5f4a3b','#735b49'),('plush2','#54402f','#67503f')): vary(k,a,b,16,bump=.8,dist=.002,bs=190)
    if name=='patientlift': vary('sling_','#33475c','#435a72',22,bump=.8,dist=.002,bs=240)
    if name=='armsling': vary('form','#c9beb0','#d6ccbf',3,bump=.1,bs=200); vary('cloth','#1b2940','#26364f',30,bump=.9,dist=.0015,bs=420); vary('strap','#20304a','#2b3d59',30,bump=.6,bs=420)
    if name=='skincare':
        for o in bpy.data.objects:
            if o.type=='FONT' and o.data.body in ('Barrier','cream'): o.location.y-=.0062; o.rotation_euler.x=math.pi/2+.17
    if name=='armsling':
        for o in list(bpy.data.objects):
            if o.name.startswith('ball') and o.data.materials[0]==M['form'] and o.scale.x>1.4: o.scale=(1.5,.5,.72)
        c=V((-.045,-.171,.302))
        for k in range(4): tube([c+V((0,0,.018-.013*k)),c+V((-.04,-.001,.016-.0125*k)),c+V((-.075-.006*(1<=k<=2),.008,.011-.0115*k))],.0082-.0006*(k==3),'form',.02)
        tube([c+V((.012,-.02,.012)),c+V((-.012,-.028,.022)),c+V((-.034,-.024,.024))],.0088,'form',.015)
    if name=='cushions': vary('foam_','#2a2c31','#383b41',10,bump=.6,bs=300) if 'foam_' in M else None
def quad(p,m,parent=False):
    me=bpy.data.meshes.new('b'); me.from_pydata([tuple(v) for v in p],[],[(0,1,2,3)]); return link(bpy.data.objects.new('b',me),m,parent)
def tiles(name,a,b,mortar,w,h,off,ro):
    m=mat(name,a,ro); n=m.node_tree; p=n.nodes['Principled BSDF']; tc=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); br=n.nodes.new('ShaderNodeTexBrick'); br.offset=off
    for k,v in (('Color1',a),('Color2',b),('Mortar',mortar)): br.inputs[k].default_value=srgb(v)
    for k,v in (('Scale',1),('Mortar Size',.0028),('Brick Width',w),('Row Height',h)): br.inputs[k].default_value=v
    bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.002; bp.invert=True
    n.links.new(tc.outputs['Object'],mp.inputs[0]); n.links.new(mp.outputs[0],br.inputs['Vector']); n.links.new(br.outputs['Color'],p.inputs['Base Color']); n.links.new(br.outputs['Fac'],bp.inputs['Height']); n.links.new(bp.outputs[0],p.inputs['Normal']); return mp
def setting(kind,span,near=None):
    sc=bpy.context.scene; k=span/1.3; wy=near or max(1.0,span*.8); drop=-.74 if kind=='table' else 0
    for o in [o for o in sc.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
    sc.world.node_tree.nodes['Background'].inputs[1].default_value=.32
    if kind=='bath':
        tiles('floor_','#cfccc5','#c4c1b9','#8f8c86',.3,.3,0,.32); mp=tiles('wall_','#eceae4','#e6e4dd','#c3c0b8',.2,.1,.5,.14); mp.inputs['Rotation'].default_value=(math.pi/2,0,0)
    else:
        planks('floor_','#a97f55','#8f6843',1.15,.125); mat('wall_','#d5cec1',.92); vary('wall_','#d2cbbe','#dad4c8',2,bump=.25,bs=150)
    mat('trim','#ece8df',.45); f=box((0,0,drop-.05),(12,12,.1),'floor_',.001); f.parent=None; f.rotation_euler=(0,0,math.radians(9 if kind!='bath' else 0))
    w=box((0,wy+.05,1.5+drop),(12,.1,3.4),'wall_',.001); w.parent=None
    if kind!='bath':
        for z,h,d in ((.075,.15,.03),(.157,.014,.02)): box((0,wy-d/2,z+drop),(12,d,h),'trim',.004).parent=None
    if kind=='table': 
        mat('top','#7d5434',.4,coat=.2); vary('top','#694324','#93683f',2.2,(1.3,16,1),bump=.1); rough('top',.28,.5,6); box((0,.05,-.02),(1.9,.95,.04),'top',.006).parent=None
    if kind!='bath':                                            # soft plant in the background
        mat('leaf','#46693a',.45); vary('leaf','#38582f','#567a45',8); mat('pot','#b9a58d',.8); px=-span*.62-.12; py=wy-.28; s=1 if kind!='table' else .8
        cyl((px,py,drop),(px,py,drop+.32*s),.12*s,'pot',.155*s).parent=None; keep=lib.ROOT; lib.ROOT=None
        for i in range(20):
            a=i*2.4; el=.65+.85*((i*7)%10)/10; d=(math.cos(a)*math.cos(el),math.sin(a)*math.cos(el)*.6,math.sin(el)); scenes.leaf((px+.03*math.cos(a),py,drop+.3*s+.25*((i*3)%7)/7),d,(.5+.25*((i*5)%6)/6)*s,.07,'leaf',.45)
        lib.ROOT=keep
    l=bpy.data.lights.new('sun','SUN'); l.energy=4.6; l.angle=.014; l.color=(1,.89,.74); o=bpy.data.objects.new('sun',l); sc.collection.objects.link(o); d=V((1.0,.95,-.8)); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    mat('frame','#ffffff',.6); base=V((0,.1*k,.35*k))-d.normalized()*5; rt=d.cross(V((0,0,1))).normalized(); up=rt.cross(d).normalized(); W,H=1.35*k,1.15*k         # window frame out of view: casts the paned light
    def hide(q): q.parent=None; q.visible_camera=False; q.visible_glossy=False
    for a,b in [((x,-H),(x,H)) for x in (-W/2,W/2*0,W/2)]+[((-W,y),(W,y)) for y in (-H,.05*k,H)]: hide(cyl(base+rt*a[0]+up*a[1],base+rt*b[0]+up*b[1],.026*k,'frame'))
    for cx,cy,sx,sy in ((-W/2-4,0,8,16),(W/2+4,0,8,16),(0,H+4,16,8),(0,-H-4,16,8)): hide(quad([base+rt*(cx+a*sx/2)+up*(cy+b*sy/2) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],'frame'))
    area((-2.6*k,-1.7*k,1.7*k),(0,.1,.35*k),1.5*k,72*k*k,(.88,.94,1),sy=1.8*k); area((2.4*k,-2.9*k,2.3*k),(0,0,.4*k),2.4*k,34*k*k,(1,.96,.9))
def nebulizer():
    mat('clear','#f3f7f8',.08,trans=.95); mat('tubing','#e8eef0',.18,trans=.8); mat('teal','#4f8f93',.35)
    box((-.07,.05,.06),(.2,.155,.105),'white',.03); box((-.07,.05,.024),(.204,.16,.04),'lgrey',.018); box((-.07,.05,.1135),(.12,.075,.006),'white',.003)
    for i in range(9): box((-.128+.0095*i,-.0285,.074),(.0042,.004,.032),'black',.0018)
    box((.002,-.0285,.078),(.018,.007,.026),'lgrey',.003); box((.002,-.0315,.083),(.012,.004,.011),'grey',.0015); cyl((-.135,-.027,.03),(-.135,-.047,.03),.0062,'lgrey'); cyl((-.135,-.041,.03),(-.135,-.056,.03),.0072,'clear')
    ctl=[(-.135,-.05,.03),(-.135,-.1,.022),(-.115,-.15,.005),(-.05,-.165,.005),(-.01,-.12,.005),(-.05,-.085,.0055),(-.09,-.115,.012),(-.03,-.185,.012),(.06,-.17,.005),(.13,-.14,.005),(.165,-.09,.012),(.15,-.05,.03)]
    cu=bpy.data.curves.new('n','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0036; cu.bevel_resolution=6; cu.resolution_u=24; s=cu.splines.new('NURBS'); s.points.add(len(ctl)-1); s.order_u=4; s.use_endpoint_u=True
    for i,p in enumerate(ctl): s.points[i].co=(*p,1)
    link(bpy.data.objects.new('n',cu),'tubing'); c=.15
    for a,b,r,m,r2 in ((.022,.036,.0052,'clear',None),(.034,.05,.011,'clear',.0235),(.05,.08,.0235,'clear',.0245),(.038,.06,.0125,'clear',.0215),(.079,.091,.0268,'teal',None),(.091,.103,.0225,'clear',.012),(.102,.122,.0115,'clear',None)): cyl((c,-.05,a),(c,-.05,b),r,m,r2)
    for k in range(20): a=k*math.pi/10; cyl((c+.0268*math.cos(a),-.05+.0268*math.sin(a),.08),(c+.0268*math.cos(a),-.05+.0268*math.sin(a),.09),.0014,'teal',seg=8)
    cyl((c-.03,-.05,.131),(c+.036,-.05,.131),.0118,'white'); cyl((c-.052,-.05,.131),(c-.028,-.05,.131),.0135,'teal'); cyl((c-.098,-.05,.131),(c-.05,-.05,.131),.0085,'white',.0122); cyl((c+.034,-.05,.131),(c+.05,-.05,.131),.013,'clear')
    for sx in (-1,1): box((c+sx*.022,-.03,.03),(.004,.05,.06),'white',.0015,rot=(0,sx*.08,0))
    box((c,-.03,.003),(.062,.062,.006),'white',.002)
def quadcane():
    x=.12; tube([(x,-.07,.875),(x,-.02,.9),(x,.0,.8),(x,.0,.12)],.0125,'alu',.03); tube([(x,-.1,.885),(x,.03,.905)],.019,'black',.03); cyl((x,0,.44),(x,0,.475),.0165,'black'); cyl((x,0,.1),(x,0,.15),.019,'black')
    for k in range(5): ball((x+.0122,0,.5+.03*k),.0038,'black')
    for a in (.7,2.44,3.84,5.58):
        d=V((math.cos(a)*.1,math.sin(a)*.085,0)); tube([(x,0,.12),V((x,0,.115))+d*.6,V((x,0,.02))+d],.0085,'black',.03); cyl(V((x,0,0))+d,V((x,0,.035))+d,.0155,'tip',.012)
def leaning(wy):                                               # single-tip cane resting against the wall
    o=bpy.data.objects.new('lean',None); bpy.context.scene.collection.objects.link(o); keep=lib.ROOT; lib.ROOT=o; mat('caneblue','#1f3f73',.3,.6); rough('caneblue',.25,.42,20)
    tube([(0,0,.02),(0,0,.86),(0,-.012,.935),(0,-.1,.935),(0,-.115,.87)],.0115,'caneblue',.05); tube([(0,-.004,.905),(0,-.014,.936),(0,-.1,.936),(0,-.114,.875)],.0165,'black',.05); cyl((0,0,0),(0,0,.05),.0185,'tip',.0145); cyl((0,0,.36),(0,0,.39),.0155,'steel')
    for k in range(5): ball((.0112,0,.2+.028*k),.0036,'black')
    a=math.asin(.2/.95); o.rotation_euler=(-a,math.radians(-3),0); o.location=(-.17,wy-.2-.02,.004); lib.ROOT=keep
def slab(pts,h,m,b=.0015,z=0,smooth=False):                     # flat shape cut from a plate: pts in x,y
    def f(bm):
        lo=[bm.verts.new((x,y,z)) for x,y in pts]; hi=[bm.verts.new((x,y,z+h)) for x,y in pts]; n=len(pts); bm.faces.new(lo[::-1]); bm.faces.new(hi)
        for i in range(n): bm.faces.new((lo[i],lo[(i+1)%n],hi[(i+1)%n],hi[i]))
    o=mesh_obj('slab',f,m,smooth); q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=3; q.limit_method='ANGLE'; o.modifiers.new('w','WEIGHTED_NORMAL'); return o
def group(x,y,turn):
    o=bpy.data.objects.new('kit',None); bpy.context.scene.collection.objects.link(o); o.location=(x,y,0); o.rotation_euler=(0,0,math.radians(turn)); lib.ROOT=o; return o
def toolkit():                                                 # repairs: a power chair with a toolbox, and tools with a new front wheel laid out on a cloth
    keep=lib.ROOT; keep.location=(-.15,.2,0); tube([(0,-.12,.5357),(0,-.2,.45),(0,-.214,.435)],.02,'black',0); mat('kitred','#9c1f22',.34,coat=.3); vary('kitred','#921a1d','#a6262a',7); rough('kitred',.26,.46,14)
    group(.49,-.24,-16); box((0,0,.088),(.46,.21,.172),'kitred',.007); box((0,0,.172),(.474,.224,.014),'kitred',.005); box((0,-.1045,.082),(.36,.006,.07),'kitred',.003)
    lid=slab([(-.105,0),(-.109,.03),(-.064,.068),(.064,.068),(.109,.03),(.105,0)],.466,'kitred',.004); lid.rotation_mode='XYZ'; lid.rotation_euler=(math.pi/2,0,math.pi/2); lid.location=(-.233,0,.18)
    for x in (-.13,.13): box((x,-.114,.172),(.04,.008,.066),'chrome',.003); box((x,-.12,.156),(.03,.008,.02),'steel',.003); box((x*.72,0,.251),(.03,.03,.008),'steel',.003)
    tube([(-.094,0,.25),(-.094,0,.288),(.094,0,.288),(.094,0,.25)],.0062,'steel',.022); cyl((-.066,0,.288),(.066,0,.288),.0135,'black'); cyl((0,-.112,.172),(0,-.118,.172),.011,'chrome')
    g=group(.06,-.56,9); mat('cloth_','#3d5674',.95,sheen=.4); vary('cloth_','#36506e','#46607f',26,bump=.8,dist=.002,bs=210)
    def cloth(bm):
        nx,ny=70,46; v=[[bm.verts.new((.56*(i/nx-.5)+.006*math.sin(j*.21+1),.34*(j/ny-.5)+.006*math.sin(i*.16),.0035+.0035*math.sin(i*.19+j*.13)*math.sin(j*.11-i*.05)+(.004*abs(math.sin(i*.33+j*.2)) if min(i,nx-i,j,ny-j)<2 else 0))) for j in range(ny+1)] for i in range(nx+1)]
        for i in range(nx):
            for j in range(ny): bm.faces.new((v[i][j],v[i+1][j],v[i+1][j+1],v[i][j+1]))
    c=mesh_obj('cloth',cloth,'cloth_'); q=c.modifiers.new('s','SOLIDIFY'); q.thickness=.0022
    z=.009
    def wrench(x,y,turn,k=1):
        o=bpy.data.objects.new('w',None); bpy.context.scene.collection.objects.link(o); o.parent=g; o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(turn)); lib.ROOT=o
        slab([(-.085*k,-.0072*k),(.085*k,-.0062*k),(.085*k,.0062*k),(-.085*k,.0072*k)],.0062*k,'chrome',.0024*k,.0012); ring((.099*k,0,.0052*k),(0,0,1),.0135*k,.0056*k,'chrome',.95)
        a0=.46; j=[(-.1*k+.0215*k*math.cos(t),.0215*k*math.sin(t)) for t in [math.pi-a0-(2*math.pi-2*a0)*i/40 for i in range(41)]]; j+=[(-.1*k-.0010*k,-.0092*k),(-.1*k+.0045*k,0),(-.1*k-.0010*k,.0092*k)]
        o2=slab(j,.0086*k,'chrome',.0014*k); lib.ROOT=g
    wrench(-.13,-.075,14,1.12); wrench(-.105,-.015,20,.86)
    o=bpy.data.objects.new('d',None); bpy.context.scene.collection.objects.link(o); o.parent=g; o.location=(-.08,.075,z+.0145); o.rotation_euler=(0,0,math.radians(9)); lib.ROOT=o; mat('grip','#c98a1b',.35,coat=.3)
    cyl((-.125,0,0),(-.03,0,0),.0148,'grip',.0142,.004); cyl((-.105,0,0),(-.045,0,0),.0156,'black',.0152,.002); cyl((-.03,0,0),(-.02,0,0),.011,'grip',.007); cyl((-.02,0,0),(.095,0,0),.0036,'chrome'); box((.099,0,0),(.012,.0082,.0022),'chrome',.0006)
    lib.ROOT=g; ring((.165,.02,.026),(0,0,1),.063,.0165,'rubber',1.05); cyl((.165,.02,.012),(.165,.02,.04),.05,'lgrey'); cyl((.165,.02,.01),(.165,.02,.048),.0165,'steel'); cyl((.165,.02,.0485),(.165,.02,.0495),.007,'black')
    lib.ROOT=keep
def soften():                                                  # packs become soft plastic bags: creased film, pinched top
    for o in [o for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0]==M['film']]:
        s=max(v.co.z for v in o.data.vertices); w=max(v.co.x for v in o.data.vertices)
        for v in o.data.vertices:
            t=max(0,v.co.z/s); v.co.y*=1-.42*t**5; v.co.z+=.006*math.sin(v.co.x/w*7+1)*t**3
        tx=bpy.data.textures.new('crease','CLOUDS'); tx.noise_scale=.045; tx.noise_depth=3; q=o.modifiers.new('ss','SUBSURF'); q.levels=q.render_levels=1; k=o.modifiers.new('c','DISPLACE'); k.texture=tx; k.strength=.007; k.mid_level=.62; k.texture_coords='GLOBAL'
        if s>.08:                                              # heat-sealed strip along the top
            f=quad([(-w*.8,0,s-.004),(w*.8,0,s-.004),(w*.8,.006,s+.018),(-w*.8,.006,s+.018)],'film'); f.parent=o; z=f.modifiers.new('s','SOLIDIFY'); z.thickness=.002
def finish(src,dst,grain=5):
    from PIL import Image,ImageFilter; import numpy as np
    im=Image.open(src).convert('RGB').filter(ImageFilter.GaussianBlur(.4)); a=np.asarray(im).astype(float); h,w=a.shape[:2]; rng=np.random.default_rng(4)
    g=rng.normal(0,1,(h,w,1))*.8+rng.normal(0,1,(h,w,3))*.35; y,x=np.mgrid[0:h,0:w]; v=1-.15*(((x/w-.5)**2+(y/h-.5)**2)*2)**1.2
    Image.fromarray(np.clip(a*v[...,None]+g*grain*(1-.45*a/255),0,255).astype('uint8')).save(dst)
# setting, turn, picture width, aim height, camera tilt
SET={'wheelchair':('room',-38,1.5,.44,13),'transport':('room',-38,1.45,.45,13),'power':('room',-36,1.6,.55,13),'scooter':('room',-46,1.7,.45,14),'walker':('room',-32,1.32,.43,13),'rollator':('room',-38,1.45,.44,13),'cane':('room',-24,1.22,.46,10),
'bed':('room',-52,2.75,.42,17),'airmattress':('room',-50,2.35,.05,26),'patientlift':('room',-52,2.35,.8,10),'trapeze':('room',-52,3.0,.9,13),'liftchair':('room',-34,1.75,.58,12),'commode':('room',-30,1.3,.43,14),
'showerchair':('bath',-30,1.2,.42,14),'tubbench':('bath',-24,1.3,.42,14),'raisedseat':('bath',-34,1.25,.38,16),
'nebulizer':('table',-6,.52,.055,24),'cushions':('table',-4,1.12,.04,28),'briefs':('table',-8,.84,.13,17),'underpads':('table',-6,1.12,.08,22),'skincare':('table',-6,.7,.08,17),'baby':('table',-6,.82,.11,18),'armsling':('table',14,.94,.36,8),'repair':('room',-36,2.04,.515,15)}
def stage(n,res,smp,wide=1,sink=0):
    kind,yaw,span,tz,tilt=SET[n]; span*=wide; tz-=sink*span; fix=n=='repair'; n='power' if fix else n; lib.reset(); looks(n); {'nebulizer':nebulizer,'cane':quadcane}.get(n,prod.P[n][0])(); after(n); lib.ROOT.rotation_euler=(0,0,math.radians(yaw))
    D=span*2.3; e=math.radians(tilt); cam=(.05*span,-D*math.cos(e),tz+D*math.sin(e)); co=studio(res,smp,cam=cam,target=(0,0,tz),span=span,catcher=False); setting(kind,span,.42 if n=='cane' else None)
    if n=='cane': leaning(.42)
    if fix: toolkit()
    if n in ('briefs','baby','underpads','skincare'): soften()
    sc=bpy.context.scene; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.55; sc.cycles.max_bounces=8; sc.cycles.transmission_bounces=8
    q=co.data.dof; q.use_dof=True; q.focus_distance=D-.12*span; q.aperture_fstop=3.6 if kind!='table' else 9/max(.55,span)
    return yaw
HOME={'wheelchair':(1.32,-.02),'liftchair':(1.44,-.035)}      # home page: more room around the product, so all of it fits in the circle
if __name__=='__main__':
    import os; spin=sys.argv[1]=='spin'; home=sys.argv[1]=='home'; a=sys.argv[2:] if spin or home else sys.argv[1:]; names,res,smp,out=a[0].split(','),int(a[1]),int(a[2]),a[3]; os.makedirs(out,exist_ok=True)
    for n in names:
        t=time.time()
        if spin:                                               # the product turns in place while the room stays still: 24 views
            yaw=stage(n,res,smp,1.12,.02)
            for i in range(24):
                f=f'{out}/{n}_{i:02d}'
                if os.path.exists(f+'-photo.png'): continue
                lib.ROOT.rotation_euler=(0,0,math.radians(yaw+15*i)); render(f+'.png'); finish(f+'.png',f+'-photo.png',3.5); print('VIEW',n,i,round(time.time()-t,1),flush=True)
            for o in lib.ROOT.children_recursive: o.hide_render=True                  # the empty room, which join.py uses to keep the background still
            render(f'{out}/{n}_room.png'); finish(f'{out}/{n}_room.png',f'{out}/{n}_room-photo.png',3.5)
        else: stage(n,res,smp,*(HOME[n] if home else ())); render(f'{out}/{n}.png'); finish(f'{out}/{n}.png',f'{out}/{n}-photo.png')
        print('DONE',n,round(time.time()-t,1),flush=True)
