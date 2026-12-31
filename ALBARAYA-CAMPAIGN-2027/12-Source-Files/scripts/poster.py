import cv2,numpy as np,sys,edit as E
from edit import *
def base(p,w,h,bloom=.4):
    x=cv2.imread(p).astype(np.float32)/255
    if x.shape[:2]!=(h,w):x=cv2.resize(x,(w,h),interpolation=cv2.INTER_LANCZOS4)
    l=x.max(2,keepdims=True);hi=x*np.clip((l-.72)/.28,0,1);b=cv2.GaussianBlur(hi,(0,0),14)*.5+cv2.GaussianBlur(hi,(0,0),70)*np.array([.3,.6,1.1],np.float32);x=1-(1-np.clip(x,0,1))*(1-np.clip(b*bloom,0,1));x=x+.08*(x*x*(3-2*x)-x)
    g=np.random.default_rng(3).standard_normal((h,w,1)).astype(np.float32);return x+cv2.GaussianBlur(g,(0,0),.7)[...,None]*.02*(.4+x.mean(2,keepdims=True))
def txt(x,lines,sz,y,cx,wt=800,lead=1.25,al='c'):
    for i,l in enumerate(lines):
        ws,tw=line(l,sz,wt)
        for im,o,w,p in ws:
            r=cx+tw/2 if al=='c' else cx; sh=np.zeros_like(im);sh[...,3]=cv2.GaussianBlur(im[...,3],(0,0),14)*.5;X=r-o-w-p;Y=y+i*sz*lead-p;paste(x,sh,X,Y+5);paste(x,im,X,Y)
def logo(x,h,cx,y,f='logo_white.png',a=1):
    g=Image.open(P+'assets/'+f);im=np.asarray(g.resize((int(h*g.width/g.height),h),1)).astype(np.float32)/255;paste(x,im,cx-im.shape[1]/2,y,a)
def grad(x,top=0,bot=0):
    h=x.shape[0];t=np.linspace(0,1,h)[:,None,None];x*=1-top*np.clip(1-t/.35,0,1)**1.5;x*=1-bot*np.clip((t-.72)/.28,0,1)**1.3
def save(x,n):cv2.imwrite(P+f'out/{n}.png',(np.clip(x,0,1)*255+.5).astype(np.uint8));print(n)
GY=(178,172,166);HD='@albaraya.delivery7'
def post(n,src):
    x=base(src,1080,1350);grad(x,.2,.55)
    if n=='moon': txt(x,[[('ابعتلنا',WH)],[('الموقع.',OR)]],128,96,1000,al='r');out='POST_09_send_the_location'
    if n=='planet': txt(x,[[('جوعك',WH),('إله',WH),('جاذبية.',OR)]],112,92,540);out='POST_05_pizza_planet'
    if n=='black': txt(x,[[('افتحه.',WH)]],150,120,540);out='POST_11_open_it'
    y=1246; logo(x,96,1000-46,1222) if n!='black' else None
    if n=='black':txt(x,[[(HD,GY)]],30,1270,540,500)
    else:txt(x,[[(HD,WH)]],32,1262,80+line([(HD,WH)],32,600)[1]/2,600)
    save(x,out)
def cover(n,src):
    x=base(src,1080,1920,.5);grad(x,.45,.75)
    t={'01':([[('توقّف',WH)],[('الزمن',OR)]],210,'حتى لو وقف العالم… طلبك ما بيوقف.','REEL_01_cover'),'03':([[('مهمة',WH)],[('واحدة',OR)]],210,'نوصل طلبك.','REEL_03_cover'),'06':([[('الصندوق',WH)],[('السحري',OR)]],176,'شو ما خطر ببالك… البرايا بتجيبلك ياه.','REEL_06_cover')}[n]
    # headline sits inside the central 3:4 crop used by the profile grid (y 240..1680)
    txt(x,t[0],t[1],{'01':262,'03':262,'06':250}[n],540,900,1.12)
    txt(x,[[(t[2],WH)]],42,{'01':262+528,'03':262+528,'06':250+462}[n],540,500)
    if n!='06':logo(x,120,{'01':200,'03':540}[n],1700)
    save(x,t[3])
if __name__=='__main__':
    k,n,s=sys.argv[1:4];(post if k=='post' else cover)(n,s)
