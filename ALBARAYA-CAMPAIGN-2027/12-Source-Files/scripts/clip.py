"""clip.py mod shot a b N step out [spp w h] : render source range a..b (24fps units) over N output frames @30fps, every `step` frame. resumable
   clip.py still mod shot scale spp f1 f2 ..  -> stills/mod_shot_fff.png"""
import sys,importlib;from lib import *;import numpy as np
if sys.argv[1]=='still':
    m,sh,sc,spp=sys.argv[2:6];sc=float(sc);s=reset(int(1080*sc),int(1920*sc),int(spp),False,exposure=.1);M=importlib.import_module(m);fn,o,d=M.R[sh][0](s)
    for f in sys.argv[6:]:fn(float(f));render(P+(f'stills/{m}_{sh}_{int(float(f)):03d}.png' if sc<1 else f'plates/{m}_{sh}_{int(float(f)):03d}.png'))
else:
    m,sh,a,b,N,st,out=sys.argv[1:8];a,b,N,st=float(a),float(b),int(N),int(st);a0,b0=a,b;spp=int(sys.argv[8]) if len(sys.argv)>8 else 10
    s=reset(720,1280,spp,True,exposure=.1);M=importlib.import_module(m);fn,o,d=M.R[sh][0](s);bake(fn,int(a)-1 if a>=1 else 0,int(b)+2,o,d);D=P+f'frames/{out}/';os.makedirs(D,exist_ok=True)
    s.render.motion_blur_shutter=.5*max(.35,min((b-a)/N*1.25*1.0,1.2))
    J=list(range(0,N,st));J+= [] if J[-1]==N-1 else [N-1]
    if len(sys.argv)>9:lo,hi=map(int,sys.argv[9].split('-'));J=list(range(lo,hi+1));open(D+'done.keep','w').write(open(D+'done').read())
    for j in J:
        p=D+f'{j:04d}.png'
        if os.path.exists(p):continue
        t=a+(b-a)*j/(N-1);s.frame_set(int(t),subframe=t-int(t));s.render.filepath=p;bpy.ops.render.render(write_still=True)
    len(sys.argv)>9 or open(D+'done','w').write(f'{N} {st}')

    if len(sys.argv)<=9:
        # any in-between that optical flow cannot build cleanly is rendered for real
        import cv2;cv2.setNumThreads(2);dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);X,Y=np.meshgrid(np.arange(360,dtype=np.float32),np.arange(640,dtype=np.float32))
        im=lambda j:cv2.resize(cv2.imread(D+f'{j:04d}.png',0),(360,640));K=sorted(int(f[:4]) for f in os.listdir(D) if f.endswith('.png'));fill=[]
        for lo,hi in zip(K,K[1:]):
            if hi-lo<2:continue
            a,b=im(lo),im(hi);F=dis.calc(a,b,None);G=dis.calc(b,a,None);wa=cv2.remap(a,X-F[...,0]*.5,Y-F[...,1]*.5,1,borderMode=1).astype(float);wb=cv2.remap(b,X-G[...,0]*.5,Y-G[...,1]*.5,1,borderMode=1).astype(float)
            q=(np.abs(wa-wb)>26).astype(np.float32)
            if q.mean()*1000>30 or cv2.blur(q,(45,45)).max()>.33:fill+=range(lo+1,hi)
        print('autofill',len(fill),fill,flush=True)
        for j in fill:t=a0+(b0-a0)*j/(N-1);s.frame_set(int(t),subframe=t-int(t));s.render.filepath=D+f'{j:04d}.png';bpy.ops.render.render(write_still=True)
        open(D+'filled','w').write(str(fill))
