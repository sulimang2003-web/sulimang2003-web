"""Original score + SFX, synthesised from scratch (numpy). No samples, no third-party audio."""
import numpy as np,sys,wave
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;F=24;rg=np.random.default_rng(7)
T=lambda d:np.arange(int(d*SR))/SR
def filt(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x)
    if hi:x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x)
    return x
noise=lambda d:rg.standard_normal(int(d*SR))
def env(n,a,r,p=1):
    e=np.ones(n);a=int(a*SR);r=int(r*SR)
    if a:e[:a]=np.linspace(0,1,a)**p
    if r:e[-r:]*=np.linspace(1,0,r)**p
    return e
class Mix:
    def __init__(s,frames):s.n=int(frames/F*SR);s.b=np.zeros((s.n,2));s.w=np.zeros((s.n,2))
    def add(s,x,f,g=1,pan=0,wet=0):
        i=int(f/F*SR)
        if i<0:x=x[-i:];i=0
        x=x[:max(0,s.n-i)]
        if not len(x):return
        st=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*g*1.414;s.b[i:i+len(x)]+=st;s.w[i:i+len(x)]+=st*wet
    def out(s,path,rt=2.4):
        t=T(rt);ir=np.stack([filt(noise(rt)*np.exp(-t*3.2),250,6500) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));W=np.stack([fftconvolve(s.w[:,k],ir[:,k])[:s.n] for k in(0,1)],1)
        x=s.b+W*.55;x=x-x.mean(0);x=np.tanh(x*1.0);x=x/np.abs(x).max()*.89
        q=int(.012*SR);x[:q]*=np.linspace(0,1,q)[:,None];q=int(.06*SR);x[-q:]*=np.linspace(1,0,q)[:,None]
        w=wave.open(path,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
def sub(f0,f1,d,dec=3):t=T(d);f=f1+(f0-f1)*np.exp(-t*7);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*dec)
def boom(d=2.2):return sub(120,34,d,2)*1.0+filt(noise(d)*np.exp(-T(d)*9),None,900)*.6
def kick():return sub(170,46,.4,11)+filt(noise(.4)*np.exp(-T(.4)*300),1500)*.15
def whoosh(d,up=.6,lo=300,hi=5000):
    n=int(d*SR);x=noise(d);t=np.linspace(0,1,n);e=np.where(t<up,(t/up)**2.5,((1-t)/(1-up))**1.6);a=filt(x,lo,hi*.35)*(1-e)+filt(x,lo*2,hi)*e;return a*e
def riser(d,f=110):t=T(d);u=t/d;return (np.sin(2*np.pi*np.cumsum(f*2**(u*2))/SR)*.3+filt(noise(d),900)*.35)*u**2.5
def saw(f,t,n=14):return sum(np.sin(2*np.pi*f*k*t+k*k)/k for k in range(1,n) if f*k<9000)
def pad(fs,d,hi=1400,a=.6,r=.8):
    t=T(d);x=sum(saw(f*(1+q),t,10) for f in fs for q in(-.0035,.0031));return filt(x,60,hi)*env(len(t),a,min(r,d*.5))/len(fs)*.5
def pluck(f,d=.9,b=.996):
    N=int(SR/f);buf=rg.uniform(-1,1,N);buf=np.convolve(buf,[.25,.5,.25],'same');n=int(d*SR);o=np.empty(n)
    p=0
    while p<n:
        m=min(N,n-p);o[p:p+m]=buf[:m];p+=N;buf=b*.5*(buf+np.roll(buf,1))
    return o*env(n,.001,.15)
def bell(f,d=2):t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*2.2)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*4)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*7))
def rain(d):
    x=filt(noise(d),700,7500)*.28;n=len(x)
    for _ in range(int(d*170)):
        i=rg.integers(0,max(1,n-900));k=np.arange(700)/SR;x[i:i+700]+=np.sin(2*np.pi*rg.uniform(1400,5200)*k)*np.exp(-k*260)*rg.uniform(.05,.4)
    return x+filt(noise(d),None,260)*.5
def engine(rpm):  # rpm array per sample; single-cylinder firing pulses
    ph=np.cumsum(rpm/120)/SR;p=ph%1;x=np.exp(-p*9)*np.sin(2*np.pi*p*5.5)+.5*np.exp(-((p*2)%1)*7)*np.sin(2*np.pi*p*11);x+=.35*np.sin(2*np.pi*ph*2)+.35*filt(noise(len(rpm)/SR)[:len(rpm)],80,1200)*np.exp(-p*5);return np.tanh(filt(x,38,2300)*1.9)
def click(f=2600):t=T(.03);return np.sin(2*np.pi*f*t)*np.exp(-t*260)+filt(noise(.03),2000)*np.exp(-t*400)
def thud():return sub(140,52,.5,9)+filt(noise(.5)*np.exp(-T(.5)*35),120,1700)*.9
def squish():t=T(.16);return filt(noise(.16),500,3800)*np.exp(-t*24)*(.6+.4*np.sin(2*np.pi*38*t))+sub(150,70,.16,18)*.6
def crisp():
    x=np.zeros(int(.2*SR))
    for _ in range(26):i=rg.integers(0,len(x)-400);x[i:i+300]+=filt(noise(300/SR),2500)*np.exp(-np.arange(300)/60)*rg.uniform(.2,1)
    return x
def r01():
    N=304;m=Mix(N);D=90+90;L=D+30
    m.add(rain(20/F+.05)*env(int((20/F+.05)*SR),0,.04),0,.95);m.add(engine(np.full(int(.5*SR),0)+1),0,0)
    m.add(whoosh(.55,.93,400,8000),20-12,.8,0,.3);m.add(boom(3),20,1.05,0,.35)               # the stop
    t=T(6.8);g=(np.sin(2*np.pi*1318.5*t)+.7*np.sin(2*np.pi*1322*t)+.5*np.sin(2*np.pi*1975.5*t))*env(len(t),1,2.5)*.055;m.add(g,22,1,0,.9)
    for i,(f,n) in enumerate([(30,1318),(39,1568),(52,1975),(61,1175),(74,1760),(84,2093)]):m.add(bell(n,2.2),f,.10,(-1)**i*.6,1)
    for f in(36,41,60,65,84,89,108,113,132,137):m.add(sub(72,44,.3,14),f,.6)                  # heartbeat
    m.add(pad([110,164.8,220,261.6],7.2,700,2.4,1.2),44,.55,0,.4)
    d=5.0;n=int(d*SR);u=np.linspace(0,1,n);e=u**2.6*(u<.76)+(u>=.76)*(.49*np.exp(-(u-.76)*9));dop=np.where(u<.76,1.05,1.05-.16*np.clip((u-.76)/.06,0,1));m.add(engine((2300+1300*u)*dop)*e,90-14,1.35,0,.25);m.add(whoosh(1.3,.62,200,6000),90+62,.8,.3,.3)
    m.add(riser(30/F,150),L-30,.4,0,.3);m.add(thud(),L,1.1,0,.2);m.add(boom(2.4),L,.8,0,.3)   # time restarts
    x=rain((N-L)/F);m.add(x*env(len(x),.02,.3),L,.52)
    for i,(c) in enumerate([[130.8,196,261.6,329.6],[174.6,220,261.6,349.2]]):m.add(pad(c,2.9,1700,.25,1.4),L+4+i*46,.75,0,.35)
    for i,n in enumerate([523.3,659.3,784,1046.5,784,1174.7,1046.5]):m.add(pluck(n/2,1.6),L+16+i*9,.45,(-1)**i*.35,.5)
    t=T(1.0);m.add(filt(np.sign(np.sin(2*np.pi*np.cumsum(46+22*np.sin(t*5))/SR)),500,1500)*env(len(t),.2,.4)*.05,L+17,.7,.2,.5);m.out('r01.wav')
def r03():
    N=302;m=Mix(N);H=152
    for f in(3,5,8):m.add(click(),f,.7,0,.35);m.add(np.sin(2*np.pi*120*T(.08))*env(int(.08*SR),.002,.05),f,.35)
    m.add(np.sin(2*np.pi*50*T(1.1))*.2+np.sin(2*np.pi*100*T(1.1))*.08,8,.5);n=int(1.4*SR);u=np.linspace(0,1,n);m.add(engine(500+3900*np.clip(u*5,0,1)*np.exp(-u*1.5))*env(n,.01,.5),24,1.0,0,.2);m.add(boom(2),24,.9,0,.3)
    bt=14 # frames per beat ~103bpm, cuts every 28
    for i in range(int((N-40)/bt)):
        f=40+i*bt;m.add(kick(),f,.95)
        if i%2:m.add(filt(noise(.16)*np.exp(-T(.16)*34),900,8000),f,.42,0,.25)
        for k in range(4):m.add(filt(noise(.05)*np.exp(-T(.05)*110),7000),f+k*bt/4,.16 if k%2 else .09,.3)
        t=T(bt/F*.95);nt=[55,55,65.4,49,55,55,73.4,82.4][i%8];m.add(filt(saw(nt,t,20)*np.exp(-((t*F/(bt/4))%1)*2.2),45,420+260*(i%4)),f,.42)
    for k,f in enumerate((40,68,96,124)):m.add(whoosh(.5,.7,500,9000),f-8,.7,(-1)**k*.5,.2);m.add(bell([220,261.6,293.7,329.6][k],1.4),f,.18,0,.6);m.add(filt(noise(.25)*np.exp(-T(.25)*22),200,2500),f,.5,0,.4)
    m.add(thud(),124+15,.9);m.add(click(1500),124+16,.9);m.add(riser(28/F,82),H-28,.5,0,.2);m.add(boom(3),H,1.2,0,.35)
    n=int(3.2*SR);u=np.linspace(0,1,n);m.add(engine(3600-2500*u**.6)*env(n,.1,1.6),H,.62,0,.2);m.add(pad([110,164.8,220,329.6],6.2,1500,1.0,1.5),H,.7,0,.4);m.add(boom(1.8),H+82,.75,0,.4);m.add(np.sin(2*np.pi*100*T(2.5))*env(int(2.5*SR),.01,1),H+82,.05)
    for i,nn in enumerate([440,523.3,659.3,587.3]):m.add(bell(nn,2.4),H+84+i*14,.14,(-1)**i*.4,.9)
    m.out('r03.wav')
def r06():
    N=312;m=Mix(N);M=96;B=156;S=261
    for f,g in((2,.5),(8.7,.8),(11,.7),(18,1.1)):m.add(thud(),f,g,0,.2)
    m.add(riser(1.0,120),0,.45,0,.3);m.add(boom(2.4),24,1.1,0,.35);m.add(whoosh(1.4,.18,250,7000),23,.9,0,.4)
    for i in range(14):m.add(bell(1046.5*2**([0,3,7,10,12,15,19][i%7]/12),1.6),25+i*1.6,.07,rg.uniform(-.8,.8),1)
    # playful hijaz pizzicato, 128 bpm-ish: 11.25 frames per beat
    b=11.25;sc=[0,1,4,5,7,8,10,12];mel=[0,2,4,5,4,2,1,0,4,5,7,5,4,2,1,2];f=36;i=0
    while f<S-8:
        quiet=M<=f<B
        m.add(pluck(293.7*2**(sc[mel[i%16]]/12),.7),f,.62 if not quiet else .34,(-1)**i*.35,.25)
        if i%2==0:m.add(kick(),f,.72 if not quiet else .5);m.add(pluck(73.4*2**([0,0,5,1][(i//8)%4]/12),.8,.992),f,.8)
        else:m.add(filt(noise(.1)*np.exp(-T(.1)*55),1800,9000),f,.25,.2,.2)
        m.add(filt(noise(.03)*np.exp(-T(.03)*180),6500),f+b/2,.18,-.3);f+=b;i+=1
    for k in range(7):
        q=M+6+k*4.2+9;m.add(whoosh(.3,.85,600,7000),q-7,.3,(-1)**k*.4);m.add(crisp() if k in(1,5,6) else squish(),q,1.0,(-1)**k*.15,.1);m.add(sub(110,60,.2,14),q,.45)
    m.add(boom(1.5),M+6+25+9,.7,0,.25);m.add(whoosh(.5,.6),B-6,.6,-.4,.2)
    m.add(whoosh(2.3,.92,200,8000),S-50,1.0,0,.3);m.add(riser(2.0,98),S-48,.45,0,.2);m.add(thud(),S,1.4,0,.3);m.add(boom(2),S,.9,0,.4);m.add(click(1300),S+3,.8)
    for i,n in enumerate([587.3,740,880,1174.7]):m.add(pluck(n,1.6),S+12+i*4,.5,(-1)**i*.3,.6)
    m.add(pad([146.8,220,293.7,370],2.0,1600,.15,1),S+12,.5,0,.4);m.out('r06.wav')
if __name__=='__main__':{'1':r01,'3':r03,'6':r06}[sys.argv[1]]()
