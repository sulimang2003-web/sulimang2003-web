"""clip.py mod shot a b N step out [spp w h] : render source range a..b (24fps units) over N output frames @30fps, every `step` frame. resumable
   clip.py still mod shot scale spp f1 f2 ..  -> stills/mod_shot_fff.png"""
import sys,importlib;from lib import *
if sys.argv[1]=='still':
    m,sh,sc,spp=sys.argv[2:6];sc=float(sc);s=reset(int(1080*sc),int(1920*sc),int(spp),False,exposure=.1);M=importlib.import_module(m);fn,o,d=M.R[sh][0](s)
    for f in sys.argv[6:]:fn(float(f));render(P+(f'stills/{m}_{sh}_{int(float(f)):03d}.png' if sc<1 else f'plates/{m}_{sh}_{int(float(f)):03d}.png'))
else:
    m,sh,a,b,N,st,out=sys.argv[1:8];a,b,N,st=float(a),float(b),int(N),int(st);spp=int(sys.argv[8]) if len(sys.argv)>8 else 10
    s=reset(720,1280,spp,True,exposure=.1);M=importlib.import_module(m);fn,o,d=M.R[sh][0](s);bake(fn,int(a)-1 if a>=1 else 0,int(b)+2,o,d);D=P+f'frames/{out}/';os.makedirs(D,exist_ok=True)
    s.render.motion_blur_shutter=.5*max(.35,min((b-a)/N*1.25*1.0,1.2))
    J=list(range(0,N,st));J+= [] if J[-1]==N-1 else [N-1]
    for j in J:
        p=D+f'{j:04d}.png'
        if os.path.exists(p):continue
        t=a+(b-a)*j/(N-1);s.frame_set(int(t),subframe=t-int(t));s.render.filepath=p;bpy.ops.render.render(write_still=True)
    open(D+'done','w').write(f'{N} {st}')
