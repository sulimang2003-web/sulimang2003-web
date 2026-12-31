"""28 week-one stories. python3 stories27.py static OUT | anim OUT [ids] | prev"""
import sys,glob;from ty import *;import cutter as C;from plan import W1
W,H=1080,1920
def plate(m,sh,f=0):
    a=P+f'plates/{m}_{sh}_{f:03d}.png';b=P+f'stills/{m}_{sh}_{f:03d}.png'
    if os.path.exists(a):return Image.open(a).convert('RGB')
    if os.path.exists(b):return Image.open(b).convert('RGB').resize((W,H),3)
    c=sorted(glob.glob(P+f'plates/{m}_{sh}_*.png')+glob.glob(P+f'stills/{m}_{sh}_*.png'));return Image.open(c[-1]).convert('RGB').resize((W,H),3)
G=lambda im,**k:finish(im,**k);std=dict(bloom=.0,fix=0,vig=.10,grain=.007)
HL=lambda im,y,ls,sz,base=WW,sh=.45,lead=1.36:[words(im,W/2,y+i*sz*lead,L(l,base),sz,900,sh,'c') for i,l in enumerate(ls)]
def mark(im,name='logo_white',y=1500,h=150):logo(im,name,h,(W/2,y))
def s2():
    im=G(plate('st','bagp'),**std);HL(im,300,['نحن البرايا','دليفري.'],150,WW,.12);HL(im,1375,['منجيبلك طلبك','لباب بيتك بالتل.'],66,WW,.1,1.4);return im
def s4():im=grad(G(plate('st','vorder')),0,.34,.6);HL(im,270,['كل الحكاية','*رسالة'],150);return im
def s5():im=G(plate('st','bfast'),**std);HL(im,270,['فطورك','*اليوم؟'],150,CH,0);HL(im,1250,['خبز، لبنة، زيتون، وشاي.'],56,CH,0);return im
def s7():
    a=G(plate('st','shaw'),**std);b=G(plate('st','pizz'));x=np.asarray(a.resize((W,H))).astype(np.float32);A=np.roll(x,-160,0);B=np.roll(np.asarray(b).astype(np.float32),330,0);yy,xx=np.mgrid[0:H,0:W];m=np.clip((yy-(960+(xx-W/2)*-.22))/2,0,1)[...,None];im=Image.fromarray((A*(1-m)+B*m).astype(np.uint8));HL(im,265,['شاورما'],150,WW,.1);HL(im,1440,['بيتزا؟'],128);r=132
    d=ImageDraw.Draw(im);d.ellipse((W/2-r,960-r,W/2+r,960+r),fill=DK);words(im,W/2,960-62,[('ولا',WW)],92,900,0,'c');return im
def s11():im=grad(G(plate('st','sign')),0,.3,.5);HL(im,270,['خمّن اسم *المحل'],112);return im
def s12():im=grad(G(plate('st','ringp')),0,.3,.5);HL(im,270,['اطلب *من *هون'],116);return im
def s14():
    im=G(plate('st','steps'),**std);HL(im,270,['كيف بتطلب؟'],136,CH,0)
    for n,t,y in (('1','ابعتلنا شو بدك',640),('2','حدد موقعك',850),('3','استنى طلبك',1115)):text(im,(918,y-30),n,110,900,OR,'ra');words(im,820,y+4,L(t,CH),45,800,0,'r')
    return im
def s15():im=grad(G(plate('st','topd')),0,.45,.25);HL(im,770,['شو أحلى مطعم','*بالتل؟'],80,WW,.7);return im
def s18():im=G(plate('st','lunch'),**std);HL(im,270,['غداك','*اليوم'],170,CH,0);HL(im,1290,['برغر، بطاطا، ومشروب'],58,CH,0);return im
def s20():
    x=np.asarray(plate('st','msg'));im=grad(G(Image.fromarray(np.concatenate([np.repeat(x[:1],150,0),x[:-150]]))),0,.3,.5);HL(im,255,['انسخها *وابعتلنا ياها'],88);T=['مرحبا، بدي أطلب:','من محل:','العنوان:','ملاحظات:'];d=ImageDraw.Draw(im);x1=775;y=920
    d.rounded_rectangle((315,y,x1,y+470),34,fill=OR)
    for i,t in enumerate(T):text(im,(x1-34,y+38+i*108),t,42,700,WW,'ra');i and d.line((350,y+92+i*108,x1-34-F(42,700).getlength(t,direction='rtl')-18,y+92+i*108),fill=(255,205,170),width=3)
    return im
def s22():im=grad(G(plate('st','vgiant')),0,.42,.4,(8,14,30));im=grad(im,.68,1,.55,(10,8,7),False);HL(im,265,['توصيل طلبات'],118);HL(im,430,['داخل *التل'],150);return im
def s23():im=grad(G(plate('a3','click',50)),0,.4,.55);HL(im,245,['كيف كانت','آخر طلبية؟'],112,WW,.5,1.3);return im
def s26():im=grad(G(plate('a4','cut',44)),0,.4,.5);HL(im,270,['بعد الغدا؟','*قطعة *حلو'],104);return im
def s27():im=grad(G(plate('a3','track',47)),0,.45,.6);HL(im,235,['أي محل بدكم','*نجيبلكم منه؟'],90,WW,.5,1.3);return im
ST={2:s2,4:s4,5:s5,7:s7,11:s11,12:s12,14:s14,15:s15,18:s18,20:s20,22:s22,23:s23,26:s26,27:s27}
# ---- animated
T_=C.S_;SC=C.Scrim
def A(n):
    """segments [(clip,a,b,out)] in clip frames ; overlays ; music"""
    return {1:([('s_dawn',0,149,165)],[SC(230,620,0,999,.35),T_(120,290,6,999,'صباح الخير','يا أهل *التل')],'calm'),
    3:([('s_boom',0,119,168)],[SC(120,430,0,999,.75),T_(108,230,4,999,'شو *عبالك اليوم؟',style='slam')],'groove'),
    6:([('s_bmac',0,74,150)],[SC(200,620,0,999,.4),T_(130,270,70,999,'اسمع صوت','*الجوع',style='slam')],'hits'),
    8:([('r1c',0,65,150)],[SC(200,620,0,999,.45),T_(122,270,10,999,'جهّزنا الشنطة.','ناقصها *طلبك.')],'build'),
    9:([('s_coffee',0,149,165)],[SC(200,620,0,999,.3),T_(128,270,8,999,'قهوتك','علينا *نجيبها')],'calm'),
    10:([('r4c',0,59,96),('r4b',6,65,78)],[SC(200,620,0,999,.45),T_(122,270,6,92,'ممنوع الاقتراب'),T_(150,270,98,999,'بلا *شوكة',style='slam')],'groove'),
    13:([('r3f',0,59,96),('r1d',0,47,66)],[SC(1200,1700,0,999,.55),T_(150,1330,10,999,'*بالطريق…',style='wipe')],'build'),
    16:([('r1e',0,53,78),('r2d',8,65,90)],[SC(200,560,86,999,.4),T_(150,290,92,999,'وصل *طلبك',style='slam')],'groove'),
    17:([('r2a',0,59,90),('r2b',0,53,80)],[SC(200,640,0,999,.5),T_(92,280,6,86,'من الكنبة للباب:','*5 *خطوات'),T_(130,290,94,999,'الإحساس:','*سفر',style='slam')],'comic'),
    19:([('CYC',0,0,240)],[T_(118,270,2,999,'*وقّف الشاشة'.replace('*',''),'وشوف شو غداك')],'groove'),
    21:([('MK',0,0,195)],[SC(-500,640,0,999,.5),T_(140,280,8,72,'من هيك…'),T_(170,270,108,999,'*لهيك.',style='slam')],'build'),
    24:([('r2e',52,89,60),('r2f',0,77,96)],[SC(200,600,0,999,.45),T_(122,270,8,999,'إنت خليك','*محلّك…')],'groove'),
    25:([('r1a',50,155,180)],[SC(200,620,0,999,.35),T_(130,280,8,999,'*جمعة *مباركة','يا أهل التل')],'calm'),
    28:([(q,a,a+17,18) for q,a in (('r1a',110),('r2b',20),('r3g',60),('r4c',14),('r5b',30),('r1f',60),('r4a',40),('r5e',30))]+[('PL:st:bagopen',0,0,75)],[SC(130,460,0,144,.6),T_(136,235,4,140,'أسبوعنا *سوا'),T_(120,280,150,999,'والجاي أحلى',style='slam')],'montage')}[n]
_c={}
def clip(n):
    if n not in _c:_c.clear();_c[n]=C.Clip(n)
    return _c[n]
_p={}
def pl(k,fn):
    if k not in _p:_p[k]=np.asarray(fn()).astype(np.float32)[...,::-1]/255
    return _p[k]
def zoom(x,z,cx=.5,cy=.5):
    M=np.float32([[z,0,W*cx*(1-z)],[0,z,H*cy*(1-z)]]);return cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def fr(n,i):
    S,O,_=A(n);k=0;j=i
    while j>=S[k][3]:j-=S[k][3];k+=1
    q,a,b,N=S[k]
    if q=='CYC':
        u=j//4%6;x=pl(('c',u),lambda:G(plate('st','cycle',u*3),**std));x=zoom(x,1.02-.02*min(1,(j%4)/2),.5,.6)
    elif q=='MK':
        A_=pl('clay',lambda:G(plate('st','mkclay'),bloom=0,fix=0));B=pl('fin',lambda:G(plate('st','mkfin')));z=1.0+.08*j/195;t=np.clip((j-66)/42,0,1);t=t*t*(3-2*t);X=W*1.2-t*W*1.42;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);e=xx+(yy-H/2)*.18-X;m=np.clip(e/3,0,1)[...,None];x=zoom(A_,z)*(1-m)+zoom(B,z)*m;x=x+np.exp(-(e/14)**2)[...,None]*np.array([.12,.42,1],np.float32)*(0<t<1)
    elif q.startswith('PL:'):
        _,m_,s_=q.split(':');x=pl(q,lambda:G(plate(m_,s_),**std));x=zoom(x,1.05-.05*C.eo(j/30))
    else:x=C.G(clip(q).at(a+(b-a)*j/(N-1)),i,bloom=.5,sat=1.05)
    x=x.copy()
    for t in O:t.draw(x,i)
    return (np.clip(x,0,1)*255+.5).astype(np.uint8),i
def total(n):return sum(s[3] for s in A(n)[0])
def music(kind,N,path):
    import snd as S;m=S.Mix(N);f=S.n2f;d=N/30
    if kind=='calm':
        for i,c in enumerate([(50,57,62,66),(47,54,62,66),(43,55,59,62),(45,57,61,64)]):m.add(S.pad([f(x) for x in c],2.4,1500,.5,.9),i*48-4,.5,0,.5)
        S.seqp(m,[74,None,78,81,None,86,81,None,78,None,74,78,None,83,81,None]*2,2,10,.26,1.4,.4,.6)
    elif kind in('groove','montage'):
        S.beat(m,0,N-10,13.2 if kind=='groove' else 9,.8,.18,.34,[38,None,38,50,39,None,38,45]);S.seqp(m,[74,None,75,78,79,78,75,74,72,None,74,75,74,None,69,None]*3,1,6.6 if kind=='groove' else 4.5,.36,.6,.3,.25)
        if kind=='montage':
            for i in range(8):m.add(S.boom(.6),i*18,.45);m.add(S.whoosh(.25),i*18-5,.25)
            m.add(S.boom(2),148,.8,0,.4)
    elif kind=='build':
        m.add(S.pad([f(x) for x in(38,50,57,62)],d,900,.5,1),0,.5,0,.4);m.add(S.riser(2.2,110),20,.4);t=86;m.add(S.boom(2.2),t,.9,0,.4);m.add(S.thud(),t,.8);S.seqp(m,[62,65,69,74,77,81]*4,4,7,.24,.9,.4,.4)
    elif kind=='hits':
        for t in np.arange(6,36,4.2)*2.0*30/30:m.add(S.squish(),t+16,.8);m.add(S.kick(),t+16,.7);m.add(S.crisp(),t+17,.25)
        S.beat(m,86,N-8,13,.8,.18,.3,[38,None,38,45])
    elif kind=='comic':S.seqp(m,[50,None,62,None,57,None,62,63]*3,2,8,.5,.45,.2,.1);m.add(S.whoosh(1.4,.3,150,2500),88,.7,0,.4);m.add(S.boom(1.6),96,.6,0,.4)
    S.motif(m,N-40,.4);m.out(path)
name=lambda n:f'S{n:02d}_D{(n-1)//4+1}'
def render(n,out,post=''):
    N=total(n);w=P+f'wav/S{n:02d}.wav';music(A(n)[2],N,w);p=C.enc(f'{out}/{name(n)}.mp4',w,30,18)
    for i in range(N):p.stdin.write(fr(n,i)[0].tobytes())
    p.stdin.close();p.wait();cv2.imwrite(f'{out}/thumb_{name(n)}.jpg',fr(n,int(N*.72))[0],[1,90]);print(name(n),N/30,flush=True)
if __name__=='__main__':
    o=sys.argv[2];os.makedirs(o,exist_ok=True)
    if sys.argv[1]=='static':
        for n in (map(int,sys.argv[3:]) if len(sys.argv)>3 else ST):ST[n]().save(f'{o}/{name(n)}.png',optimize=True)
    elif sys.argv[1]=='anim':
        for n in map(int,sys.argv[3:]):render(n,o)
    else:
        for a in sys.argv[3:]:n,i=map(int,a.split(':'));cv2.imwrite(f'{o}/p{n:02d}_{i}.jpg',fr(n,i)[0])
