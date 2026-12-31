"""Conform + grade + kinetic Arabic type. python3 edit.py 01|03|06 [preview f1 f2..]"""
import cv2,numpy as np,sys,os,subprocess
from PIL import Image,ImageDraw,ImageFont
P=os.path.dirname(os.path.abspath(__file__))+'/';W,H=1080,1920;OR=(242,100,25);WH=(255,255,255)
cv2.setNumThreads(4)
def font(sz,wt):f=ImageFont.truetype(P+'assets/Alexandria.ttf',sz);f.set_variation_by_axes([wt]);return f
def word(t,sz,wt,col):
    f=font(sz,wt);b=f.getbbox(t,direction='rtl' if any('\u0600'<=c<='\u06ff' for c in t) else 'ltr');pad=int(sz*.5);w=b[2]-b[0]
    a,d=f.getmetrics();im=Image.new('RGBA',(w+2*pad,a+d+2*pad),(*col,0));ImageDraw.Draw(im).text((pad-b[0],pad),t,font=f,fill=(*col,255),direction='rtl' if any('\u0600'<=c<='\u06ff' for c in t) else 'ltr')
    return np.asarray(im).astype(np.float32)/255,w,pad
def line(words,sz,wt=800,gap=.27):  # words: [(text,col)] in reading order -> [(img,x_offset_from_right,w)]
    out=[];x=0
    for t,c in words:im,w,p=word(t,sz,wt,c);out.append((im,x,w,p));x+=w+int(sz*gap)
    return out,x-int(sz*gap)
def paste(fr,im,x,y,a=1,shadow=.0):
    h,w=im.shape[:2];x=int(round(x));y=int(round(y));x0,y0=max(x,0),max(y,0);x1,y1=min(x+w,fr.shape[1]),min(y+h,fr.shape[0])
    if x1<=x0 or y1<=y0 or a<=0:return
    s=im[y0-y:y1-y,x0-x:x1-x];al=s[...,3:]*a;r=fr[y0:y1,x0:x1];r*=1-al;r+=s[...,2::-1]*al
eo=lambda x:1-(1-min(max(x,0),1))**4
class Text:
    """word-by-word rise with settling blur; out by fade. lines: list of word lists"""
    def __init__(s,lines,sz,y,f0,f1,wt=800,lead=1.28,st=4,cx=W//2,style='rise'):
        s.L=[line(l,sz,wt) for l in lines];s.sz,s.y,s.f0,s.f1,s.lead,s.st,s.cx,s.style=sz,y,f0,f1,lead,st,cx,style
        s.sh=[]
    def draw(s,fr,f):
        if f<s.f0 or f>=s.f1:return
        k=0;out=min(1,(s.f1-f)/6)
        for li,(ws,tw) in enumerate(s.L):
            for im,x,w,p in ws:
                q=eo((f-s.f0-k*s.st)/11);k+=1
                if q<=0:continue
                X=s.cx+tw/2-x-w-p;Y=s.y+li*s.sz*s.lead-p
                if s.style=='rise':Y+=(1-q)*s.sz*.55;g=im if q>.97 else cv2.GaussianBlur(im,(0,0),(1-q)*9+.01)
                elif s.style=='slam':z=1+.9*(1-q);g=cv2.resize(im,None,fx=z,fy=z);X-=(g.shape[1]-im.shape[1])/2;Y-=(g.shape[0]-im.shape[0])/2
                else: # wipe: revealed from the right
                    g=im.copy();n=g.shape[1];c=int(n*(1-q));ramp=np.clip((np.arange(n)-c)/40,0,1) if q<1 else 1;g[...,3]*=ramp
                sh=np.zeros_like(im);sh[...,3]=cv2.GaussianBlur(im[...,3],(0,0),16)*.75;paste(fr,sh,s.cx+tw/2-x-w-p,s.y+li*s.sz*s.lead-p+6,q*out)
                paste(fr,g,X,Y,min(1,q*1.6)*out)
class CTA:
    """pill + handle, sits clear of the product. No phone number: none on file."""
    def __init__(s,y,f0,logo=False,tag='البرايا في عالم تاني'):
        s.y,s.f0=y,f0;f=font(46,700);t='للطلب: واتساب أو دايركت';b=f.getbbox(t,direction='rtl');w=b[2]-b[0]+110;im=Image.new('RGBA',(w*2,220),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((4,4,w*2-4,216),108,fill=(*OR,255));im=im.resize((w,110),3)
        ImageDraw.Draw(im).text((w/2,53),t,font=f,fill=(255,255,255,255),direction='rtl',anchor='mm');s.p=np.asarray(im).astype(np.float32)/255
        s.t=word(tag,64,800,WH);s.h=word('@albaraya.delivery7',40,600,WH);s.l=None
        if logo:g=Image.open(P+'assets/logo_orange.png');h=230;s.l=np.asarray(g.resize((int(h*g.width/g.height),h),1)).astype(np.float32)/255
    def draw(s,fr,f):
        if f<s.f0:return
        y=s.y;k=0
        def go(im,x,y):
            nonlocal k
            q=eo((f-s.f0-k*4)/12);k+=1
            if q>0:
                sh=np.zeros_like(im);sh[...,3]=cv2.GaussianBlur(im[...,3],(0,0),14)*.6;paste(fr,sh,x,y+5,q);paste(fr,im,x,y+(1-q)*40,q)
        if s.l is not None:go(s.l,W/2-s.l.shape[1]/2,y);y+=265
        im,w,p=s.t;go(im,W/2-w/2-p,y-p);y+=112;go(s.p,W/2-s.p.shape[1]/2,y);im,w,p=s.h;go(im,W/2-w/2-p,y+134-p)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rr=np.sqrt(((xx-W/2)/(W*.78))**2+((yy-H/2)/(H*.66))**2);VIG=(1-.42*np.clip(rr-.45,0,1)**1.5)[...,None];GR=np.random.default_rng(1).standard_normal((H+64,W+64)).astype(np.float32);GR=cv2.GaussianBlur(GR,(0,0),.75);GR/=GR.std()
def grade(im,f,bloom=.55,sat=1.08,warm=1.0):
    x=im.astype(np.float32)/255
    if x.shape[:2]!=(H,W):
        x=cv2.resize(x,(W,H),interpolation=cv2.INTER_LANCZOS4);x=x+.55*(x-cv2.GaussianBlur(x,(0,0),1.5))
    s=cv2.resize(np.clip(x,0,1),(W//4,H//4),interpolation=cv2.INTER_AREA);l=s.max(2,keepdims=True);hi=s*np.clip((l-.72)/.28,0,1)
    b=cv2.GaussianBlur(hi,(0,0),5)*.5+cv2.GaussianBlur(hi,(0,0),18)*.6+cv2.GaussianBlur(hi,(0,0),52)*np.array([.25,.55,1.1],np.float32)*.8
    x=1-(1-np.clip(x,0,1))*(1-np.clip(cv2.resize(b,(W,H))*bloom,0,1))
    g=x.mean(2,keepdims=True);x=g+(x-g)*sat;x=np.clip(x,0,1);x=x+.10*(x*x*(3-2*x)-x);x*=VIG
    a,c=(f*37)%64,(f*53)%64;x+=GR[a:a+H,c:c+W,None]*.013*(.45+x.mean(2,keepdims=True));return x
sq=lambda d,a,b:[f'{P}frames/{d}/{i:04d}.png' for i in range(a,b)]
def reel(n):
    if n=='01':
        fr=sq('r1_freeze',0,90)+sq('r1_ride',0,90)+sq('r1_door',0,124)
        T=[Text([[('حتى',WH),('لو',WH)],[('وقف',WH),('العالم…',WH)]],132,300,34,88),Text([[('طلبك',OR)],[('ما',WH),('بيوقف.',WH)]],124,205,120,174,style='wipe'),CTA(1465,226)]
        return fr,T,dict(bloom=.6,sat=1.05)
    if n=='03':
        fr=sq('r3_ign',0,40)+sq('r3_wheel',0,28)+sq('r3_eng',0,28)+sq('r3_tank',0,28)+sq('r3_box',0,28)+sq('r3_hero',0,150)
        T=[Text([[('مهمة',WH)],[('واحدة…',OR)]],150,270,160,212,style='slam',st=7),Text([[('نوصل',WH),('طلبك.',OR)]],128,300,216,330,style='slam',st=6),CTA(1420,246)]
        return fr,T,dict(bloom=.7,sat=1.05)
    fr=sq('r6_hero',0,96)+sq('r6_macro',0,60)+sq('r6_hero',126,246);fr+=[fr[-1]]*36
    T=[Text([[('شو',WH),('جوّا؟',OR)]],150,300,3,23,style='slam',st=3),Text([[('شو',WH),('ما',WH)],[('خطر',WH),('ببالك…',WH)]],112,185,46,94),Text([[('البرايا',OR)],[('بتجيبلك',WH),('ياه.',WH)]],124,205,176,240),CTA(330,266)]
    return fr,T,dict(bloom=.5,sat=1.1)
def frame(n,i,R):
    fr,T,g=R;im=cv2.imread(fr[i]);x=grade(im,i,**g)
    if n=='06' and i>=266:x*=1-.12*min(1,(i-266)/12)
    for t in T:t.draw(x,i)
    return (np.clip(x,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    n=sys.argv[1];R=reel(n)
    if len(sys.argv)>2:
        for i in map(int,sys.argv[3:]):
            if not os.path.exists(R[0][i]):R[0][i]=sys.argv[2]
            cv2.imwrite(f'{P}stills/e{n}_{i:03d}.jpg',cv2.resize(frame(n,i,R),(405,720),interpolation=cv2.INTER_AREA))
        sys.exit()
    os.makedirs(P+'out',exist_ok=True);N={'01':'REEL_01_time_stops','03':'REEL_03_luxury_bike','06':'REEL_06_magic_box'}[n]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',f'{P}r{n}.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',f'{P}out/{N}.mp4'],stdin=subprocess.PIPE)
    for i in range(len(R[0])):p.stdin.write(frame(n,i,R).tobytes())
    p.stdin.close();p.wait();print(N,len(R[0])/24)
