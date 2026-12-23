import bpy, math, random
from mathutils import Vector, Matrix
V=Vector
M={}
ROOT=None
def reset():
    global ROOT
    bpy.ops.wm.read_factory_settings(use_empty=True)
    M.clear()
    ROOT=bpy.data.objects.new('root',None); bpy.context.scene.collection.objects.link(ROOT)
    mats()
def srgb(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def mat(name,col,rough=.5,metal=0,bump=None,coat=0,sss=0,trans=0,alpha=1,sheen=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=srgb(col); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.12
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Scale'].default_value=.02
    if trans: b.inputs['Transmission Weight'].default_value=trans
    if sheen: b.inputs['Sheen Weight'].default_value=sheen
    if bump:
        kind,scale,st=bump
        tc=n.nodes.new('ShaderNodeTexCoord')
        t=n.nodes.new('ShaderNodeTexNoise' if kind=='noise' else 'ShaderNodeTexVoronoi')
        t.inputs['Scale'].default_value=scale
        if kind=='noise': t.inputs['Detail'].default_value=4
        bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; bp.inputs['Distance'].default_value=.002
        n.links.new(tc.outputs['Object'],t.inputs['Vector']); n.links.new(t.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],b.inputs['Normal'])
    M[name]=m; return m
def mats():
    mat('chrome','#e4e6ea',.16,1); mat('alu','#cfd3d8',.32,1); mat('steel','#9ea4ac',.35,1)
    mat('navy','#1b3f7a',.32,0,coat=.6); mat('red','#c4202a',.3,0,coat=.7); mat('white','#e6e9ed',.35,coat=.2)
    mat('vinyl','#17233f',.42,0,('voronoi',420,.25)); mat('vinylblue','#2456a0',.5,0,('noise',300,.25))
    mat('black','#1a1b1e',.45); mat('rubber','#202124',.75,0,('noise',200,.3)); mat('grey','#7b828c',.5); mat('lgrey','#c3c8ce',.5)
    mat('tip','#8e949c',.8); mat('plastic','#dde2e8',.3); mat('sheet','#e6eaf0',.85,0,('noise',160,.35),sheen=.3)
    mat('blanket','#2e62ac',.9,0,('noise',260,.9),sheen=.5); mat('wood','#b9794a',.42,coat=.3); mat('soft','#e9edf2',.9,0,('noise',220,.5),sss=.15,sheen=.4)
    mat('padblue','#7fb0e0',.75,0,('noise',200,.4)); mat('film','#c4d9ef',.22,coat=.5); mat('cream','#dfe6ee',.3,coat=.4)
    mat('screen','#0c2a1c',.15); mat('green','#39c27a',.4); mat('amber','#f0a020',.35); mat('card','#c79a6b',.8,0,('noise',90,.2)); mat('tape','#d9b98c',.35)
def link(o,m=None,parent=True):
    bpy.context.scene.collection.objects.link(o)
    if m: o.data.materials.append(M[m])
    if parent: o.parent=ROOT
    return o
def fillet(P,r,n=8):
    P=[V(p) for p in P]; 
    if len(P)<3 or r<=0: return P
    out=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u=(a-b); w=(c-b); lu,lw=u.length,w.length; u.normalize(); w.normalize()
        ang=u.angle(w)
        if ang>3.1: out.append(b); continue
        d=min(r/math.tan(ang/2),lu*.49,lw*.49); p1=b+u*d; p2=b+w*d
        for i in range(n+1):
            t=i/n; out.append((1-t)**2*p1+2*t*(1-t)*b+t*t*p2)
    out.append(P[-1]); return out
def tube(P,r=.0125,m='alu',f=.06,closed=False):
    pts=fillet(P,f); cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=5; cu.use_fill_caps=True
    s=cu.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=closed
    for i,p in enumerate(pts): s.points[i].co=(*p,1)
    s.use_smooth=True
    return link(bpy.data.objects.new('tube',cu),m)
def mirror(fn,*a,**k):
    for s in (-1,1): fn(s,*a,**k)
def mesh_obj(name,bm_fn,m,smooth=True):
    import bmesh
    bm=bmesh.new(); bm_fn(bm); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth=smooth
    return link(bpy.data.objects.new(name,me),m)
def box(c,s,m='white',b=.01,rot=(0,0,0),seg=5,puff=0):
    import bmesh
    def f(bm):
        bmesh.ops.create_cube(bm,size=1)
        for v in bm.verts: v.co=V((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
    o=mesh_obj('box',f,m); o.location=c; o.rotation_euler=rot
    if puff:
        sb=o.modifiers.new('b','BEVEL'); sb.width=min(b,min(s)*.49); sb.segments=7
        # inflate via grid subdivision + cast-like displacement
        ss=o.modifiers.new('s','SUBSURF'); ss.levels=3; ss.render_levels=3; ss.subdivision_type='SIMPLE'
        bpy.context.view_layer.update()
        dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me
        for v in me.vertices:
            x,y,z=v.co.x/(s[0]/2),v.co.y/(s[1]/2),v.co.z/(s[2]/2)
            k=[abs(x),abs(y),abs(z)]; ax=min(range(3),key=lambda i:s[i])
            oth=[i for i in range(3) if i!=ax]; fall=(1-min(1,k[oth[0]])**4)*(1-min(1,k[oth[1]])**4)
            v.co[ax]+=math.copysign(puff*fall,v.co[ax]) if k[ax]>.6 else 0
        for p in me.polygons: p.use_smooth=True
        sb=o.modifiers.new('s2','SUBSURF'); sb.levels=1; sb.render_levels=1
    else:
        bv=o.modifiers.new('b','BEVEL'); bv.width=min(b,min(s)*.49); bv.segments=seg
        wn=o.modifiers.new('w','WEIGHTED_NORMAL'); wn.keep_sharp=True
    return o
def cyl(p1,p2,r,m='alu',r2=None,b=0,seg=48):
    import bmesh
    p1,p2=V(p1),V(p2); d=p2-p1
    def f(bm): bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=d.length)
    o=mesh_obj('cyl',f,m,True); o.location=(p1+p2)/2; o.rotation_mode='QUATERNION'; o.rotation_quaternion=V((0,0,1)).rotation_difference(d)
    bv=o.modifiers.new('b','BEVEL'); bv.width=b or min(r,d.length)*.12; bv.segments=3; bv.limit_method='ANGLE'
    wn=o.modifiers.new('w','WEIGHTED_NORMAL'); return o
def ring(c,axis,R,r,m='rubber',flat=1,seg=96):
    import bmesh
    def f(bm):
        n=20; vs=[]
        for i in range(seg):
            a=2*math.pi*i/seg; row=[]
            for j in range(n):
                t=2*math.pi*j/n; rr=R+r*math.cos(t); row.append(bm.verts.new((rr*math.cos(a),rr*math.sin(a),r*flat*math.sin(t))))
            vs.append(row)
        for i in range(seg):
            for j in range(n): bm.faces.new((vs[i][j],vs[(i+1)%seg][j],vs[(i+1)%seg][(j+1)%n],vs[i][(j+1)%n]))
    o=mesh_obj('ring',f,m); o.location=c; o.rotation_mode='QUATERNION'; o.rotation_quaternion=V((0,0,1)).rotation_difference(V(axis)); return o
def ball(c,r,m='black',sc=(1,1,1)):
    import bmesh
    o=mesh_obj('ball',lambda bm:bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=24,radius=r),m); o.location=c; o.scale=sc; return o
def caster(c,R=.09,w=.03,fork=True,m='rubber',hub='lgrey',top=.1,x=0):
    c=V(c); ring(c,(1,0,0),R-w*.5,w*.55,m,1.0); cyl(c-V((w*.42,0,0)),c+V((w*.42,0,0)),R-w*.75,hub); cyl(c-V((w*.75,0,0)),c+V((w*.75,0,0)),.012,'steel')
    if fork:
        for s in (-1,1): box(c+V((s*(w*.75),.012,R*.55)),(.006,.03,R*1.2),'steel',.003,rot=(-.18,0,0))
        box(c+V((0,.024,R*1.14)),(w*1.75,.04,.012),'steel',.004); cyl(c+V((0,.024,R*1.14)),c+V((0,.024,R*1.14+top)),.013,'alu')
def text(s,c,size,m,rot=(math.pi/2,0,0),align='CENTER',ext=.0004,parent=None):
    cu=bpy.data.curves.new('x','FONT'); cu.body=s; cu.size=size; cu.extrude=ext; cu.align_x=align; cu.align_y='CENTER'
    o=link(bpy.data.objects.new('x',cu),m); o.location=c; o.rotation_euler=rot; return o
def area(loc,target,size,power,col=(1,1,1),sy=None,vis=False):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc
    o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=vis; return o
def studio(res=1200,samples=64,size=(1,1),cam=(0,-6,1.7),target=(0,0,.45),span=1.25,catcher=True):
    sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=samples; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=6; c.adaptive_threshold=.03; c.use_adaptive_sampling=True; c.caustics_reflective=False; c.caustics_refractive=False
    r.film_transparent=catcher; r.resolution_x=int(res*size[0]); r.resolution_y=int(res*size[1]); r.resolution_percentage=100
    r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'
    sc.view_settings.view_transform='Khronos PBR Neutral'; sc.render.use_persistent_data=True
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree; bg=n.nodes['Background']; bg.inputs[1].default_value=.46
    tc=n.nodes.new('ShaderNodeTexCoord'); sp=n.nodes.new('ShaderNodeSeparateXYZ'); cr=n.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].position=.35; cr.color_ramp.elements[0].color=(.32,.35,.42,1); cr.color_ramp.elements[1].position=.75; cr.color_ramp.elements[1].color=(1,1,1,1)
    mp=n.nodes.new('ShaderNodeMapRange'); mp.inputs[1].default_value=-1
    n.links.new(tc.outputs['Generated'],sp.inputs[0]); n.links.new(sp.outputs[2],mp.inputs[0]); n.links.new(mp.outputs[0],cr.inputs[0]); n.links.new(cr.outputs[0],bg.inputs[0])
    if catcher:
        area((-2.6,-2.6,3.6),(0,0,.4),2.2,150); area((3.2,-1.2,2.0),(0,0,.5),1.2,60,sy=2.6); area((.6,3.0,2.6),(0,0,.6),2.4,90)
        import bmesh
        p=mesh_obj('floor',lambda bm:bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=12),'white'); p.parent=None; p.is_shadow_catcher=True
    cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); sc.camera=co
    co.location=cam; d=(V(target)-V(cam)); co.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); cd.sensor_width=36
    cd.angle=2*math.atan(span/2/d.length); return co
def render(path):
    bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
