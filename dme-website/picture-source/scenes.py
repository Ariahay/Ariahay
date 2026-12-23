import sys,time; sys.path.insert(0,'.')
from lib import *; import lib, prod, random
def sub(loc,yaw):
    lib.ROOT=bpy.data.objects.new('r',None); bpy.context.scene.collection.objects.link(lib.ROOT); lib.ROOT.location=loc; lib.ROOT.rotation_euler=(0,0,math.radians(yaw))
def emit(name,col,st):
    m=mat(name,col); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=srgb(col); b.inputs['Emission Strength'].default_value=st; b.inputs['Base Color'].default_value=(0,0,0,1)
def planks(name='floor',a='#b98a5e',b_='#a87848',sx=.9,sy=.14):
    m=mat(name,a,.38,coat=.25); n=m.node_tree; b=n.nodes['Principled BSDF']; tc=n.nodes.new('ShaderNodeTexCoord'); br=n.nodes.new('ShaderNodeTexBrick')
    br.inputs['Color1'].default_value=srgb(a); br.inputs['Color2'].default_value=srgb(b_); br.inputs['Mortar'].default_value=srgb('#6d4a2c'); br.inputs['Scale'].default_value=1; br.inputs['Mortar Size'].default_value=.0025; br.inputs['Brick Width'].default_value=sx; br.inputs['Row Height'].default_value=sy
    ns=n.nodes.new('ShaderNodeTexNoise'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(2,40,1); ns.inputs['Scale'].default_value=2; ns.inputs['Detail'].default_value=6
    mx=n.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.35
    n.links.new(tc.outputs['Object'],br.inputs['Vector']); n.links.new(tc.outputs['Object'],mp.inputs['Vector']); n.links.new(mp.outputs[0],ns.inputs['Vector']); n.links.new(br.outputs[0],mx.inputs[6]); n.links.new(ns.outputs[0],mx.inputs[7]); n.links.new(mx.outputs[2],b.inputs['Base Color'])
def leaf(base,dir_,L,W,m,droop=.5):
    base=V(base); d=V(dir_).normalized(); side=d.cross(V((0,0,1))).normalized()
    def f(bm):
        rows=[]; n=12
        for i in range(n+1):
            t=i/n; p=d*L*t+V((0,0,-droop*L*t*t)); w=W*math.sin(math.pi*min(1,t*.94+.05))**.8
            rows.append([bm.verts.new(p+side*w*k+V((0,0,abs(k)*w*.35))) for k in (-1,-.5,0,.5,1)])
        for a,b in zip(rows,rows[1:]):
            for j in range(4): bm.faces.new((a[j],a[j+1],b[j+1],b[j]))
    o=mesh_obj('leaf',f,m); o.location=base; s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.004; return o
def curtain(x0,x1,y,z0,z1,m,folds):
    def f(bm):
        nx=160; nz=6; g=[]
        for j in range(nz+1):
            z=z0+(z1-z0)*j/nz; row=[]
            for i in range(nx+1):
                t=i/nx; row.append(bm.verts.new((x0+(x1-x0)*t,y+.045*math.sin(t*folds*2*math.pi)+.012*math.sin(t*folds*3.1*math.pi+j*.5),z)))
            g.append(row)
        for j in range(nz):
            for i in range(nx): bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
    return mesh_obj('cur',f,m)
def room():
    lib.reset(); sub((0,0,0),0)
    planks('floor','#b59274','#a5825f'); mat('wood','#a87a55',.42,coat=.3); mat('wall','#cfdeec',.9); mat('trim','#f2f4f6',.4); mat('rug','#1b3f7a',.95,0,('noise',150,1),sheen=.4); mat('rug2','#d9e6f2',.95,0,('noise',150,1),sheen=.4); mat('leaf','#3f7d4c',.45); mat('leaf2','#5b9a58',.45); mat('pot','#c9252b',.35,coat=.4); mat('cloth','#f4f6f8',.85,trans=.25)
    emit('sky','#a9d0f2',1.7); emit('hill1','#dcb6ae',1.35); emit('hill2','#cf9688',1.15); emit('hill3','#b97767',1.0); emit('shade','#ffe6bd',2.6)
    W=2.3; box((0,0,-.05),(9,7,.1),'floor',.001)
    # back wall with window opening x -1.55..0.15, z .75..2.25
    x0,x1,z0,z1=-1.75,.05,.72,2.3
    box((-3.4,W+.08,1.5),(2*(3.4+x0)*1.0,.16,3),'wall',.001); box((x0-1.5,W+.08,1.5),(3,.16,3),'wall',.001); box((x1+2.2,W+.08,1.5),(4.4,.16,3),'wall',.001); box(((x0+x1)/2,W+.08,z0/2),(x1-x0,.16,z0),'wall',.001); box(((x0+x1)/2,W+.08,(z1+3)/2),(x1-x0,.16,3-z1),'wall',.001)
    box((3.1,0,1.5),(.16,7,3),'wall',.001); box((0,0,3.05),(9,7,.1),'trim',.001); box((0,W-.012,.07),(9,.025,.14),'trim',.004)
    for z in (z0,z1): box(((x0+x1)/2,W-.01,z),(x1-x0+.18,.1,.07),'trim',.008)
    for x in (x0,x1,(x0+x1)/2): box((x,W+.02,(z0+z1)/2),(.07,.08,z1-z0),'trim',.008)
    box(((x0+x1)/2,W-.06,z0-.02),(x1-x0+.3,.2,.045),'trim',.012)
    # outside
    def flat(y,pts,m):
        def f(bm):
            v=[bm.verts.new((p[0],0,p[1])) for p in pts]; bm.faces.new(v)
        o=mesh_obj('h',f,m,False); o.location=(0,y,0); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False; return o
    flat(9,[(-9,-2),(9,-2),(9,9),(-9,9)],'sky')
    random.seed(4)
    def ridge(y,b,h,s,m,n=60): flat(y,[(-9,-2)]+[(9-0*i,-2) for i in (0,)]+[(9-18*i/n,b+h*(.5*math.sin(i*.21*s+s)+.3*math.sin(i*.53*s+2*s)+.12*math.sin(i*1.7+s))) for i in range(n+1)],m)
    ridge(8.6,2.0,.55,1.0,'hill1'); ridge(8.2,1.5,.45,1.7,'hill2'); ridge(7.8,1.0,.3,2.3,'hill3')
    tube([(x0-.55,W-.13,2.45),(x1+.55,W-.13,2.45)],.014,'navy',0); curtain(x0-.5,x0+.08,W-.13,.03,2.44,'cloth',6); curtain(x1-.08,x1+.46,W-.13,.03,2.44,'cloth',6)
    ring((-.55,-.25,.004),(0,0,1),.62,.62,'rug',.012); ring((-.55,-.25,.012),(0,0,1),1.16,.035,'rug2',.2)
    # picture: rings motif
    box((1.95,W-.02,1.72),(.78,.03,.62),'trim',.006); box((1.95,W-.036,1.72),(.68,.006,.52),'rug2',.002); box((1.95,W-.04,1.56),(.66,.004,.18),'hill2',.001); ball((2.08,W-.042,1.78),.075,'red',(1,.05,1)); box((1.86,W-.044,1.6),(.3,.004,.1),'hill1',.04)
    # side table + lamp
    box((.36,W-.42,.56),(.46,.4,.035),'wood',.01); box((.36,W-.42,.25),(.42,.36,.03),'wood',.01)
    for sx in (-1,1):
        for sy in (-1,1): cyl((.36+sx*.19,W-.42+sy*.16,0),(.36+sx*.19,W-.42+sy*.16,.55),.017,'wood')
    cyl((.33,W-.38,.58),(.33,W-.38,.6),.075,'navy'); ball((.33,W-.38,.68),.075,'navy',(1,1,1.1)); cyl((.33,W-.38,.74),(.33,W-.38,.84),.01,'chrome'); cyl((.33,W-.38,.83),(.33,W-.38,1.05),.15,'shade',.105)
    cyl((.5,W-.52,.577),(.5,W-.52,.67),.034,'white',.038); 
    # plant
    px,py=-2.12,1.35; cyl((px,py,0),(px,py,.34),.13,'pot',.17); 
    for i in range(22):
        a=i*2.4; el=.6+.9*((i*7)%10)/10; d=(math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)); leaf((px+.03*math.cos(a),py+.03*math.sin(a),.3+.25*((i*3)%7)/7),d,.55+.25*((i*5)%6)/6,.075,'leaf' if i%2 else 'leaf2',.45)
    sub((1.28,.98,0),0); prod.bed(True); sub((-.5,-.22,0),-34); prod.wheelchair(False)
    # lights
    s=bpy.data.lights.new('sun','SUN'); s.energy=5.5; s.angle=.02; s.color=(1,.93,.82); so=bpy.data.objects.new('sun',s); bpy.context.scene.collection.objects.link(so); so.rotation_euler=V((.42,-1.0,-.72)).to_track_quat('-Z','Y').to_euler()
    area((-.85,W-.25,1.5),(-.3,-1,.4),1.7,55,(.86,.93,1),sy=1.5); area((-1.2,-3.6,2.7),(0,.6,.6),2.6,150,(1,.97,.94)); area((0,.2,2.95),(0,.2,0),3,70)
def door():
    lib.reset(); sub((0,0,0),0); mat('card','#b3936f',.8,0,('noise',90,.2)); mat('tape','#cdb491',.35)
    mat('stucco','#e3d3c8',.95,0,('noise',60,1)); mat('door','#1b3f7a',.35,coat=.5); mat('trim','#f2f4f6',.4); mat('conc','#cfc6bd',.9,0,('noise',40,.5)); mat('mat_','#8c6a48',1,0,('noise',300,1)); mat('leaf','#5d9a78',.5); mat('leaf2','#7db592',.5); mat('pot','#c9252b',.35,coat=.4); emit('glow','#ffe2b0',4)
    box((0,0,-.05),(9,8,.1),'conc',.001); box((0,.55,.07),(2.6,1.6,.14),'conc',.02); box((-2.6,1.4,1.7),(4.05,.2,3.6),'stucco',.001); box((2.6,1.4,1.7),(4.05,.2,3.6),'stucco',.001); box((0,1.4,2.9),(1.4,.2,1.2),'stucco',.001)
    for s in (-1,1): box((s*.54,1.3,1.24),(.11,.16,2.24),'trim',.01)
    box((0,1.3,2.32),(1.19,.16,.11),'trim',.01); box((0,1.36,1.2),(.98,.06,2.14),'door',.004)
    for z,h in ((.62,.62),(1.62,.96)):
        for x in (-.22,.22): box((x,1.325,z),(.34,.02,h),'door',.012); box((x,1.313,z),(.25,.012,h-.09),'door',.012)
    cyl((.4,1.33,1.1),(.4,1.27,1.1),.028,'chrome'); tube([(.4,1.27,1.1),(.28,1.265,1.1)],.011,'chrome',0); cyl((.4,1.335,1.24),(.4,1.31,1.24),.026,'chrome'); text('24',(0,1.31,2.0),.001,'chrome')
    box((.86,1.24,1.85),(.13,.13,.25),'black',.012); box((.86,1.172,1.85),(.09,.004,.18),'glow',.002)
    box((0,.72,.15),(.86,.5,.022),'mat_',.01)
    def carton(c,s,yaw):
        box(c,s,'card',.008,rot=(0,0,yaw)); box((c[0],c[1],c[2]+s[2]/2+.0006),(s[0]*1.003,.06,.002),'tape',.0005,rot=(0,0,yaw)); R=Matrix.Rotation(yaw,3,'Z')
        p=V(c)+R@V((s[0]/2+.0006,0,s[2]/2-.05)); box(p,(.002,.06,.1),'tape',.0005,rot=(0,0,yaw)); p=V(c)+R@V((-s[0]/2-.0006,0,s[2]/2-.05)); box(p,(.002,.06,.1),'tape',.0005,rot=(0,0,yaw))
        p=V(c)+R@V((-s[0]*.2,-s[1]/2-.0008,.02)); box(p,(s[0]*.32,.002,s[2]*.34),'white',.0005,rot=(0,0,yaw))
    carton((.02,.78,.36),(.62,.42,.4),.09); carton((-.03,.8,.7),(.5,.38,.28),-.12); carton((.5,.42,.28),(.36,.32,.28),.35)
    px,py=-.98,.92; cyl((px,py,.14),(px,py,.5),.15,'pot',.2)
    for i in range(26):
        a=i*2.399; el=.35+1.1*(i/26); leaf((px,py,.48),(math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)),.42+.12*(i%3),.045,'leaf' if i%2 else 'leaf2',.05)
    s=bpy.data.lights.new('sun','SUN'); s.energy=4.2; s.angle=.03; s.color=(1,.93,.84); so=bpy.data.objects.new('sun',s); bpy.context.scene.collection.objects.link(so); so.rotation_euler=V((.75,1.0,-.95)).to_track_quat('-Z','Y').to_euler()
SC={'room':(room,(1.0,1.0),(-1.15,-4.3,1.55),(.22,.6,.82),3.7),'door':(door,(1.25,1),(-.75,-4.2,1.5),(.02,.8,.98),2.9)}
if __name__=='__main__':
    n,res,smp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
    t=time.time(); fn,size,cam,tg,span=SC[n]; fn(); studio(res,smp,size,cam,tg,span,catcher=False); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.5 if n=='room' else .75
    bpy.context.scene.cycles.max_bounces=8; render(f'{out}/{n}.png'); print('DONE',n,time.time()-t)
