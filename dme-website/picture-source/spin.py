import sys; sys.path.insert(0,'.')
from lib import *; import lib, prod
n,res,smp,N,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
fn,yaw,span,tz,ch=prod.P[n]; lib.reset(); fn(); studio(res,smp,cam=(0,-6,ch+.1),target=(0,0,tz-.02),span=span*1.16)
for i in range(N):
    lib.ROOT.rotation_euler=(0,0,math.radians(yaw+360*i/N)); render(f'{out}/{n}_{i:02d}.png')
print('DONE',n,flush=True)
