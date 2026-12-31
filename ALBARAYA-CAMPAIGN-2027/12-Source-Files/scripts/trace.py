import potrace,numpy as np,cv2
from PIL import Image
for n in('logo','mark'):
    a=np.asarray(Image.open(f'assets/{n}_orange.png'))[...,3]
    k=6;b=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(b,(0,0),k*1.0)
    b=np.pad(b,k*2);p=potrace.Bitmap(b<=127).trace(turdsize=60,alphamax=1.15,opttolerance=1.2);h,w=b.shape;d=''
    for c in p:
        d+=f'M{c.start_point.x:.1f} {c.start_point.y:.1f}'
        for s in c.segments:
            d+=(f'L{s.c.x:.1f} {s.c.y:.1f}L{s.end_point.x:.1f} {s.end_point.y:.1f}' if s.is_corner else f'C{s.c1.x:.1f} {s.c1.y:.1f} {s.c2.x:.1f} {s.c2.y:.1f} {s.end_point.x:.1f} {s.end_point.y:.1f}')
        d+='Z'
    print(n,w,h,len(d))
    for col,name in(('#F26419','orange'),('#FFFFFF','white'),('#1C1B1A','black')):
        open(f'assets/{n}_{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><path fill="{col}" fill-rule="evenodd" d="{d}"/></svg>')
