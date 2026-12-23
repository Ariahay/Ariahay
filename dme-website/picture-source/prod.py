from lib import *
def wheelchair(transport=False,wide=1):
    hw=.225*wide; fr='alu' if transport else 'navy'
    def side(s):
        x=s*hw
        tube([(x,.215,.2),(x,.215,.86),(x,.215,.93),(x,.33,.93)],.0125,fr,.05); tube([(x,.255,.93),(x,.345,.93)],.0185,'black',0)
        tube([(x,.215,.2),(x,-.2,.2),(x,-.2,.5),(x,.215,.5)],.0125,fr,.05)
        tube([(x,.215,.73),(x,-.14,.73),(x,-.17,.5)],.0115,fr,.06)
        box((x,.0,.752),(.052,.3,.03),'black',.012)
        box((x,.02,.615),(.006,.32,.2),'vinyl' if not transport else 'lgrey',.02)
        R=.3 if not transport else .15
        c=V((s*(hw+.055),.17,R)) if not transport else V((s*(hw+.04),.2,R))
        ring(c,(1,0,0),R-.014,.0165 if not transport else .018,'rubber'); ring(c,(1,0,0),R-.034,.0085,'alu',1.3)
        if not transport:
            ring(c+V((s*.034,0,0)),(1,0,0),R-.05,.0088,'chrome')
            for k in range(6):
                a=k*math.pi/3; cyl(c+V((0,math.cos(a)*(R-.045),math.sin(a)*(R-.045))),c+V((s*.034,math.cos(a)*(R-.05),math.sin(a)*(R-.05))),.004,'alu')
            for k in range(28):
                a=2*math.pi*k/28; b=a+(.5 if k%2 else -.5); hx=s*(.02 if k%4<2 else -.02)
                cyl(c+V((hx,.022*math.cos(b),.022*math.sin(b))),c+V((0,(R-.036)*math.cos(a),(R-.036)*math.sin(a))),.0013,'chrome',seg=6)
            cyl(c-V((.032,0,0)),c+V((.032,0,0)),.025,'alu'); ball(c+V((s*.034,0,0)),.014,'red')
        else:
            for k in range(5):
                a=2*math.pi*k/5; tube([c,c+V((0,(R-.03)*math.cos(a),(R-.03)*math.sin(a)))],.011,'black',0)
            cyl(c-V((.022,0,0)),c+V((.022,0,0)),.028,'black'); cyl(c+V((-s*.02,0,0)),(x,.2,R),.012,'steel')
        cyl((x,.17,.3),(c.x,.17,.3),.013,'steel') if not transport else None
        caster((s*(hw+.012),-.2,.1),.1 if not transport else .09,.032,top=.12)
        tube([(x*.98,-.2,.44),(x*.96,-.31,.42),(x*.9,-.43,.12)],.011,fr,.07)
        box((x*.55,-.47,.105),(.17,.14,.012),'black',.02,rot=(.12,0,0)); tube([(x*.9,-.43,.12),(x*.9,-.44,.1),(x*.7,-.45,.1)],.009,fr,.01)
        # brake
        tube([(x+s*.02,-.05,.5),(x+s*.035,-.09,.6)],.006,'steel',0); ball((x+s*.035,-.09,.61),.014,'black')
    mirror(side)
    tube([(-hw,.0,.21),(hw,.0,.49)],.0105,'steel',0); tube([(hw,.015,.21),(-hw,.015,.49)],.0105,'steel',0)
    box((0,.005,.53),(2*hw-.01,.42,.055),'vinyl',.024,puff=.012)
    box((0,.205,.74),(2*hw-.005,.028,.36),'vinyl',.012,rot=(-.03,0,0),puff=.01)
def powerchair():
    box((0,.02,.235),(.36,.56,.16),'black',.05); box((0,.02,.3),(.385,.5,.1),'red',.045); box((0,-.2,.27),(.28,.12,.1),'red',.04)
    box((0,.22,.33),(.3,.02,.05),'grey',.008,rot=(0,0,0))
    def s_(s):
        c=V((s*.255,.0,.165)); ring(c,(1,0,0),.128,.038,'rubber',1.05); cyl(c-V((.03,0,0)),c+V((.03,0,0)),.095,'grey'); cyl(c-V((.036,0,0)),c+V((.036,0,0)),.075,'alu')
        for k in range(5):
            a=2*math.pi*k/5; cyl(c+V((s*.02,.05*math.cos(a),.05*math.sin(a))),c+V((s*.0385,.05*math.cos(a),.05*math.sin(a))),.0165,'black')
        cyl(c,c+V((s*.045,0,0)),.018,'steel')
        for y in (-.33,.33): caster((s*.19,y,.075),.075,.035,top=.06)
        tube([(s*.19,-.31,.2),(s*.17,-.12,.22)],.017,'black',0); tube([(s*.19,.35,.2),(s*.17,.15,.22)],.017,'black',0)
        tube([(s*.27,.2,.55),(s*.27,.2,.74),(s*.27,-.16,.74)],.013,'black',.05); box((s*.27,.0,.765),(.07,.34,.045),'vinyl',.02)
        tube([(s*.2,.18,.55),(s*.27,.2,.55)],.013,'black',0)
        ball((s*.13,-.262,.27),.018,'plastic',(1,.5,1))
    mirror(s_)
    box((.27,-.2,.785),(.065,.13,.045),'black',.018); cyl((.27,-.215,.8),(.27,-.22,.845),.006,'steel'); ball((.27,-.222,.86),.019,'black'); 
    for i,m in enumerate(('green','green','amber')): box((.255+i*.015,-.165,.809),(.01,.008,.004),m,.002)
    cyl((0,.03,.33),(0,.03,.46),.045,'steel'); box((0,.02,.465),(.4,.4,.03),'black',.01)
    box((0,-.01,.53),(.48,.48,.12),'vinyl',.05,puff=.02); box((0,.245,.8),(.46,.11,.56),'vinyl',.05,rot=(-.14,0,0),puff=.022); box((0,.315,1.16),(.25,.09,.15),'vinyl',.04,rot=(-.14,0,0),puff=.01)
    for s in (-1,1): cyl((s*.05,.3,1.02),(s*.05,.322,1.16),.008,'chrome')
    for z in (.68,.86): box((0,.185-(z-.8)*.02+(z-.68)*.14,z),(.36,.006,.004),'black',.002)
    tube([(0,-.2,.45),(0,-.34,.3),(0,-.38,.13)],.02,'black',.05); box((0,-.44,.115),(.34,.2,.018),'black',.03,rot=(.06,0,0))
def scooter():
    box((0,-.08,.155),(.42,.74,.05),'black',.03); box((0,-.1,.183),(.34,.42,.01),'grey',.02)
    box((0,.36,.27),(.44,.44,.2),'red',.075); box((0,.36,.18),(.36,.4,.1),'black',.03); box((0,-.5,.27),(.32,.24,.16),'red',.07,rot=(.35,0,0))
    def s_(s):
        for y,R in ((.4,.13),(-.52,.12)):
            c=V((s*.25,y,R)); ring(c,(1,0,0),R-.03,.032,'rubber',1.2); cyl(c-V((.034,0,0)),c+V((.034,0,0)),R-.045,'alu')
            for k in range(5):
                a=2*math.pi*k/5; cyl(c+V((s*.02,.045*math.cos(a),.045*math.sin(a))),c+V((s*.037,.045*math.cos(a),.045*math.sin(a))),.014,'black')
            cyl(c,c+V((s*.042,0,0)),.016,'steel')
            cyl((0,y,R),(s*.25,y,R),.016,'black')
        # handlebar
        tube([(0,-.36,.93),(s*.12,-.36,.94),(s*.2,-.3,.95),(s*.27,-.24,.93)],.012,'black',.05); tube([(s*.21,-.29,.95),(s*.275,-.235,.93)],.0185,'grey',0)
        tube([(s*.12,.4,.6),(s*.27,.4,.6),(s*.27,.4,.74),(s*.27,.12,.74)],.013,'black',.04); box((s*.27,.2,.762),(.06,.28,.035),'vinyl',.016)
        box((s*.17,.585,.3),(.05,.012,.04),'amber',.008)
    mirror(s_)
    tube([(0,-.52,.3),(0,-.47,.45),(0,-.37,.9)],.026,'black',.08); box((0,-.375,.93),(.17,.13,.075),'black',.03,rot=(.5,0,0)); cyl((0,-.36,.955),(0,-.335,.985),.024,'grey')
    ball((0,-.625,.3),.045,'chrome',(1,.5,1)); ball((0,-.64,.3),.036,'plastic',(1,.5,1))
    # basket
    for z in (.62,.7,.78): tube([(-.16,-.72,z),(.16,-.72,z),(.17,-.5,z),(-.17,-.5,z)],.0028 if z<.78 else .005,'black',.03,True)
    for i in range(11):
        x=-.15+.03*i; tube([(x,-.72,.78),(x,-.715,.6),(x,-.505,.6),(x,-.5,.78)],.0024,'black',.02)
    for i in range(6):
        for s in (-1,1): tube([(s*.165,-.7+.035*i,.78),(s*.155,-.7+.035*i,.6),(0,-.7+.035*i,.6)],.0024,'black',.01)
    tube([(0,-.49,.68),(0,-.42,.68)],.014,'black',0)
    cyl((0,.33,.36),(0,.33,.52),.035,'steel'); box((0,.3,.575),(.46,.44,.1),'vinyl',.045,puff=.018); box((0,.52,.83),(.44,.1,.46),'vinyl',.045,rot=(-.13,0,0),puff=.02)
    box((0,.5,.54),(.3,.1,.03),'black',.01); tube([(0,.45,.53),(0,.56,.6)],.018,'black',0)
def walker(wheels=True):
    def s_(s):
        tube([(s*.29,-.24,.12 if wheels else .02),(s*.245,-.17,.86),(s*.25,.12,.86),(s*.29,.23,.02)],.0135,'alu',.07)
        tube([(s*.249,-.06,.86),(s*.251,.09,.86)],.02,'black',0)
        tube([(s*.272,-.215,.42),(s*.275,.18,.42)],.0115,'alu',0); 
        ball((s*.29,.232,.03),.021,'tip',(1,1,1.5)); cyl((s*.29,.232,0),(s*.289,.228,.05),.022,'tip')
        if wheels:
            c=V((s*.315,-.25,.065)); ring(c,(1,0,0),.05,.0165,'lgrey',1); cyl(c-V((.014,0,0)),c+V((.014,0,0)),.042,'black'); cyl((s*.29,-.244,.065),(s*.335,-.25,.065),.008,'steel'); box((s*.293,-.243,.1),(.012,.028,.09),'steel',.004)
        for z in (.2,.225,.25,.275): ball((s*(.29+.012-(z)*.05),.228-(z)*.13,z),.004,'black')
        box((s*.2,-.185,.68),(.03,.04,.045),'red',.01)
    mirror(s_)
    tube([(-.255,-.187,.68),(.255,-.187,.68)],.0125,'alu',0); tube([(-.268,-.209,.45),(.268,-.209,.45)],.0125,'alu',0)
    box((0,-.187,.68),(.09,.035,.05),'red',.012)
def rollator():
    def s_(s):
        tube([(s*.235,-.33,.2),(s*.225,-.12,.56),(s*.23,.12,.88),(s*.23,.26,.93)],.0145,'red',.08); tube([(s*.23,.17,.905),(s*.23,.29,.935)],.02,'black',.0)
        tube([(s*.225,-.1,.585),(s*.235,.3,.2)],.0135,'red',0); tube([(s*.23,-.23,.37),(s*.232,.2,.31)],.009,'steel',0)
        tube([(s*.23,.13,.87),(s*.24,.2,.86),(s*.24,.29,.89)],.0055,'black',.02)
        tube([(s*.235,.13,.86),(s*.262,.05,.66),(s*.25,.24,.32),(s*.24,.3,.22)],.0025,'black',.06)
        for y in (-.36,.31):
            c=V((s*.245,y,.1)); caster(c,.1,.034,top=.05,hub='grey')
            for k in range(5):
                a=2*math.pi*k/5; box(c+V((s*.0155,.045*math.cos(a),.045*math.sin(a))),(.004,.04,.012),'black',.003,rot=(a,0,0))
    mirror(s_)
    box((0,.02,.56),(.41,.27,.045),'vinyl',.02,puff=.008); tube([(-.225,-.12,.56),(.225,-.12,.56)],.012,'red',0); tube([(-.225,.12,.54),(.225,.12,.54)],.01,'steel',0)
    tube([(-.225,.0,.76),(-.2,-.18,.8),(.2,-.18,.8),(.225,.0,.76)],.0125,'steel',.1); tube([(-.165,-.18,.8),(.165,-.18,.8)],.026,'black',0)
    # bag
    box((0,.0,.42),(.36,.22,.18),'vinyl',.03,puff=.012); box((0,-.118,.44),(.3,.006,.012),'steel',.002)
    tube([(-.2,-.24,.36),(.2,-.24,.36)],.009,'steel',0)
def cane():
    x=-.13; tube([(x,-.06,.86),(x,-.05,.935),(x,.05,.935),(x,.06,.86),(x,.062,.02)] ,.0115,'navy',.05); tube([(x,-.062,.84),(x,-.055,.935),(x,.035,.937)],.0165,'black',.05); cyl((x,.062,0),(x,.062,.05),.0185,'tip',.0145)
    cyl((x,.062,.36),(x,.062,.39),.0155,'black')
    x=.13; tube([(x,-.07,.875),(x,-.02,.9),(x,.0,.8),(x,.0,.12)],.0125,'chrome',.03); tube([(x,-.1,.885),(x,.03,.905)],.019,'black',.03); cyl((x,0,.44),(x,0,.475),.0165,'black')
    cyl((x,0,.1),(x,0,.15),.019,'black')
    for a in (.7,2.44,3.84,5.58):
        d=V((math.cos(a)*.1,math.sin(a)*.085,0)); tube([(x,0,.12),V((x,0,.115))+d*.6,V((x,0,.02))+d],.0085,'black',.03); cyl(V((x,0,0))+d,V((x,0,.035))+d,.0155,'tip',.012)
def bed(scene=False):
    # head at +y
    box((0,1.02,.55),(.95,.045,.72),'wood',.03); box((0,-1.02,.47),(.95,.045,.54),'wood',.03); box((0,.99,.6),(.8,.02,.46),'wood',.015); box((0,-1.05,.5),(.78,.02,.34),'wood',.015)
    def s_(s):
        for y in (.92,-.92): caster((s*.38,y,.06),.06,.028,top=.12)
        box((s*.4,0,.28),(.035,1.95,.05),'lgrey',.008)
        # rails
        tube([(s*.51,.62,.42),(s*.51,.62,.84),(s*.51,-.22,.84),(s*.51,-.22,.42)],.0135,'chrome',.07)
        for z in (.7,.56): tube([(s*.51,.62,z),(s*.51,-.22,z)],.0085,'chrome',0)
        for y in (.34,.06): tube([(s*.51,y,.84),(s*.51,y,.42)],.0085,'chrome',0)
        tube([(s*.4,.45,.38),(s*.51,.45,.42)],.012,'steel',0); tube([(s*.4,-.05,.38),(s*.51,-.05,.42)],.012,'steel',0)
    mirror(s_)
    a=.62; h=.72
    # deck
    box((0,-.36,.36),(.86,1.2,.03),'lgrey',.008); box((0,.24+h/2*math.cos(a),.36+h/2*math.sin(a)),(.86,h,.03),'lgrey',.008,rot=(a,0,0))
    # mattress as swept profile
    import bmesh
    def f(bm):
        prof=[]; n=40; w=.43
        path=[(-.97,.46),(-.6,.46),(.1,.46)]+[(.24+t*h*math.cos(a)-.05,.46+t*h*math.sin(a)) for t in (.12,.4,.7,1.0)]
        pts=fillet([V((0,p[0],p[1])) for p in path],.25,6)
        rows=[]
        for i,p in enumerate(pts):
            t=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized(); nn=V((0,-t.z,t.y)); row=[]
            for (sx,sz) in [(-1,-.075),(-1,.05),(-.95,.075),(0,.08),(.95,.075),(1,.05),(1,-.075)]: row.append(bm.verts.new(p+V((sx*w,0,0))+nn*sz))
            rows.append(row)
        for r1,r2 in zip(rows,rows[1:]):
            for j in range(7): bm.faces.new((r1[j],r1[(j+1)%7],r2[(j+1)%7],r2[j]))
        bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    o=mesh_obj('matt',f,'sheet'); bv=o.modifiers.new('b','BEVEL'); bv.width=.02; bv.segments=4; bv.angle_limit=.8; ss=o.modifiers.new('s','SUBSURF'); ss.levels=1; ss.render_levels=2
    # pillow
    box((0,.24+.56*math.cos(a)-.1,.46+.56*math.sin(a)+.13),(.62,.4,.09),'soft',.045,rot=(a,0,0),puff=.05)
    # blanket: draped cloth-ish strip
    def bl(bm):
        import random; random.seed(3); nx,ny=60,50; g=[]
        for j in range(ny+1):
            y=-.985+ j/ny*1.05; row=[]
            for i in range(nx+1):
                u=-1+2*i/nx; X=u*.66
                if abs(X)<.44: x=X; z=.552+.006*math.sin(9*y+4*X)+.004*math.sin(23*X+7*y)
                else:
                    e=abs(X)-.44; x=math.copysign(.44+.022*min(1,e*12)+.012*math.sin(y*26)*min(1,e*6),X); z=.552-e-.012*(1-min(1,e*12))
                if y>-.02: z+=.018*math.sin(max(0,min(1,(y+.02)/.085))*math.pi)
                row.append(bm.verts.new((x,y,z)))
            g.append(row)
        for j in range(ny):
            for i in range(nx): bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
    o=mesh_obj('bl',bl,'blanket'); s=o.modifiers.new('so','SOLIDIFY'); s.thickness=.014; s.offset=1; ss=o.modifiers.new('s','SUBSURF'); ss.levels=1; ss.render_levels=1
    box((.32,-1.085,.52),(.09,.02,.16),'white',.01) if not scene else None
def airmattress():
    n=15
    for i in range(n):
        y=-.78+i*.112; o=cyl((-.42,y,.075),(.42,y,.075),.062,'vinylblue',b=.045); o.scale=(1,1,1)
    box((0,.0,.025),(.86,1.72,.03),'vinyl',.012)
    for s in (-1,1): box((s*.425,.0,.06),(.03,1.7,.05),'vinyl',.014)
    box((.18,-1.08,.13),(.3,.13,.2),'white',.035); box((.18,-1.147,.14),(.24,.006,.13),'lgrey',.012); cyl((.12,-1.15,.14),(.12,-1.168,.14),.032,'navy'); box((.12,-1.17,.155),(.005,.004,.024),'white',.001)
    for i,m in enumerate(('green','amber')): box((.225,-1.152,.17-.03*i),(.022,.006,.011),m,.003)
    box((.225,-1.152,.105),(.045,.008,.02),'red',.004)
    for dx in (0,.03): tube([(.33+dx*0,-1.07+dx,.09),(.46,-1.05+dx,.05),(.5,-.92+dx,.03),(.42,-.84+dx,.05)],.0085,'plastic',.08)
def legs4(xs,yf,yb,z,splay=.03,m='alu',arms=False,foot=.025):
    for sx in (-1,1):
        for y in (yf,yb):
            sy=-1 if y==yf else 1; top=V((sx*xs,y,z)); bot=V((sx*(xs+splay),y+sy*splay,.02)); tube([top,bot],.0135,m,0); cyl(bot-V((0,0,.02)),bot+V((0,0,.035)),foot,'tip',.0175)
            mid=top.lerp(bot,.55); cyl(mid,top.lerp(bot,.5),.0165,'grey')
            for k in range(4): ball(top.lerp(bot,.62+.06*k)+V((sx*.0125,0,0)),.004,'black')
def plate(c,w,d,t,m='plastic',holes=(),r=.06,bend=0,rot=(0,0,0),grip=None):
    """rounded plate with drilled holes using a 2D filled curve"""
    cu=bpy.data.curves.new('p','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=t/2-.006; cu.bevel_depth=.006; cu.bevel_resolution=4
    def spl(pts):
        s=cu.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=True
        for i,p in enumerate(pts): s.points[i].co=(p[0],p[1],0,1)
    out=[]
    for cx,cy,a0 in ((w/2-r,d/2-r,0),(-w/2+r,d/2-r,90),(-w/2+r,-d/2+r,180),(w/2-r,-d/2+r,270)):
        for k in range(13): a=math.radians(a0+k*7.5); out.append((cx+(r-.006)*math.cos(a),cy+(r-.006)*math.sin(a)))
    spl(out)
    for h in holes:
        if len(h)==3: spl([(h[0]+h[2]*math.cos(2*math.pi*k/24),h[1]+h[2]*math.sin(2*math.pi*k/24)) for k in range(24)])
        else:
            hx,hy,hw,hh=h; rr=min(hw,hh)/2; p=[]
            for cx,cy,a0 in ((hw/2-rr,hh/2-rr,0),(-hw/2+rr,hh/2-rr,90),(-hw/2+rr,-hh/2+rr,180),(hw/2-rr,-hh/2+rr,270)):
                for k in range(9): a=math.radians(a0+k*11.25); p.append((hx+cx+rr*math.cos(a),hy+cy+rr*math.sin(a)))
            spl(p)
    o=link(bpy.data.objects.new('plate',cu),m); o.location=c; o.rotation_euler=rot; return o
def showerchair():
    H=[(x*.05,y*.05-.02,.0085) for x in range(-3,4) for y in range(-2,4) if abs(x)+abs(y)<6]
    plate((0,0,.45),.5,.4,.034,'plastic',H+[(-.215,0,.03,.12),(.215,0,.03,.12)],.11); legs4(.19,-.14,.14,.44,.045)
    tube([(-.19,-.14,.41),(.19,.14,.41)],.011,'alu',0); tube([(.19,-.14,.41),(-.19,.14,.41)],.011,'alu',0)
    for s in (-1,1): tube([(s*.15,.12,.43),(s*.15,.21,.45),(s*.15,.24,.66)],.0125,'alu',.05)
    plate((0,.238,.7),.44,.2,.028,'plastic',[(0,.055,.16,.032)]+[(x*.05,-.03,.0085) for x in range(-3,4)],.07,rot=(math.pi/2-.1,0,0))
    for s in (-1,1): tube([(s*.235,.13,.43),(s*.255,.13,.64),(s*.255,-.1,.64),(s*.235,-.12,.43)],.0125,'alu',.06); 
    for s in (-1,1): tube([(s*.254,.08,.64),(s*.254,-.07,.64)],.0195,'navy',0)
def tubbench():
    H=[(x*.055,y*.055,.0085) for x in range(-5,6) for y in range(-2,3)]
    plate((-.17,0,.48),.36,.42,.034,'plastic',[h for h in [(x*.05,y*.05,.0085) for x in range(-2,3) for y in range(-3,4)]],.07); plate((.2,0,.48),.36,.42,.034,'plastic',[(x*.05,y*.05,.0085) for x in range(-2,3) for y in range(-3,4)],.07)
    for sx,x in ((-1,-.31),(1,.34)):
        for sy,y in ((-1,-.15),(1,.15)):
            b=V((x+sx*.03,y+sy*.04,.02)); tube([(x,y,.47),b],.0135,'alu',0); cyl(b-V((0,0,.02)),b+V((0,0,.03)),.034,'tip',.0175); cyl(V((x,y,.47)).lerp(b,.5),V((x,y,.47)).lerp(b,.45),.0168,'grey')
    for y in (-.15,.15): tube([(-.32,y,.45),(.35,y,.45)],.0125,'alu',0); tube([(-.325,y*1.1,.2),(.355,y*1.1,.2)],.0095,'alu',0)
    for x in (-.02,.3): tube([(x,.16,.45),(x,.215,.47),(x,.24,.74)],.0125,'alu',.05)
    plate((.14,.24,.76),.46,.2,.028,'plastic',[(0,.055,.16,.032)]+[(x*.05,-.03,.0085) for x in range(-3,4)],.07,rot=(math.pi/2-.08,0,0))
    tube([(-.345,.1,.44),(-.365,.1,.68),(-.365,-.1,.68),(-.345,-.1,.44)],.0125,'alu',.06); tube([(-.365,.06,.68),(-.365,-.06,.68)],.0195,'navy',0)
def seatring(c,W=.38,D=.42,t=.035,m='plastic',ow=.2,od=.26,open_=False):
    return plate(c,W,D,t,m,[(0,0,ow,od)],.16)
def commode():
    for s in (-1,1):
        tube([(s*.27,-.22,.02),(s*.26,-.2,.67),(s*.26,.2,.67),(s*.27,.22,.02)],.0135,'navy',.06); box((s*.26,-.01,.688),(.05,.26,.026),'black',.011)
        for y in (-.22,.22): cyl((s*.27,y,0),(s*.269,y*.99,.05),.024,'tip',.018); cyl((s*.268,y*.985,.2),(s*.2675,y*.98,.225),.0165,'grey')
        tube([(s*.264,-.212,.4),(s*.264,.212,.4)],.0115,'navy',0); tube([(s*.24,.205,.44),(s*.24,.215,.7)],.0125,'navy',0)
    tube([(-.24,.215,.62),(-.24,.215,.87),(.24,.215,.87),(.24,.215,.62)],.0125,'navy',.06); box((0,.2,.76),(.4,.018,.13),'plastic',.008,puff=.004)
    for y in (-.19,.19): tube([(-.264,y,.42),(.264,y,.42)],.0115,'navy',0)
    seatring((0,-.01,.465),.4,.42); 
    o=plate((0,.185,.63),.38,.36,.02,'plastic',(),.16,rot=(math.pi/2-.12,0,0))
    cyl((0,-.01,.17),(0,-.01,.445),.115,'lgrey',.14); tube([(-.14,-.05,.4),(-.12,-.17,.36),(.12,-.17,.36),(.14,-.05,.4)],.004,'steel',.05)
def raisedseat():
    # toilet
    import bmesh
    def bowl(bm):
        n=64; rows=[]
        for z,w,d,cy in ((0,.115,.2,.06),(.03,.112,.195,.06),(.1,.098,.17,.07),(.18,.108,.175,.05),(.26,.145,.2,.01),(.33,.176,.225,-.03),(.38,.188,.235,-.045),(.405,.19,.237,-.045)):
            rows.append([bm.verts.new((w*math.cos(2*math.pi*i/n),cy+d*math.sin(2*math.pi*i/n),z)) for i in range(n)])
        for a,b in zip(rows,rows[1:]):
            for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    o=mesh_obj('bowl',bowl,'plastic'); ss=o.modifiers.new('s','SUBSURF'); ss.levels=2; ss.render_levels=2; box((0,.27,.3),(.24,.16,.2),'plastic',.05); box((0,.33,.55),(.42,.19,.36),'plastic',.035); box((0,.33,.745),(.445,.215,.035),'plastic',.014); cyl((.0,.33,.76),(0,.33,.77),.022,'chrome')
    seatring((0,-.04,.42),.38,.46,.025); plate((0,-.04,.49),.42,.47,.115,'white',[(0,0,.2,.27)],.17)
    for s in (-1,1):
        tube([(s*.2,-.18,.47),(s*.285,-.18,.5),(s*.285,-.18,.72),(s*.285,.1,.72),(s*.285,.1,.5),(s*.2,.1,.47)],.0125,'alu',.05); tube([(s*.285,-.14,.72),(s*.285,.06,.72)],.0195,'navy',0)
    cyl((0,-.285,.475),(0,-.31,.475),.03,'navy')
def pack(c,s,band='navy',t1='Adult briefs',t2='Large',rot=0,m='film',ts=.032):
    o=box(c,s,m,.03,rot=(0,0,rot),puff=.016); R=Matrix.Rotation(rot,3,'Z')
    def at(x,z,d=0): return V(c)+R@V((x,-s[1]/2-.0175-d,z))
    box(at(0,-s[2]*.02),(s[0]*.84,.004,s[2]*.5),band,.012,rot=(0,0,rot)); text(t1,at(0,s[2]*.08,.003),ts,'white',(math.pi/2,0,rot)); text(t2,at(0,-s[2]*.1,.003),ts*.75,'white',(math.pi/2,0,rot))
    return o
def folded(c,w,d,h,m='soft',rot=0,stripe=True):
    o=box(c,(w,d,h),m,h*.45,rot=(0,0,rot),puff=.004)
    R=Matrix.Rotation(rot,3,'Z')
    if stripe: box(V(c)+R@V((0,-d/2-.001,0)),(w*.9,.004,.002),'padblue',.001,rot=(0,0,rot))
def briefs():
    pack((-.13,.1,.17),(.3,.16,.32),'navy','Adult briefs','Size large',.12); pack((.17,.12,.14),(.24,.14,.26),'red','Pull-ups','Size medium',-.14,ts=.03)
    for i in range(4): folded((.05+.003*math.sin(i*2.1),-.2,.015+.0265*i),.23,.13,.025,rot=-.1+.02*math.sin(i*3))
def underpads():
    for i in range(7): folded((-.16+.003*math.sin(i*2),.1,.014+.0255*i),.3,.26,.024,'soft' if i%2==0 else 'padblue',rot=.08)
    # unrolled pad with quilting
    import bmesh
    def f(bm):
        nx,ny=70,70; g=[]
        for j in range(ny+1):
            row=[]
            for i in range(nx+1):
                x=-.27+.54*i/nx; y=-.2+.4*j/ny; e=min(i,nx-i,j,ny-j)
                q=abs(math.sin(x*48+y*48))*abs(math.sin(x*48-y*48)); z=.004+(.009*q**.5 if e>5 else 0)+.05*max(0,(j/ny-.86)/.14)**2
                row.append(bm.verts.new((x,y,z)))
            g.append(row)
        for j in range(ny):
            for i in range(nx): bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
    o=mesh_obj('pad',f,'soft'); o.location=(.16,-.17,.0); o.rotation_euler=(0,0,-.22)
    o=box((.16,-.17,.002),(.585,.445,.003),'padblue',.001,rot=(0,0,-.22))
    pack((.24,.2,.13),(.26,.13,.24),'navy','Bed pads','30 x 36 in',-.12,ts=.03)
def skincare():
    # gloves box
    box((-.17,.1,.07),(.25,.13,.14),'white',.006,rot=(0,0,.15)); 
    R=Matrix.Rotation(.15,3,'Z'); at=lambda x,y,z:V((-.17,.1,.07))+R@V((x,y,z))
    box(at(0,-.0655,0),(.24,.003,.075),'navy',.002,rot=(0,0,.15)); text('Gloves',at(0,-.068,.008),.034,'white',(math.pi/2,0,.15)); text('Powder-free, medium',at(0,-.068,-.02),.014,'white',(math.pi/2,0,.15))
    box(at(0,0,.071),(.13,.05,.002),'navy',.02,rot=(0,0,.15)); g=ball(at(0,0,.078),.035,'padblue',(1.6,.5,.95)); tx=bpy.data.textures.new('n','CLOUDS'); tx.noise_scale=.02; dm=g.modifiers.new('d','DISPLACE'); dm.texture=tx; dm.strength=.035
    # wipes
    pack((.15,.12,.055),(.28,.17,.09),'red','','',-.12,ts=.03); R2=Matrix.Rotation(-.12,3,'Z'); text('Wipes, 64 large',V((.15,.12,.053))+R2@V((0,-.1065,0)),.027,'white',(math.pi/2,0,-.12)); box((.15,.12,.118),(.15,.095,.016),'white',.03,rot=(0,0,-.12)); box((.15,.12,.128),(.09,.05,.008),'red',.02,rot=(0,0,-.12))
    # tube standing on cap
    import bmesh
    def f(bm):
        rows=[]; n=40
        for k in range(16):
            t=k/15; z=.035+.15*t; w=.027+(.036-.027)*t; d=.027*(1-t)+.002
            rows.append([bm.verts.new((w*math.cos(2*math.pi*i/n),d*math.sin(2*math.pi*i/n),z)) for i in range(n)])
        for a,b in zip(rows,rows[1:]):
            for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
        bm.faces.new(rows[-1])
    o=mesh_obj('tube',f,'cream'); o.location=(-.03,-.1,0); cyl((-.03,-.1,0),(-.03,-.1,.036),.0285,'navy'); box((-.03,-.1,.19),(.074,.005,.018),'cream',.002)
    text('Barrier',(-.03,-.1245,.125),.0155,'navy',(math.pi/2+.14,0,0)); text('cream',(-.03,-.1225,.108),.0155,'navy',(math.pi/2+.14,0,0)); 
    for k,(x,y) in enumerate(((.09,-.12),)):
        cyl((x,y,0),(x,y,.045),.042,'white',b=.006); cyl((x,y,.045),(x,y,.066),.0435,'navy',b=.005)
# name: (fn, yaw deg, span, target z, cam height)
P={'wheelchair':(wheelchair,-38,1.32,.47,1.55),'transport':(lambda:wheelchair(True),-38,1.3,.48,1.5),'power':(powerchair,-36,1.5,.6,1.6),'scooter':(scooter,-46,1.62,.5,1.7),
'walker':(walker,-32,1.2,.44,1.6),'rollator':(rollator,-38,1.36,.45,1.6),'cane':(cane,-28,1.08,.47,1.3),'bed':(bed,-52,2.55,.45,2.4),'airmattress':(airmattress,-50,2.2,.08,2.9),
'showerchair':(showerchair,-30,1.05,.42,1.6),'tubbench':(tubbench,-24,1.12,.41,1.6),'commode':(commode,-32,1.1,.43,1.5),'raisedseat':(raisedseat,-34,1.05,.38,1.6),
'briefs':(briefs,-8,.76,.13,2.3),'underpads':(underpads,-6,1.06,.08,2.6),'skincare':(skincare,-6,.64,.08,1.8)}
