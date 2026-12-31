"""2D typography + compositing helpers (RGB float arrays)"""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,os
P=os.path.dirname(os.path.abspath(__file__))+'/';OR=(242,100,25);CH=(46,46,43);WW=(250,246,240);DK=(20,18,17)
def F(sz,wt=800):f=ImageFont.truetype(P+'assets/Alexandria.ttf',int(sz));f.set_variation_by_axes([wt]);return f
AR=lambda t:'rtl' if any('\u0600'<=c<='\u06ff' for c in t) else 'ltr'
def text(im,xy,t,sz,wt=800,fill=WW,anchor='ma',shadow=0):
    """anchor: r=right,m=middle,l=left + a(top) / m / s(baseline)"""
    d=ImageDraw.Draw(im);f=F(sz,wt)
    if shadow:
        s=Image.new('L',im.size,0);ImageDraw.Draw(s).text(xy,t,font=f,fill=255,direction=AR(t),anchor=anchor);s=s.filter(ImageFilter.GaussianBlur(sz*.16));k=np.asarray(s).astype(np.float32)/255*shadow;a=np.asarray(im).astype(np.float32)*(1-k[...,None]);im.paste(Image.fromarray(a.astype(np.uint8)));d=ImageDraw.Draw(im)
    d.text(xy,t,font=f,fill=fill,direction=AR(t),anchor=anchor);return f.getlength(t,direction=AR(t))
def words(im,xr,y,ws,sz,wt=800,shadow=0,align='r'):
    """one RTL line with per-word colour. ws=[(word,col)] ; align r: xr is right edge, c: centre"""
    f=F(sz,wt);g=sz*.27;W=[f.getlength(w,direction=AR(w)) for w,_ in ws];tw=sum(W)+g*(len(W)-1);x=xr if align=='r' else xr+tw/2
    for (w,c),l in zip(ws,W):text(im,(x,y),w,sz,wt,c,'ra',shadow);x-=l+g
    return tw
def L(s,base=WW):return [(w.lstrip('*'),OR if w.startswith('*') else base) for w in s.split()]
def logo(im,name,h,xy,anchor='c'):
    g=Image.open(P+f'assets/{name}_hd.png').convert('RGBA');g=g.resize((int(h*g.width/g.height),int(h)),1);x,y=xy;x=x-g.width/2 if anchor=='c' else x-g.width if anchor=='r' else x;im.paste(g,(int(x),int(y)),g);return g.width
def grad(im,y0,y1,k,col=(0,0,0),top=True):
    """darken toward an edge"""
    a=np.asarray(im).astype(np.float32);H=a.shape[0];yy=np.arange(H)/H;m=np.clip((y1-yy)/(y1-y0),0,1) if top else np.clip((yy-y0)/(y1-y0),0,1);m=(m*m*(3-2*m)*k)[:,None,None];return Image.fromarray((a*(1-m)+np.array(col,np.float32)*m).astype(np.uint8))
def finish(im,bloom=.35,grain=.010,vig=.22,fix=.62):
    """same grade as the reels for any size"""
    import cutter as C
    x=np.asarray(im.convert('RGB')).astype(np.float32)[...,::-1]/255;H,W=x.shape[:2];x=C.orangefix(x,fix);s=cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA);l=s.max(2,keepdims=True);hi=s*np.clip((l-.74)/.26,0,1);u=W/1080
    b=cv2.GaussianBlur(hi,(0,0),5*u)*.5+cv2.GaussianBlur(hi,(0,0),18*u)*.6+cv2.GaussianBlur(hi,(0,0),50*u)*np.array([.25,.55,1.1],np.float32)*.8;x=1-(1-x)*(1-np.clip(cv2.resize(b,(W,H))*bloom,0,1));g=x.mean(2,keepdims=True);x=np.clip(g+(x-g)*1.05,0,1);x=x+.08*(x*x*(3-2*x)-x)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r=np.sqrt(((xx-W/2)/(W*.78))**2+((yy-H/2)/(H*.66))**2);x*=(1-vig*np.clip(r-.45,0,1)**1.5)[...,None]
    n=np.random.default_rng(3).standard_normal((H,W)).astype(np.float32);x+=cv2.GaussianBlur(n,(0,0),.8)[...,None]*grain*1.6;return Image.fromarray((np.clip(x,0,1)*255+.5).astype(np.uint8)[...,::-1])
def glow_path(im,pts,w,k=1):
    """orange road line: hot core + soft glow"""
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).line([tuple(p) for p in pts],fill=255,width=int(w),joint='curve');m=np.asarray(m).astype(np.float32)/255;a=np.asarray(im).astype(np.float32)/255;W=im.size[0];q=cv2.resize(m,(W//4,im.size[1]//4),interpolation=cv2.INTER_AREA);g=cv2.resize(cv2.GaussianBlur(q,(0,0),w*.5)*1.6+cv2.GaussianBlur(q,(0,0),w*2.0)*1.5,im.size);a=1-(1-a)*(1-np.clip(g[...,None]*np.array([.95,.36,.06])*k,0,1));a=a*(1-m[...,None])+m[...,None]*np.array([1,.50,.16]);return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
