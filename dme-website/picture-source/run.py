import sys,time; sys.path.insert(0,'.')
from lib import *; import lib, prod
try: import prod2
except ImportError: pass
names=sys.argv[1].split(','); res=int(sys.argv[2]); smp=int(sys.argv[3]); out=sys.argv[4]
names=list(prod.P) if names==['all'] else names
for n in names:
    t=time.time(); fn,yaw,span,tz,ch=prod.P[n]; lib.reset(); fn(); lib.ROOT.rotation_euler=(0,0,math.radians(yaw))
    studio(res,smp,cam=(0,-6,ch+.6),target=(0,0,tz),span=span); render(f'{out}/{n}.png'); print('DONE',n,round(time.time()-t,1),flush=True)
