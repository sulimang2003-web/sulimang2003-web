"""Conform 2027 reels: python3 cutter.py R01 [still f1 f2 ..]   (30 fps, 1080x1920)"""
import cv2,numpy as np,sys,os,subprocess;import edit as E;from edit import Text,CTA,line,word,paste,eo,font,W,H,WH,OR,P
from functools import lru_cache
cv2.setNumThreads(2);BL=(20,18,17)
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
gx,gy=np.meshgrid(np.arange(720,dtype=np.float32),np.arange(1280,dtype=np.float32))
class Clip:
    def __init__(s,d,a=0,b=None,rev=False):
        s.d=P+f'frames/{d}/';N,st=(map(int,open(s.d+'done').read().split())) if os.path.exists(s.d+'done') else (200,2);s.N=N;s.a=a;s.b=b or N;s.K=sorted(int(f[:4]) for f in os.listdir(s.d) if f.endswith('.png'));s.c={};s.rev=rev;s.n=s.b-s.a
    def g(s,i):
        if i not in s.c:
            if len(s.c)>6:s.c.pop(next(iter(s.c)))
            s.c[i]=cv2.imread(s.d+f'{i:04d}.png')
        return s.c[i]
    def at(s,t):
        i=min(max(s.a+(s.n-1-t if s.rev else t),0),s.N-1);lo=max([k for k in s.K if k<=i]);
        if lo==i:return s.g(lo).astype(np.float32)/255
        hi=[k for k in s.K if k>=i]
        if not hi:return s.g(lo).astype(np.float32)/255
        hi=hi[0];u=(i-lo)/(hi-lo);A,B=s.g(lo),s.g(hi);a,b=cv2.cvtColor(A,6),cv2.cvtColor(B,6);F=DIS.calc(a,b,None);G=DIS.calc(b,a,None)
        wa=cv2.remap(A,gx-F[...,0]*u,gy-F[...,1]*u,1,borderMode=1).astype(np.float32);wb=cv2.remap(B,gx-G[...,0]*(1-u),gy-G[...,1]*(1-u),1,borderMode=1).astype(np.float32)
        # occlusion: where both warps disagree fall back to the plain nearest source
        d=np.abs(wa-wb).max(2,keepdims=True);m=wa*(1-u)+wb*u;q=np.clip((cv2.GaussianBlur(d,(0,0),2)[...,None]-26)/40,0,1);pl=(A.astype(np.float32)*(1-u)+B.astype(np.float32)*u);return (m*(1-q)+pl*q)/255
class Lazy:
    def __init__(s,n):s.n=n;s.c={}
    def __getitem__(s,i):
        if i not in s.c:q=s.n[i].split('@');s.c={i:Clip(q[0],int(q[1]) if len(q)>1 else 0)}
        return s.c[i]
def orangefix(x,k=.62):
    """AgX lets bright brand orange drift to salmon: pull that narrow hue band back to #F26419"""
    h=cv2.cvtColor(np.clip(x,0,1).astype(np.float32),cv2.COLOR_BGR2HSV);H_,S,V=h[...,0],h[...,1],h[...,2]
    w=np.clip((H_-3)/5,0,1)*np.clip((27-H_)/6,0,1)*np.clip((S-.30)/.18,0,1)*np.clip((V-.42)/.25,0,1)*k;h[...,1]=S+w*(np.maximum(.90,S)-S);h[...,0]=H_+w*(18.5-H_)*.7;return cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
def G(x,f,**k):
    y=E.grade((np.clip(orangefix(x),0,1)*255),f,**k);return y
def cold(y,k,tint=(1.10,1.0,.90)):
    g=y.mean(2,keepdims=True);c=(g+(y-g)*.16)*np.array(tint,np.float32);return y*(1-k)+c*k
class Pill:
    """end lockup: real logo, order line, handle. plain type on purpose: nothing that looks like a tappable button"""
    def __init__(s,y,f0,logo=True):
        s.lg=logo
        from PIL import Image
        s.y,s.f0=y,f0;g=Image.open(P+'assets/logo_white_hd.png').convert('RGBA');h=170;s.l=np.pad(np.asarray(g.resize((int(h*g.width/g.height),h),1)).astype(np.float32)/255,((40,40),(40,40),(0,0)));s.a=line([('للطلب:',WH),('واتساب',OR),('أو',WH),('دايركت',OR)],50,700);s.h=word('@albaraya.delivery7',36,600,WH)
    def draw(s,fr,f):
        if f<s.f0:return
        def go(im,x,y,k):
            q=eo((f-s.f0-k*4)/12)
            if q>0:
                sh=np.zeros_like(im);sh[...,3]=cv2.GaussianBlur(im[...,3],(0,0),12)*.7;paste(fr,sh,x,y+4,q);paste(fr,im,x,y+(1-q)*36,q)
        if s.lg:go(s.l,W/2-s.l.shape[1]/2,s.y-40,0)
        ws,tw=s.a
        for im,x,w,p in ws:go(im,W/2+tw/2-x-w-p,s.y+196-p,1)
        im,w,p=s.h;go(im,W/2-w/2-p,s.y+274-p,2)
class Scrim:
    """soft dark gradient so type always holds contrast"""
    def __init__(s,y0,y1,f0,f1,k=.5):
        yy=np.arange(H,dtype=np.float32);c=(y0+y1)/2;h=(y1-y0)/2;s.m=(np.clip(1.35-np.abs(yy-c)/h,0,1)**1.3*k)[:,None,None];s.f0,s.f1=f0,f1
    def draw(s,x,f):
        if s.f0<=f<s.f1:x*=1-s.m*min(1,(f-s.f0)/8)*min(1,(s.f1-f)/6)
S_=lambda sz,y,a,b,*L,style='rise',wt=800,st=4,lead=1.40:Text([[(w,OR if w[0]=='*' and 0 else (OR if w.startswith('*') else WH)) if 0 else (w.lstrip('*'),OR if w.startswith('*') else WH) for w in l.split()] for l in L],sz,y,a,b,style=style,wt=wt,st=st,lead=lead)
def edl(n):
    """-> clips [(clip,len)], overlays, grade fn"""
    if n=='R01':
        c=['r1a','r1b','r1c','r1d','r1e','r1f'];L=[156,96,66,48,54,102];t=np.cumsum([0]+L)
        T=[Scrim(230,640,0,66,.35),S_(128,300,3,66,'تخيّل','التل كلها…'),S_(150,330,t[1]+4,t[1]+27,'*أكلك',style='slam'),S_(150,330,t[1]+40,t[1]+58,'*سهرتك',style='slam'),S_(150,330,t[1]+70,t[1]+96,'*حلوياتك',style='slam'),S_(118,300,t[4]+6,t[5]-2,'لباب بيتك',style='wipe'),Scrim(120,640,t[5]+20,t[6]+99,.7),S_(172,290,t[5]+24,t[6]+99,'*بين *إيديك',style='slam',st=7),Scrim(1040,1760,t[5]+42,t[6]+99,.88),Pill(1250,t[5]+50)];return c,L,T,dict(bloom=.45,sat=1.04)
    if n=='R02':
        c=['r2a','r2b','r2c','r2d','r2e','r2f'];L=[60,54,84,66,90,78];t=np.cumsum([0]+L)
        T=[Scrim(230,560,0,58,.5),S_(180,300,4,58,'جوعان؟',style='slam'),Scrim(230,680,t[1],t[2],.5),S_(130,300,t[1]+6,t[2]-1,'ومالك خلق','*تطلع؟'),Scrim(230,680,t[4]+50,t[5],.5),S_(128,300,t[4]+50,t[5]+1,'إنت خليك','محلّك…'),Scrim(200,1080,t[5],t[6]+99,.6),S_(128,270,t[5]+4,t[6]+99,'*والبرايا','بتجيبلك!',style='slam',st=5),Pill(700,t[5]+30)];return c,L,T,dict(bloom=.5,sat=1.05)
    if n=='R03':
        c=['r3a','r3b','r3c','r3d','r3e','r3f','r3g'];L=[45,45,54,33,30,60,144];t=np.cumsum([0]+L)
        T=[S_(150,1290,t[1]+4,t[2]-1,'في حدا…'),Scrim(1250,1780,t[5],t[6],.55),S_(104,1425,t[5]+4,t[6]-1,'*جاهز لمشوارك',style='slam',st=6),Scrim(1340,1740,t[6]+44,t[7]+99,.75),Pill(1262,t[6]+52,False),S_(124,290,t[6]+20,t[7]+99,'*البرايا دليفري',style='slam',st=7)];return c,L,T,dict(bloom=.6,sat=1.05)
    if n=='R04':
        c=['r4a','r4b','r4c','r4d','r4e'];L=[96,66,60,84,90];t=np.cumsum([0]+L)
        T=[Scrim(210,620,0,92,.45),S_(122,280,3,92,'لا تتفرّج','وإنت *جوعان!',style='slam',st=4),S_(112,255,t[4]+4,t[4]+36,'عبالك *شي *حلو؟'),Scrim(120,820,t[4]+44,t[5]+99,.82),S_(124,270,t[4]+46,t[5]+99,'*البرايا بتجيبلك',style='slam',st=5),Pill(300,t[4]+54,False)];return c,L,T,dict(bloom=.5,sat=1.08)
    if n=='R05':
        c=['r5a','r5b','r5c','r5d','r5e','r5f'];L=[72,78,66,84,81,90];t=np.cumsum([0]+L)
        T=[Scrim(150,520,0,72,.4),S_(96,235,2,71,'تخيّل ترجع تطلع','لكل مشوار بنفسك!'),Scrim(150,480,t[1],t[2],.55),S_(112,240,t[1]+8,t[2]-6,'ليش تتعب حالك؟'),Scrim(120,480,t[4]+16,t[5],.5),S_(124,250,t[4]+22,t[5]-1,'*مشوارك علينا',style='slam',st=6),Scrim(100,600,t[5]+16,t[6]+99,.8),S_(100,235,t[5]+18,t[5]+52,'ونسيت الخبز؟ *جبناه!',style='slam',st=4),S_(76,215,t[5]+54,t[6]+99,'الخبز وقع بالريل… *لمحته؟',st=3),Pill(195,t[5]+38,False)];return c,L,T,dict(bloom=.45,sat=1.05)
def ads(n):
    """paid cuts: shorter, message first, one ask"""
    if n=='ADA':
        c=['r1a@50','r1b','r1c','r1e','r1f'];L=[106,96,66,54,102];t=np.cumsum([0]+L)
        T=[Scrim(210,640,0,102,.5),S_(168,290,1,40,'يا أهل','*التل!',style='slam',st=3),S_(118,300,44,102,'تخيّلوها كلها','*بشنطة *وحدة'),S_(150,330,t[1]+4,t[1]+27,'*أكلك',style='slam'),S_(150,330,t[1]+40,t[1]+58,'*سهرتك',style='slam'),S_(150,330,t[1]+70,t[1]+96,'*حلوياتك',style='slam'),S_(118,300,t[3]+6,t[4]-2,'لباب بيتك',style='wipe'),Scrim(120,700,t[4]+20,t[5]+99,.75),S_(128,290,t[4]+24,t[5]+99,'توصيل','داخل *التل',style='slam',st=6),Scrim(1040,1760,t[4]+42,t[5]+99,.88),Pill(1250,t[4]+50)];return c,L,T,dict(bloom=.45,sat=1.04)
    c=['r2a','r2c@30','r2d','r2e','r2f'];L=[54,54,66,90,90];t=np.cumsum([0]+L)
    T=[Scrim(230,680,0,54,.5),S_(168,290,1,54,'جوعان','*هلق؟',style='slam',st=4),Scrim(1080,1720,t[1],t[2],.8),S_(124,1190,t[1]+3,t[2]-1,'لا تطلع.','*ابعت *رسالة.',style='rise',st=5),Scrim(200,1080,t[4],t[5]+99,.6),S_(128,270,t[4]+4,t[5]+99,'شو *عبالك','اليوم؟',style='slam',st=5),Pill(700,t[4]+26)];return c,L,T,dict(bloom=.5,sat=1.05)
PING=26  # frame inside r5d where the notification lands
def frame(n,i,ed):
    c,L,T,g=ed;k=0;j=i
    while j>=L[k]:j-=L[k];k+=1
    x=c[k].at(j);x=x+np.random.default_rng(i).random(x.shape[:2]+(1,),np.float32)/255-.5/255;g=dict(g)
    y=G(x,i,**g)
    if n=='R05' and k<4:
        q=1.0
        if k==3 and j>=54:
            # colour returns from the doorway
            r=np.sqrt(((E.xx-W/2)/W)**2+((E.yy-H*.55)/W)**2);R=1.5*((j-54)/26)**1.6;m=np.clip((r-R)/.16,0,1);rim=np.exp(-((r-R)/.07)**2)*min(1,(j-54)/6)*np.clip((80-j)/8,0,1);y=cold(y,m[...,None]);y+=rim[...,None]*np.array([.03,.26,.75],np.float32)*.8
        else:y=cold(y,q)
    # one-frame punch on hard cuts for the fast reels
    if j<4 and k and n in('R03','R04'):y=y+ (4-j)/4*.05
    if n=='R02' and k==2 and j>76:y=y*(1-(j-76)/8*1)+np.array([.10,.39,.93],np.float32)*((j-76)/8)
    if n=='R02' and k==3 and j<7:y=y*(j/7)+np.array([.10,.39,.93],np.float32)*(1-j/7)
    for t in T:t.draw(y,i)
    return (np.clip(y,0,1)*255+.5).astype(np.uint8)
NAMES={'R01':'REEL-01_التل-بين-إيديك','R02':'REEL-02_جوعان-ومالك-خلق','R03':'REEL-03_قصة-هالدراجة','R04':'REEL-04_حلويات-عام','R05':'REEL-05_لو-اختفت-البرايا'}
EN={'R01':'REEL-01_altall-between-your-hands','R02':'REEL-02_hungry-and-lazy','R03':'REEL-03_the-bike-story','R04':'REEL-04_sweets-general','R05':'REEL-05_a-day-without-albaraya','ADA':'AD-A_awareness','ADB':'AD-B_whatsapp'}
def enc(out,wav,fps=30,crf=17):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i',wav,'-af','loudnorm=I=-14:TP=-2.5:LRA=11','-c:v','libx264','-preset','medium','-crf',str(crf+2),'-maxrate','14M','-bufsize','24M','-profile:v','high','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
if __name__=='__main__':
    n=sys.argv[1];c,L,T,g=ads(n) if n[0]=='A' else edl(n);ed=(Lazy(c),L,T,g)
    if len(sys.argv)>2:
        for i in map(int,sys.argv[3:]):cv2.imwrite(f'{P}stills/c{n}_{i:03d}.jpg',cv2.resize(frame(n,i,ed),(405,720),interpolation=cv2.INTER_AREA))
        sys.exit()
    p=enc(f'{P}out/{EN[n]}.mp4',f'{P}wav/{n}.wav')
    for i in range(sum(L)):p.stdin.write(frame(n,i,ed).tobytes())
    p.stdin.close();p.wait();print(n,sum(L)/30)
