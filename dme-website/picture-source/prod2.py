from lib import *; import lib, prod
import bmesh
from prod import pack, folded, bed
class sub:
    """parts made inside share a tilted parent"""
    def __init__(s,loc=(0,0,0),rot=(0,0,0)): s.l,s.r=loc,rot
    def __enter__(s):
        s.old=lib.ROOT; e=bpy.data.objects.new('g',None); bpy.context.scene.collection.objects.link(e); e.parent=s.old; e.location=s.l; e.rotation_euler=s.r; lib.ROOT=e
    def __exit__(s,*a): lib.ROOT=s.old
def liftchair():
    mat('plush','#2b5596',.85,0,('noise',220,.7),sheen=.5); mat('plush2','#24487f',.85,0,('noise',220,.7),sheen=.5)
    for s in (-1,1):
        box((s*.27,.02,.03),(.05,.78,.04),'black',.01); tube([(s*.27,.32,.05),(s*.27,-.05,.27)],.014,'steel',0); tube([(s*.27,-.2,.05),(s*.27,.18,.33)],.014,'steel',0)
    for y in (-.3,.34): box((0,y,.03),(.56,.05,.04),'black',.01)
    cyl((0,.3,.07),(0,-.02,.24),.022,'chrome'); cyl((0,.3,.07),(0,.16,.14),.032,'black')
    with sub((0,-.3,.2),(.2,0,0)):
        box((0,.36,.1),(.6,.62,.16),'plush2',.04); box((0,.3,.24),(.55,.62,.17),'plush',.07,puff=.03)
        box((0,-.015,.06),(.56,.09,.34),'plush',.04,puff=.012)
        for s in (-1,1):
            box((s*.365,.34,.17),(.17,.72,.4),'plush2',.06,puff=.008); box((s*.365,.32,.39),(.2,.74,.11),'plush',.054,puff=.014)
        with sub((0,.62,.28),(-.2,0,0)):
            box((0,.09,.32),(.62,.16,.82),'plush2',.07)
            for i,(z,h) in enumerate(((.08,.24),(.31,.24),(.56,.28))): box((0,-.01,z),(.56,.16,h),'plush',.075,puff=.03)
        box((.475,.2,.27),(.028,.06,.15),'black',.01); box((.4905,.2,.3),(.003,.03,.03),'red',.004); box((.4905,.2,.26),(.003,.03,.03),'lgrey',.004)
        tube([(.475,.2,.2),(.48,.22,.1),(.47,.4,.04),(.4,.55,.06)],.005,'black',.06)
def patientlift():
    mat('sling_','#1f6a5c',.85,0,('noise',260,.6),sheen=.4)
    for s in (-1,1):
        tube([(s*.16,.5,.12),(s*.3,.36,.115),(s*.33,-.56,.115)],.02,'lgrey',.08); caster((s*.33,-.56,.05),.05,.03,top=.04); caster((s*.22,.52,.065),.065,.03,top=.05)
        tube([(s*.05,.5,.98),(s*.16,.6,1.0),(s*.16,.66,.98)],.0125,'lgrey',.04); tube([(s*.16,.6,1.0),(s*.16,.68,.97)],.018,'black',0)
    box((0,.5,.14),(.36,.09,.06),'lgrey',.012); box((0,.5,.72),(.06,.06,1.16),'lgrey',.01); box((0,.5,1.0),(.14,.07,.05),'grey',.01)
    p0,p1=V((0,.5,1.31)),V((0,-.3,1.6)); tube([p0,p1],.024,'lgrey',0); cyl((-.045,.5,1.31),(.045,.5,1.31),.03,'steel')
    a,b=V((0,.44,.72)),V((0,.14,1.42)); cyl(a,b,.012,'chrome'); cyl(a,a.lerp(b,.55),.024,'navy'); tube([a+V((0,-.02,.05)),a+V((0,-.12,.02))],.009,'black',0); cyl(a-V((.035,0,0)),a+V((.035,0,0)),.012,'steel')
    cyl((0,-.3,1.6),(0,-.3,1.47),.011,'chrome'); tube([(-.25,-.3,1.4),(-.2,-.3,1.46),(.2,-.3,1.46),(.25,-.3,1.4)],.0145,'lgrey',.04)
    for s in (-1,1): ring((s*.255,-.3,1.385),(0,1,0),.018,.005,'chrome')
    def f(bm):
        n=36; g=[]
        for j in range(n+1):
            u=-1+2*j/n; row=[]
            for i in range(n+1):
                v=-1+2*i/n; w=.25+.03*u; y=-.3+.27*u+(.04*u*u); z=.72+.34*max(0,u)**2.0+.16*max(0,-u)**2+.13*v*v+.006*math.sin(9*v+5*u)
                row.append(bm.verts.new((w*v*(1-.12*abs(v)),y,z)))
            g.append(row)
        for a,b in zip(g,g[1:]):
            for i in range(n): bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    o=mesh_obj('sl',f,'sling_'); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.008; m=o.modifiers.new('ss','SUBSURF'); m.levels=1; m.render_levels=1
    for s in (-1,1):
        tube([(s*.245,.0,1.17),(s*.255,-.3,1.38)],.007,'navy',0); tube([(s*.19,-.53,1.0),(s*.255,-.3,1.38)],.007,'navy',0); tube([(s*.225,-.28,.85),(s*.255,-.3,1.38)],.007,'navy',0)
def nebulizer():
    box((-.06,.05,.055),(.2,.16,.1),'white',.028); box((-.06,.05,.028),(.206,.166,.05),'navy',.022); box((-.06,.05,.108),(.13,.09,.006),'lgrey',.012)
    for i in range(6): box((-.11+.02*i,-.031,.075),(.008,.006,.034),'grey',.002)
    box((.012,-.031,.078),(.02,.01,.028),'red',.003); cyl((-.13,-.034,.035),(-.13,-.05,.035),.008,'lgrey')
    # clear tube, medicine cup and mouthpiece
    tube([(-.13,-.045,.035),(-.13,-.12,.02),(-.03,-.17,.006),(.08,-.16,.006),(.16,-.11,.01),(.15,-.07,.028)],.0042,'plastic',.05)
    cyl((.15,-.05,.022),(.15,-.05,.034),.012,'padblue',.026); cyl((.15,-.05,.034),(.15,-.05,.078),.027,'padblue',.027); cyl((.15,-.05,.078),(.15,-.05,.09),.03,'navy'); cyl((.15,-.05,.09),(.15,-.05,.12),.015,'plastic',.013)
    cyl((.09,-.05,.128),(.205,-.05,.128),.0145,'plastic'); cyl((.055,-.05,.128),(.092,-.05,.128),.011,'plastic',.0145); cyl((.2,-.05,.128),(.215,-.05,.128),.0165,'navy')
    box((.15,-.05,.008),(.075,.06,.016),'white',.008)
    for i,x in enumerate((.02,.045)): cyl((x,-.09,0),(x,-.09,.034),.0085,'padblue',.0085); cyl((x,-.09,.034),(x,-.09,.044),.004,'plastic',.003)
def cushions():
    mat('gel','#3a8fd0',.18,0,None,coat=.7); mat('cell','#23262c',.42,coat=.2)
    # contoured foam
    def f(bm):
        n=50; g=[]
        for j in range(n+1):
            y=-1+2*j/n; row=[]
            for i in range(n+1):
                x=-1+2*i/n; e=(1-abs(x)**10)*(1-abs(y)**10); z=.085*e**.5+.022*e*(math.cos(x*math.pi*2)*.5*(y<0)*-y*1.4-.6*math.exp(-((y-.35)**2+x*x)*3))
                row.append(bm.verts.new((x*.21,y*.2,max(0,z))))
            g.append(row)
        for a,b in zip(g,g[1:]):
            for i in range(n): bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    o=mesh_obj('foam',f,'vinyl'); o.location=(-.2,-.1,0); o.rotation_euler=(0,0,.12)
    # gel pad
    with sub((.02,.2,0),(0,0,-.05)): box((0,0,.03),(.42,.38,.06),'sheet',.02); box((0,0,.066),(.36,.32,.03),'gel',.014,puff=.006)
    # air cells
    with sub((.27,-.13,0),(0,0,-.16)):
        box((0,0,.008),(.38,.36,.014),'cell',.006)
        for i in range(7):
            for j in range(7): ball((-.155+.0517*i,-.15+.05*j,.045),.0235,'cell',(1,1,1.55))
        cyl((-.19,-.17,.012),(-.225,-.2,.012),.007,'steel')
def trapeze():
    bed(True); tube([(0,1.08,.25),(0,1.08,1.72),(0,.98,1.86),(0,.12,1.94)],.024,'chrome',.16); box((0,1.06,.62),(.12,.05,.08),'grey',.01); box((0,1.06,.36),(.12,.05,.08),'grey',.01)
    cyl((0,.22,1.93),(0,.22,1.9),.03,'black'); 
    for k in range(9): ring((0,.22,1.885-.035*k),(1,0,0) if k%2 else (0,1,0),.014,.0035,'chrome')
    tube([(0,.22,1.57),(-.12,.22,1.38),(.12,.22,1.38)],.0105,'chrome',.02,True); tube([(-.085,.22,1.38),(.085,.22,1.38)],.018,'red',0)
def baby():
    pack((-.13,.09,.14),(.27,.14,.26),'vinylblue','Baby diapers','Newborn to 7T',.12,ts=.03); pack((.16,.1,.05),(.25,.15,.08),'red','','',-.12); R=Matrix.Rotation(-.12,3,'Z')
    text('Baby wipes',V((.16,.1,.048))+R@V((0,-.0965,0)),.026,'white',(math.pi/2,0,-.12)); box((.16,.1,.107),(.13,.085,.014),'white',.03,rot=(0,0,-.12)); box((.16,.1,.116),(.08,.045,.007),'red',.02,rot=(0,0,-.12))
    for i in range(4): folded((-.03+.002*math.sin(i*2),-.19,.013+.0235*i),.16,.1,.022,rot=-.08+.03*math.sin(i*3))
    x,y=.27,-.12; cyl((x,y,0),(x,y,.012),.05,'white')
    for i,(m,R_) in enumerate((('navy',.036),('vinylblue',.031),('red',.026),('amber',.021))): ring((x,y,.026+.0235*i),(0,0,1),R_,.0135,m)
    ball((x,y,.122),.016,'red')
prod.P.update({'liftchair':(liftchair,-34,1.72,.62,1.6),'patientlift':(patientlift,-52,2.1,.79,1.5),'nebulizer':(nebulizer,-8,.52,.05,2.4),'cushions':(cushions,-4,1.02,.03,3.0),'trapeze':(trapeze,-52,2.95,.93,2.2),'baby':(baby,-6,.76,.11,2.3)})

def ribbon(pts,w,m,th=.003,n=14):
    """flat strap through (point, outward normal) pairs"""
    P=[V(p) for p,_ in pts]; N=[V(q).normalized() for _,q in pts]; S=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for k in range(n+(i==len(P)-2)):
            t=k/n; S.append((.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3),N[i].lerp(N[i+1],t).normalized()))
    def f(bm):
        prev=None
        for i,(p,q) in enumerate(S):
            t=(S[min(i+1,len(S)-1)][0]-S[max(i-1,0)][0]).normalized(); s=t.cross(q).normalized()*w/2; r=[bm.verts.new(p-s),bm.verts.new(p+s)]
            if prev: bm.faces.new((prev[0],prev[1],r[1],r[0]))
            prev=r
    o=mesh_obj('ribbon',f,m); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=th; k.offset=1
def armsling():
    mat('form','#c3ccd8',.45,0,None,coat=.15); mat('cloth','#1f427c',.9,0,('noise',420,.6),sheen=.4); mat('strap','#2f5fa6',.85,0,('noise',500,.5))
    z0=.1; cyl((0,0,0),(0,0,.016),.13,'lgrey',b=.006); cyl((0,0,.016),(0,0,z0+.03),.014,'chrome')
    prof=[(0,.0,.0),(.0,.135,.09),(.012,.15,.103),(.1,.146,.1),(.2,.16,.11),(.31,.186,.12),(.39,.2,.115),(.44,.195,.1),(.475,.165,.086),(.5,.115,.073),(.52,.075,.062),(.545,.058,.056),(.6,.055,.055),(.615,.05,.05),(.618,0,0)]
    def body(bm):
        n=64; prev=None
        for z,a,b in prof:
            r=[bm.verts.new((a*math.copysign(abs(math.cos(t))**.86,math.cos(t)),b*math.copysign(abs(math.sin(t))**.86,math.sin(t)),z0+z)) for t in (2*math.pi*i/n for i in range(n))]
            if prev:
                for i in range(n): bm.faces.new((prev[i],prev[(i+1)%n],r[(i+1)%n],r[i]))
            prev=r
        bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
    o=mesh_obj('body',body,'form'); m=o.modifiers.new('ss','SUBSURF'); m.levels=2; m.render_levels=2
    sh,el,wr=V((.186,-.004,z0+.4)),V((.232,-.03,z0+.165)),V((.0,-.165,z0+.2))
    ball(sh,.054,'form',(1,1,1.1)); tube([sh,el,wr],.04,'form',.055); ball(wr+V((-.03,-.006,.004)),.04,'form',(1.45,.62,.9))
    d=(wr-el).normalized(); up=V((0,0,1)); up=(up-d*up.dot(d)).normalized(); side=d.cross(up).normalized(); a0=el-d*.062; L=(wr-el).length+.045
    edge=[[],[]]
    def pouch(bm):
        nu,nv=40,28; prev=None
        for i in range(nu+1):
            u=i/nu; k=min(1,u/.2); c=max(.02,math.sqrt(max(0,1-(1-k)**2))); p=a0+d*L*u; row=[]
            for j in range(nv+1):
                t=math.radians(-28+236*j/nv); x=math.cos(t)*.056*c; y=-math.sin(t)*.058*c
                if y>0: y=y*2.5
                row.append(bm.verts.new(p+side*x+up*(y+.003*math.sin(11*u+3*t))))
            edge[0].append(row[0].co.copy()); edge[1].append(row[-1].co.copy())
            if prev:
                for j in range(nv): bm.faces.new((prev[j],prev[j+1],row[j+1],row[j]))
            prev=row
    o=mesh_obj('pouch',pouch,'cloth'); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.004; m=o.modifiers.new('ss','SUBSURF'); m.levels=1; m.render_levels=1
    for e in edge: tube(e[3:],.0042,'strap',0)
    Z=lambda x,y,z:(x,y,z0+z)
    ribbon([(Z(.03,-.205,.235),(0,-1,.1)),(Z(.012,-.17,.31),(0,-1,.25)),(Z(-.02,-.135,.395),(0,-1,.25)),(Z(-.058,-.1,.466),(-.1,-1,.6)),(Z(-.088,-.045,.515),(-.3,-.5,1)),(Z(-.09,.02,.525),(-.3,.2,1)),(Z(-.06,.085,.485),(0,1,.5)),(Z(.03,.13,.4),(0,1,.2)),(Z(.16,.125,.28),(.2,1,0)),(Z(.27,.03,.2),(1,.4,0))],.036,'strap')
    box(Z(.021,-.189,.272),(.05,.008,.026),'black',.004,rot=(-.42,0,.0))
prod.P['armsling']=(armsling,14,.86,.36,1.3)
