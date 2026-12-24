"""The film sets: a bedroom, a kitchen table, a front door and a bedside close-up. Uses the website's 3D models (dme-website/picture-source)."""
import sys,os,math,inspect
from lib import *; import lib, real, prod, prod2, scenes
FONTS=os.environ.get('FILM_FONTS','fonts')
rad=math.radians
def group(loc=(0,0,0),yaw=0,parent=None):
    o=bpy.data.objects.new('g',None); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(0,0,rad(yaw)); o.parent=parent; lib.ROOT=o; return o
def font(name):
    p=os.path.abspath(f'{FONTS}/{name}.ttf'); return bpy.data.fonts.load(p,check_existing=True)
def glow(name,col,st):
    m=mat(name,col,.8); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=srgb(col); b.inputs['Emission Strength'].default_value=st; return m
def camera(loc,target,hfov,res=(1080,1920),spp=16,dof=None,scale=1.0):
    """hfov: degrees seen across the narrow side of the upright picture"""
    sc=bpy.context.scene; co=studio(100,spp,cam=loc,target=target,catcher=False); r=sc.render; r.resolution_x=int(res[0]*scale); r.resolution_y=int(res[1]*scale)
    cd=co.data; cd.sensor_fit='HORIZONTAL'; cd.angle=rad(hfov); c=sc.cycles; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=6; c.transparent_max_bounces=6
    c.use_fast_gi=False; c.use_light_tree=False; c.adaptive_threshold=.04; c.denoising_quality='BALANCED'; c.seed=7
    r.image_settings.color_depth='16'; r.image_settings.color_mode='RGB'; r.image_settings.compression=15
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.55
    if dof: q=cd.dof; q.use_dof=True; q.focus_distance=dof[0]; q.aperture_fstop=dof[1]
    return co
def ambient(st):
    sc=bpy.context.scene; sc.world.node_tree.nodes['Background'].inputs[1].default_value=st
def sun(d,energy,col=(1,.89,.74),soft=.014):
    l=bpy.data.lights.new('sun','SUN'); l.energy=energy; l.angle=soft; l.color=col; o=bpy.data.objects.new('sun',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler(); return o
def nightstand(x,y,w=.46,d=.4,h=.6,lamp=True,on=0.0):
    group((x,y,0)); mat('nwood','#8a6242',.42,coat=.12); real.vary('nwood','#745032','#9c7049',3,(1.2,14,14),bump=.1)
    box((0,0,h-.0125),(w,d,.025),'nwood',.006); box((0,.005,h-.17),(w-.03,d-.03,.29),'nwood',.006); box((0,-d/2+.012,h-.16),(w-.07,.016,.2),'nwood',.006); ball((0,-d/2-.012,h-.16),.013,'steel')
    for sx in (-1,1):
        for sy in (-1,1): cyl((sx*(w/2-.035),sy*(d/2-.035),0),(sx*(w/2-.04),sy*(d/2-.04),h-.3),.014,'nwood',.019)
    if lamp:
        lx,ly=w*.02,.06; mat('ceram','#37567f',.28,coat=.5); cyl((lx,ly,h),(lx,ly,h+.02),.06,'ceram'); ball((lx,ly,h+.12),.075,'ceram',(1,1,1.25)); cyl((lx,ly,h+.2),(lx,ly,h+.28),.009,'steel')
        glow('shade_','#f3e6cf',on); c=cyl((lx,ly,h+.26),(lx,ly,h+.47),.15,'shade_',.105); return V((x+lx,y+ly,h+.36))
def flowers(x,y,z,s=1.0,n=11):
    keep=lib.ROOT; group((x,y,z)); mat('vase','#e9e6df',.25,coat=.4); mat('stem','#5b8046',.5); mat('leafb','#527a43',.5)
    for a,b,r,r2 in ((0,.02,.032,.045),(.02,.09,.045,.05),(.09,.135,.05,.031),(.135,.155,.031,.037)): cyl((0,0,a*s),(0,0,b*s),r*s,'vase',r2*s,b=.001)
    cols=('#d8485a','#f0b23c','#f4efe6'); 
    for i,c in enumerate(cols): mat(f'petal{i}',c,.55,sss=.08)
    for i in range(n):
        a=i*2.4; r=.25+.75*((i*5)%n)/n; tip=V((math.cos(a)*.11*r,math.sin(a)*.09*r,.30+.06*math.cos(i*1.9)-.05*r))*s; tube([(0,0,.12*s),tip*.55+V((0,0,.05*s)),tip],.0028*s,'stem',.05)
        ax=(tip-V((0,0,.1*s))).normalized(); q=V((0,0,1)).rotation_difference(ax)
        for k in range(6):
            t=k*math.pi/3; off=V((math.cos(t)*.0125,math.sin(t)*.0125,.012))*s; o=ball(tip+q@off,.017*s,f'petal{i%3}',(.62,.9,1.55)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@V((0,0,1)).rotation_difference(V((math.cos(t)*.22,math.sin(t)*.22,1)).normalized())
    for i in range(7):
        a=i*2.4+.7; scenes.leaf((0,0,.13*s),(math.cos(a)*.55,math.sin(a)*.5,.8),.2*s,.016*s,'leafb',.35)
    lib.ROOT=keep
def bed_at(angle):
    """The bed model with its head section raised by the given angle (radians)."""
    src=inspect.getsource(prod.bed).replace('a=.62; h=.72',f'a={angle:.5f}; h=.72'); ns=dict(prod.__dict__); exec(src,ns); ns['bed']()
def product(name,loc,yaw,fn=None):
    real.looks(name); g=group(loc,yaw); (fn or prod.P[name][0])(); real.after(name); return g
def daylight_room(kind,span,near=None,tall=1.9,wide=1.5,plant_=True):
    """The website's room (same wall, floor, plant and paned sun), made taller for an upright picture."""
    src=inspect.getsource(real.setting).replace('W,H=1.35*k,1.15*k',f'W,H={wide}*k,{tall}*k').replace('base=V((0,.1*k,.35*k))',f'base=V((0,.1*k,{.35+(tall-1.15)/2}*k))').replace('(0,wy+.05,1.5+drop),(12,.1,3.4)','(0,wy+.05,3+drop),(14,.1,6.4)')
    if not plant_: src=src.replace("if kind!='bath':                                            #","if False: #")
    ns=dict(real.__dict__); exec(src,ns); ns['setting'](kind,span,near); return near or max(1.0,span*.8)
