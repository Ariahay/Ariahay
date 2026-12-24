"""Render the film's pictures:  python film.py <models folder> <out folder> job job ...   (pictures that exist are skipped)
jobs: still:<name>  move:<product>  plate:<product>  steps  dim  evening"""
import sys,time,os,json; sys.path.insert(0,sys.argv[1]); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; import lib, sets, shots, moves
from bpy_extras.object_utils import world_to_camera_view as w2c
OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True); SPP=int(os.environ.get('FILM_SPP','14')); MSPP=int(os.environ.get('FILM_MOVE_SPP','10')); MS=.62
def where(name,pts):
    """write down where flat surfaces land in the picture, so words can be laid on them"""
    sc=bpy.context.scene; bpy.context.view_layer.update(); J=OUT+'/where.json'; d=json.load(open(J)) if os.path.exists(J) else {}
    d[name]=[[*(lambda q:(q.x*1080,(1-q.y)*1920))(w2c(sc,sc.camera,V(p)))] for p in pts]; json.dump(d,open(J,'w'),indent=1)
def shoot(f):
    t=time.time(); lib.render(f'{OUT}/{f}.png'); print('PIC',f,round(time.time()-t,1),flush=True)
need=lambda f:not os.path.exists(f'{OUT}/{f}.png')
def wall(name,wy,drop=0): where(name+'.wall',[(-1,wy,2+drop),(1,wy,2+drop),(1,wy,1+drop),(-1,wy,1+drop)])
for job in sys.argv[3:]:
    k,_,n=job.partition(':')
    if k=='still' and n in moves.LAST:
        if need(n): A=moves.Act(n,1,SPP); A.pose(moves.LAST[n]); moves.band(n,False); wall(n,A.wy,-.74 if n=='supplies' else 0); shoot(n)
    elif k=='still' and need(n):
        if n=='empty': shots.wide(1,SPP,False)
        elif n=='ready': shots.wide(1,SPP)
        else: g=getattr(shots,n)(1,SPP)
        if n in ('empty','ready'): wall(n,1.42)
        if n=='phone': w,h=shots.PHONE; w-=.0062; h-=.0062; bpy.context.view_layer.update(); where('phone.screen',[g.matrix_world@V(p) for p in ((-w/2,h/2,.0088),(w/2,h/2,.0088),(w/2,-h/2,.0088),(-w/2,-h/2,.0088))])
        if n=='checklist': w,h=.182,.262; bpy.context.view_layer.update(); where('checklist.paper',[g.matrix_world@V(p) for p in ((-w/2,h/2,.015),(w/2,h/2,.015),(w/2,-h/2,.015),(-w/2,-h/2,.015))])
        if n=='front': where('front.door',[(-.49,1.33,2.285),(.49,1.33,2.285),(.49,1.33,.115),(-.49,1.33,.115)])
        shoot(n)
    elif k=='move':
        todo=[f for f in range(moves.LAST[n]+1) if need(f'{n}_{f:02d}')]
        if todo:
            A=moves.Act(n,MS,MSPP); moves.band(n)
            for f in todo: A.pose(f); shoot(f'{n}_{f:02d}')
    elif k=='plate' and need(n+'_plate'):                          # the same set before the piece arrives
        A=moves.Act(n,MS,SPP); A.pose(0)
        for o in A.root.children_recursive: o.hide_render=True
        shoot(n+'_plate')
    elif k=='steps':
        for u in (1,2,3,4):
            if need(f'step{u}'): shots.wide(.62,SPP,True,False,u); shoot(f'step{u}')
    elif k=='dim' and need('dim'): shots.wide(.62,20,False,sunny=False); shoot('dim')
    elif k=='evening' and need('evening'): shots.evening(1,SPP+4); shoot('evening')
print('ALL DONE',flush=True)
