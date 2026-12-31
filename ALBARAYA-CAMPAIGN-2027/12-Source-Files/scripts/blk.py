import sys,cutter as C,cv2,numpy as np
for n in sys.argv[1:]:
    c=C.Clip(n);S=[];X,Y=np.meshgrid(np.arange(360,dtype=np.float32),np.arange(640,dtype=np.float32))
    for lo,hi in zip(c.K,c.K[1:]):
        if hi-lo<2:continue
        a,b=[cv2.resize(cv2.imread(c.d+f'{j:04d}.png',0),(360,640)) for j in(lo,hi)];F=C.DIS.calc(a,b,None);G=C.DIS.calc(b,a,None);wa=cv2.remap(a,X-F[...,0]*.5,Y-F[...,1]*.5,1,borderMode=1).astype(float);wb=cv2.remap(b,X-G[...,0]*.5,Y-G[...,1]*.5,1,borderMode=1).astype(float);q=(np.abs(wa-wb)>26).astype(np.float32);S.append((lo+1,round(float(cv2.blur(q,(45,45)).max()),2)))
    print(n,[x for x in S if x[1]>.33],'n',len(S))
