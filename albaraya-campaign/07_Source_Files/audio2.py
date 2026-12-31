"""Phase-2 scores. Same from-scratch synth kit as audio.py; one distinct sound world per reel."""
import os;P=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(P+'audio.py').read().split('def r01():')[0])
def dum():return sub(150,62,.45,8)+filt(noise(.45)*np.exp(-T(.45)*60),80,700)*.5
def tek():return filt(noise(.12)*np.exp(-T(.12)*55),1800,9000)*.9+np.sin(2*np.pi*520*T(.12))*np.exp(-T(.12)*70)*.5
def harps(f,d=1.4):t=T(d);return (pluck(f,d,.9985)*.7+pluck(f*2,d,.997)*.45+filt(noise(d)*np.exp(-t*500),3000)*.25)
def ther(fs,d,v=.012,a=.12):
    """gliding theremin through (time,freq) points"""
    t=T(d);p=np.array(fs,float);f=np.exp(np.interp(t,p[:,0],np.log(p[:,1])));f*=1+v*np.sin(2*np.pi*5.6*t)*np.minimum(t*2,1);ph=2*np.pi*np.cumsum(f)/SR;return (np.sin(ph)+.28*np.sin(2*ph)+.12*np.sin(3*ph))*env(len(t),a,min(.3,d*.3))
def blip(f=1250,d=.09):t=T(d);return np.sin(2*np.pi*f*t)*env(len(t),.004,.05)
def clunk():return sub(210,90,.25,16)+filt(noise(.25)*np.exp(-T(.25)*40),500,3500)*.8+bell(840,.25)*.2
def hum(f,d):t=T(d);return sum(np.sin(2*np.pi*f*k*t)/k for k in(1,2,3,5))*env(len(t),.05,.1)
def door():t=T(1.0);return filt(np.sign(np.sin(2*np.pi*np.cumsum(46+22*np.sin(t*5))/SR)),500,1500)*env(len(t),.2,.4)*.05
def r11():
    N=304;m=Mix(N);A=84;L=138;K=L+62
    m.add(pad([55,110,164.8,246.9],6.6,520,1.5,1.2),0,.9,0,.6)
    for i,(f,n) in enumerate([(8,493.9),(26,659.3),(46,739.99),(66,493.9),(92,587.3),(118,659.3)]):m.add(bell(n,3.4),f,.16,(-1)**i*.6,1)
    for f in(4,40,76,112):t=T(1.5);m.add(filt(noise(1.5),350,1500)*np.sin(np.pi*t/1.5)**2*.32,f,.6,.1,.1)        # breathing in the helmet
    for f,p in((56,900),(60,900),(65,1100)):m.add(blip(p,.05),f,.25,.2,.2)
    m.add(blip(1320,.08),A+12,.4);m.add(blip(1760,.12),A+14,.4);m.add(blip(900,.05),A+25,.3);m.add(blip(1320,.08),A+38,.4);m.add(blip(1760,.14),A+40,.45,0,.4)
    n=int(64/F*SR);u=np.linspace(0,1,n);x=filt(noise(64/F),None,420)*1.8+filt(noise(64/F),500,2600)*.35;m.add(x*(.10+.9*u**2.2),L,.95,.2,.25);m.add(riser(62/F,82.4),L,.32,0,.4)
    m.add(boom(3),K,1.1,0,.4);m.add(clunk(),K+1,.7,0,.3);m.add(whoosh(1.3,.12,150,3000),K,.6,0,.4);m.add(clunk(),K+12,.5,.2,.3);m.add(whoosh(.8,.4,400,5000),K+12,.35)
    m.add(pad([110,164.8,220,277.2,329.6],4.6,1900,.5,1.6),K+10,.85,0,.5)
    for i,q in enumerate([440,554.4,659.3,880,1108.7,1318.5,880,1108.7,1318.5,1760]):m.add(pluck(q/2,2.4,.999),K+16+i*7,.42,(-1)**i*.4,.7);m.add(bell(q,2.5),K+18+i*7,.06,(-1)**i*-.5,1)
    m.out('r11.wav',3)
def r02():
    N=300;m=Mix(N);B=92;S=B+67;D=196
    m.add(hum(48,4.2)*.35,0,.8,0,.2);x=noise(4);t=T(4);m.add(filt(x,200,900)*(.6+.4*np.sin(2*np.pi*7*t))*env(len(t),.02,.5),0,.32,0,.3);m.add(boom(2.4),0,.8,0,.3)
    m.add(ther([(0,392),(.5,392),(.9,587),(1.7,554),(2.2,466),(3.0,392),(3.7,311)],4.0),2,.34,-.15,.7)
    for i in range(8):m.add(pluck(98 if i%2 else 73.4,.6,.99),i*11.5,.55,0,.2);m.add(tek(),i*11.5+5.7,.10,.4,.4)
    m.add(clunk(),B+8,.9);m.add(whoosh(1.0,.3,200,6000),B+8,.8,0,.3);m.add(sub(60,190,.9,1.4),B+12,.7)     # orange answers
    m.add(ther([(0,392),(.35,880),(.6,700),(1.5,120)],1.6,.03),B+22,.36,0,.5);m.add(whoosh(1.5,.93,250,8000),B+24,1.1,0,.3);m.add(thud(),S-9,.8);m.add(thud(),S,1.5,0,.3);m.add(boom(2),S,.9,0,.3);m.add(click(1300),S+2,.8)
    # baladi groove from the slam to the end: dum dum . tek dum . tek .
    q=5.6;f=S+8;i=0
    while f<N-6:
        k=i%8
        if k in(0,1,4):m.add(dum(),f,.85)
        if k in(3,6):m.add(tek(),f,.6,.25,.2)
        if k in(2,5,7):m.add(tek(),f,.18,-.3,.1)
        if k in(0,4):m.add(pluck([73.4,73.4,98,87.3][(i//8)%4],.7,.993),f,.7)
        if i>10 and k in(0,2,3,5,6):m.add(pluck(293.7*2**([0,1,4,5,4,1,0,-2][(i*3)%8]/12),.6),f,.42,-.2,.3)
        f+=q;i+=1
    m.add(ther([(0,300),(.3,240),(.7,330),(1.1,180)],1.3,.05),S+22,.26,.3,.5);m.add(whoosh(1.2,.7),S+34,.5,.5,.2)
    m.add(ther([(0,520),(.5,700),(1.0,620),(1.5,660)],1.7,.03),D+14,.2,-.4,.3);m.add(hum(96,2.4)*.25,D+46,.5);m.add(ther([(0,587),(.5,587),(1.0,880),(1.7,1175)],1.8,.02),D+58,.24,0,.4);m.add(door(),D+2,.6,.2,.4);m.out('r02.wav')
def r13():
    N=304;m=Mix(N);C=164;S=C+82
    # 3/4 baroque arpeggios, d minor
    ch=[[146.8,293.7,349.2,440],[110,277.2,329.6,440],[116.5,293.7,349.2,466.2],[98,293.7,392,466.2],[110,277.2,329.6,392],[146.8,293.7,349.2,440],[116.5,293.7,349.2,466.2],[110,277.2,329.6,440],[146.8,293.7,370,440],[146.8,370,440,587.3]]
    b=4.9;i=0
    while i*b<N-20:
        c=ch[min(i//6,9)];k=i%6;f=i*b;g=.55 if not C+22<f<C+32 else 0
        m.add(harps([c[0],c[1],c[2],c[3],c[2],c[1]][k]*(2 if k else 1),1.0),f,g*(1.15 if k==0 else .8),(-1)**k*.25,.35)
        if k==0:m.add(pad([c[0],c[0]*2],1.5,420,.05,.6),f,.5*(g>0),0,.4)
        if k in(0,3) and i>=12:m.add(ther([(0,c[3 if k==0 else 2]*2),(.55,c[3 if k==0 else 2]*2)],.6,.006,.08),f,.09*(g>0),.2,.8)
        i+=1
    m.add(hum(100,7.8)*.12,0,.45,0,.1)
    for f in(20,44,68):m.add(clunk(),f,.10,.6,.9)                                 # far footsteps in the hall
    for f in(84,124,164):m.add(whoosh(.5,.7,400,5000),f-9,.35,0,.4)
    m.add(sub(400,60,.5,5),C+23,.6,0,.4)                                        # lasers die
    x=filt(noise(.75),90,900)*env(int(.75*SR),.05,.2);m.add(x,C+30,1.0,0,.3);m.add(clunk(),C+46,.9,0,.4)
    m.add(ther([(0,120),(.75,75)],.8,.0)*.3,C+46,.7);m.add(whoosh(.8,.85,300,4000),C+64,.5);m.add(thud(),S,1.3,0,.4);m.add(boom(2.4),S,.8,0,.5);m.add(click(1300),S+2,.7)
    for j,q in enumerate([293.7,370,440,587.3,740,880]):m.add(harps(q,2.2),S+6+j*2.2,.55,(-1)**j*.3,.6)
    m.add(pad([73.4,146.8,220,370],2.3,1500,.1,1.2),S+6,.9,0,.5);m.out('r13.wav',3)
def clang(f=2100,d=.7):t=T(d);return sum(np.sin(2*np.pi*f*r*t+i)*np.exp(-t*(7+3*i))/(1+i*.4) for i,r in enumerate((1,1.51,2.27,2.93,4.1)))*.5+filt(noise(d)*np.exp(-t*120),4000)*.4
def whistle(p,d):
    t=T(d);q=np.array(p,float);f=np.exp(np.interp(t,q[:,0],np.log(q[:,1])))*(1+.010*np.sin(2*np.pi*5.8*t)*np.minimum(t*3,1));return (np.sin(2*np.pi*np.cumsum(f)/SR)+filt(noise(d),1200,3500)*.05)*env(len(t),.05,.18)
def brass(fs,d,b=1):
    t=T(d);x=sum(saw(f*(1+q),t,22) for f in fs for q in(-.004,0,.0045));e=np.minimum(t/.05,1)*np.exp(-t*.9);return np.tanh(filt(x,35,900)*e*.5+filt(x,900,3200)*e**3*.4*b)
def taiko():return sub(105,48,.9,5)*1.2+filt(noise(.9)*np.exp(-T(.9)*22),80,500)*1.1
def rotor(d,r=11.5):t=T(d);p=(t*r)%1;return filt(noise(d),60,900)*np.exp(-p*5)*.9+np.sin(2*np.pi*46*t)*np.exp(-p*7)*.6
def accord(fs,d):t=T(d);return filt(sum(saw(f*(1+q),t,9) for f in fs for q in(-.002,.003)),180,2600)*(1+.18*np.sin(2*np.pi*5*t))*env(len(t),.02,min(.12,d*.3))/len(fs)*.35
def vib_(f,d=1.6):t=T(d);return (np.sin(2*np.pi*f*t)+.25*np.sin(2*np.pi*f*4*t)*np.exp(-t*9))*np.exp(-t*2.2)*(1+.2*np.sin(2*np.pi*6*t))
def r07():
    N=296;m=Mix(N);A=90;C=166;L=C+16
    x=filt(noise(2.7),120,700)*(.5+.5*np.sin(2*np.pi*2.2*T(2.7)))**2*env(int(2.7*SR),.4,.8);m.add(x,2,.35,0,.1)
    for f in(10,24,37,52):m.add(squish(),f,.32,.2*(-1)**f)
    m.add(pad([73.4,110],7.0,420,1.2,.6),0,.55,0,.5)
    for f,n in((4,146.8),(34,174.6),(62,220),(92,146.8),(116,174.6),(140,220)):m.add(pluck(n,1.8,.998),f,.75,-.35,.6);m.add(pluck(n*1.004,1.8,.998),f+1,.4,.35,.6)
    m.add(whistle([(0,587),(.16,587),(.19,880),(.36,880),(.39,587),(.56,587),(.6,880),(1.6,880)],1.7),44,.34,.1,.9);m.add(whistle([(0,698),(.3,698),(.35,784),(.65,784),(.7,587),(1.5,587)],1.6),92,.32,.1,.9)
    for f in(47,55):m.add(whoosh(.5,.85,900,9000),f,.35,.5*(-1)**f)
    for i,t in enumerate((34,48,60)):m.add(clang(2100+300*i),A+t,.85,(-1)**i*.3,.5);m.add(whoosh(.25,.9,1500,9000),A+t-6,.4)
    m.add(taiko(),A+34,.5);m.add(taiko(),A+48,.6);m.add(taiko(),A+60,.75);m.add(whoosh(.8,.95,150,3000),L-18,.7);m.add(thud(),L,1.6,0,.25);m.add(boom(1.8),L,.8,0,.2)
    m.add(clang(1700,.5),L+9,.4,-.5,.3);m.add(clang(1500,.5),L+13,.4,.5,.3);m.add(clunk(),L+10,.6);b=5.2;f=L+18;i=0;P4=[[293.7,370,440],[293.7,370,440],[196,247,294],[220,277,330]]
    while f<N-10:
        c=P4[(i//6)%4]
        if i%3==0:m.add(pluck(c[0]/2,.7,.993),f,.95)
        else:m.add(accord(c,.17),f,.75,-.1,.2)
        if i%6 in(0,3,4,5):m.add(accord([[587,740,880,740][(i//3)%4]*(1 if i%6!=4 else 1.122)],.24),f,.55,.25,.3)
        f+=b;i+=1
    m.out('r07.wav')
def r04():
    N=300;m=Mix(N);A=92;I=A+64;C=178
    for f,c in((0,[36.7,55,73.4,110]),(46,[34.6,51.9,69.3,103.8]),(92,[32.7,49,65.4,98]),(128,[36.7,55,73.4,87.3])):m.add(brass(c,2.3),f,.62,0,.35);m.add(taiko(),f,1.0,0,.3)
    for i in range(27):
        f=i*5.75
        if i%8 in(3,5,6):m.add(taiko(),f,.42+.15*(i>16),(-1)**i*.4,.3)
        m.add(filt(noise(.05)*np.exp(-T(.05)*90),3000),f,.13,.3*(-1)**i)
    x=rotor(C/F);m.add(x*np.linspace(.55,.9,len(x)),0,.42,-.3,.05);x=rotor(C/F,10.7);m.add(x*np.linspace(.5,.85,len(x)),0,.38,.4,.05)
    for f in(A+14,A+28,A+44):t=T(1.0);m.add(filt(np.sign(np.sin(2*np.pi*np.cumsum(70+40*np.sin(t*4+f))/SR)),300,1300)*env(len(t),.2,.4)*.12,f,.9,.2,.5)
    m.add(riser(44/F,73.4),A+20,.5,0,.2);m.add(clang(900,1.2),A+58,.6,.4,.6);m.add(boom(3),I,1.35,0,.35);m.add(filt(noise(1.2)*np.exp(-T(1.2)*3.5),60,2500),I,.7,0,.3)
    f=C;m.add(bell(1318.5,1.6),C,.35,0,.6);m.add(engine(np.full(int(4.9*SR),1150.)+80*np.sin(T(4.9)*3)[:int(4.9*SR)])*env(int(4.9*SR),.2,.5),C+4,.26,-.3,.1);b=6.4;i=0;f=C+10
    while f<N-8:
        c=[[196,247,293.7],[220,261.6,329.6],[146.8,185,220],[196,247,293.7]][(i//4)%4];m.add(pluck(c[0]/2,.6,.993) if i%2==0 else sum(pluck(q,.35)[:int(.35*SR)] for q in c)*.5,f,.75,-.15,.2);m.add(tek(),f+b/2,.14,.4)
        if i%4!=3:m.add(vib_([784,988,880,740,880,987.8][i%6],.8),f,.18,.3,.4)
        f+=b;i+=1
    m.out('r04.wav')
def r05():
    N=302;m=Mix(N);A=82;B=118;C=156;O=C+36
    m.add(hum(50,6.5)*.2,0,.5,0,.1);b=5.8;f=0;i=0;bl=[82.4,82.4,98,82.4,110,116.5,110,98]
    while f<O:
        m.add(pluck(bl[i%8],.5,.990)*1.0+0,f,1.1,0,.08);m.add(filt(noise(.05)*np.exp(-T(.05)*100),7000),f+(b*.62 if i%2 else 0),.20,.35)
        if i%4==2:m.add(filt(noise(.14)*np.exp(-T(.14)*40),1500,8000),f,.28,-.2,.3)
        if i%8 in(0,3):m.add(kick(),f,.6)
        if i%16 in(4,6,7,12):m.add(vib_([329.6,311.1,293.7,466.2][[4,6,7,12].index(i%16)]*2,1.2),f,.22,.4,.6)
        f+=b;i+=1
    for f in(16,40,62):m.add(brass([164.8,196,233.1,293.7],.5,1.4),f,.24,0,.4)
    m.add(whoosh(.5,.8),A-9,.4);m.add(sub(200,900,.7,.6)*.25,A+9,.5);m.add(blip(1800,.05),A+26,.5);m.add(blip(2400,.12),A+28,.5,0,.2);m.add(whoosh(.5,.8),B-9,.4);m.add(sub(300,1100,.85,.5)*.25,B+4,.5);m.add(blip(1800,.05),B+26,.5);m.add(blip(2400,.12),B+28,.5,0,.2)
    m.add(clunk(),C+12,1.0,-.4,.3);m.add(clunk(),C+24,1.0,.4,.3);m.add(riser(12/F,164),C+25,.4);m.add(filt(noise(1.4)*np.exp(-T(1.4)*2.2),1500,9000),O+1,.35,0,.5)
    t=T(4.4);ah=sum(np.sin(2*np.pi*f*(1+.006*np.sin(2*np.pi*(5+.3*k)*t+k))*t+k)/(1+.15*k) for k,f in enumerate([329.6,415.3,493.9,659.3,830.6,987.8]));m.add(filt(ah,250,2800)*env(len(t),.9,1.3)*.12,O+2,1.2,0,.9);m.add(pad([82.4,164.8,207.7,246.9],4.5,1300,.7,1.4),O,.8,0,.5);m.add(boom(2),O+2,.5,0,.4)
    x=filt(noise(1.6),200,1200)*env(int(1.6*SR),.2,.4);m.add(x,C+62,.16);
    for j,q in enumerate([659.3,830.6,987.8,1318.5,1661,1975.5]):m.add(bell(q,2.4),C+66+j*6,.13,(-1)**j*.5,1)
    m.out('r05.wav')
def felt(f,d=2.4):t=T(d);x=sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.1+.75*k))/k**1.5 for k in range(1,7));return filt(x,None,2600)*np.minimum(t/.006,1)+filt(noise(d)*np.exp(-t*90),200,900)*.10
def music(f,d=1.8):t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*7)+.12*np.sin(2*np.pi*f*6.2*t)*np.exp(-t*16))
def knock(g=1):return (sub(190,95,.22,22)*1.2+filt(noise(.22)*np.exp(-T(.22)*70),250,2200)*1.2)*g
def rainy(d,lo=900,hi=9000):return filt(noise(d),lo,hi)*(.8+.2*np.sin(T(d)*1.3))
def strings(fs,d,a=.3,r=.6,hi=2200,trem=0):
    t=T(d);x=sum(saw(f*(1+q)*(1),t+.0009*np.sin(2*np.pi*5.4*t+q*900),14) for f in fs for q in(-.003,.0,.0035))/len(fs);x=filt(x,90,hi)*env(len(t),min(a,d*.45),min(r,d*.45));return x*((.55+.45*np.sin(2*np.pi*trem*t)) if trem else 1)*.4
def clap():t=T(.18);return filt(noise(.18)*(np.exp(-t*38)+.7*np.exp(-np.maximum(t-.012,0)*40)*(t>.012)),900,5000)
def r08():
    N=310;m=Mix(N);A=88;W=A+47;D=A+138;L=D+48
    x=rainy(N/F);t=T(N/F);k=np.interp(t*F,[0,A,W-14,W+8,D,D+20,N],[.9,.75,.75,.12,.10,.30,.22]);m.add(x*k[:len(x)],0,.20,0,.1);x=filt(noise(N/F),None,500);m.add(x*k[:len(x)],0,.22)
    m.add(engine(np.linspace(1700,2600,int(3.6*SR)))*env(int(3.6*SR),.1,.8),0,.30,.05,.1);m.add(sub(60,30,2.4,1.3)*.8+filt(noise(2.4)*np.exp(-T(2.4)*1.4),40,300)*.6,22,.6,-.3,.6)
    mel=[(0,440),(11,523.3),(22,493.9),(33,440),(44,392),(55,440),(77,329.6),(99,349.2),(110,440),(121,523.3),(132,587.3),(143,523.3),(154,493.9),(176,440)]
    for f,n in mel:m.add(felt(n),f+2,.42 if f<A else .52,.12,.55)
    for f,c in((0,[110,164.8,261.6]),(44,[98,146.8,246.9]),(88,[87.3,130.8,220]),(132,[82.4,123.5,207.7]),(176,[110,164.8,261.6])):
        for i,n in enumerate(c*2):m.add(felt(n,1.8),f+2+i*5.5,.30,-.2+.08*i,.5)
        m.add(strings(c,2.1,.6,.7,1300),f,.35,0,.6)
    # stove: soft crackle, kettle
    for f in sorted(rg.uniform(W,D+30,46)):m.add(filt(noise(.03)*np.exp(-T(.03)*rg.uniform(150,400)),800,6000),f,rg.uniform(.05,.22),-.45,.15)
    t=T(4.2);m.add(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,3,4.2],[1500,2100,2250]))/SR)*np.interp(t,[0,2,3.6,4.2],[0,.02,.05,0]),W+6,.7,-.45,.3);m.add(filt(noise(1.0)*np.exp(-T(1.0)*5),300,2500),W-14,.10)
    for i,f in enumerate((D-34,D-26,D-18)):m.add(knock(),f,.85,.25,.25)
    m.add(door(),D,.7,.2,.2);m.add(whoosh(1.0,.5,200,2400),D,.25)
    for f,c in((D+6,[87.3,174.6,261.6,349.2,440]),(D+38,[98,196,293.7,392,493.9]),(D+62,[130.8,196,329.6,392,523.3])):
        m.add(strings(c,2.8,.5,1.0,2600),f,.62,0,.6);[m.add(felt(n,2.2),f+i*2.7,.36,-.3+.15*i,.5) for i,n in enumerate(c)]
    m.add(whoosh(.35,.5,300,3000),L,.3);m.add(filt(noise(1.6),300,1500)*env(int(1.6*SR),.3,1.0),L+6,.10)
    for i,n in enumerate((784,1046.5,1318.5)):m.add(music(n,2),L+8+i*4,.22,.3,.7)
    m.out('r08.wav')
def r09():
    N=300;m=Mix(N);C=150;b=5.0;i=0;f=0
    H=[[261.6,329.6,392],[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7]]
    M=[1046.5,0,1318.5,1568,0,1318.5,1174.7,0,880,0,1046.5,1318.5,0,1174.7,1046.5,0,1396.9,0,1760,1568,0,1318.5,1396.9,0,1568,1318.5,1174.7,0,987.8,1174.7,0,0]
    while f<N-6:
        c=H[(i//8)%4];g=1.0 if f<C-6 else (0 if f<C+16 else .85)
        if g:
            if M[i%32]:m.add(music(M[i%32]),f,.34*g,.25,.5)
            m.add(pluck(c[i%3]*(1 if i%2 else .5),.7,.992),f,.42*g,-.25,.25)
            if i%4==0:m.add(pluck(c[0]/4,1.0,.995),f,.8*g);m.add(kick(),f,.42*g)
            if i%4==2:m.add(clap(),f,.24*g,.1,.25)
            m.add(filt(noise(.04)*np.exp(-T(.04)*110),7500),f,.10*g,.4)
            if i%8==0:m.add(strings([q*2 for q in c],1.7,.2,.5,3000),f,.34*g,0,.6)
        f+=b;i+=1
    x=engine(np.full(int(5.4*SR),2300.)+260*np.sin(T(5.4)*2.2));m.add(filt(x,300,3000)*env(int(5.4*SR),.2,1.4),0,.13,.1,.15)
    x=filt(noise(4.6),150,1700)*np.interp(T(4.6),[0,2.2,3.4,4.6],[.05,.9,.6,.15]);m.add(x,40,.24,0,.2);m.add(sum(squish()[:int(.16*SR)]*0 for _ in range(1)),0,.1)
    for j,(q,p) in enumerate(((20,-.6),(46,.6),(74,-.3),(104,.4))):m.add(whoosh(.7,.5,200,2600),q,.28,p,.2)
    m.add(riser(26/F,196),C-26,.45,0,.3);m.add(whoosh(1.3,.25,120,4200),C-4,.9,0,.4);m.add(boom(2.2),C,.65,0,.4)
    for j,n in enumerate([523.3,659.3,784,1046.5,1318.5,1568,2093]):m.add(music(n,2.2),C+14+j*2.5,.24,(-1)**j*.4,.7)
    m.add(strings([130.8,196,329.6,392,523.3],4.0,.8,1.6,2800),C+12,.55,0,.7)
    for q,g in((N-10,.5),):m.add(music(1046.5,2),q,.3,0,.6);m.add(pluck(65.4,1.4,.996),q,.8)
    m.out('r09.wav')
def r10():
    N=308;m=Mix(N);A=84;K=[A+34,A+44,A+54];O=A+92+10
    x=rainy(4.0,1200,8000)*env(int(4*SR),.05,.8);m.add(x,0,.12);x=filt(noise(4),None,300)*env(int(4*SR),.05,.9);m.add(x,0,.3)
    for i in range(6):
        f=i*15;m.add(thud(),f,.62+.05*i,(-1)**i*.12,.55);m.add(filt(noise(.3)*np.exp(-T(.3)*14),700,5200),f+.5,.26,(-1)**i*.2,.4)
    t=T(7.4);g=np.interp(t,[0,3.4,6.5,7.4],[.25,.6,1,.0]);m.add((np.sin(2*np.pi*41.2*t)+.6*np.sin(2*np.pi*43.7*t)+.3*np.sin(2*np.pi*58.3*t))*g*.35,0,.8,0,.2)
    m.add(strings([233.1,246.9,349.2],3.4,1.6,.4,3200,11),A-6,.24,.2,.7);m.add(strings([466.2,493.9],1.7,.9,.2,4200,13),A+56,.22,-.2,.8)
    for f in range(0,176,12):m.add(sub(70,42,.3,14),f,.45);m.add(sub(64,40,.3,16),f+4,.30)
    x=np.sin(2*np.pi*np.cumsum(300+60*np.sin(T(1.2)*9))/SR)*env(int(1.2*SR),.3,.5);m.add(filt(np.sign(x),700,2200)*.06,A+8,.8,-.4,.6)
    for f in K:m.add(knock(1.3),f,1.35,0,.7);m.add(clang(2600,.4),f+1,.16,.3,.4);m.add(boom(1.3),f,.35,0,.5)
    for f in(A+58,A+63,A+70):m.add(filt(np.sin(2*np.pi*100*T(.12))**9*np.exp(-T(.12)*18),200,6000),f,.3,.2,.2)
    m.add(riser(20/F,82),O-22,.55,0,.4);m.add(door(),O-1,1.0,-.3,.4)
    # flip: wedding-style dabke joy
    b=4.6;f=O+6;i=0;m.add(boom(1.6),O+5,.7,0,.3);m.add(filt(noise(1.4)*np.exp(-T(1.4)*3),3000),O+5,.35,0,.5)
    mel=[587.3,587.3,659.3,698.5,659.3,587.3,554.4,587.3,440,466.2,554.4,587.3,659.3,554.4,587.3,587.3]
    while f<N-5:
        s8=i%8
        if s8 in(0,3,6):m.add(dum(),f,.95 if s8==0 else .7,-.1,.12)
        if s8 in(2,4,5,7):m.add(tek(),f,.42,.25,.15)
        if s8 in(2,6):m.add(clap(),f,.40,-.2,.2)
        n=mel[i%16];t=T(.24);z=(saw(n,t+.0008*np.sin(2*np.pi*6*t),16)+.6*saw(n*1.004,t,12));m.add(filt(z,500,4200)*env(len(t),.008,.05)*.18,f,.62,.15,.25)
        if i%4==0:m.add(pluck([146.8,146.8,196,220][(i//4)%4]/2,.9,.995),f,.85);m.add(strings([[293.7,370,440],[293.7,370,440],[392,466.2,587.3],[277.2,329.6,440]][(i//4)%4],.8,.03,.2,3000),f,.35,-.2,.3)
        f+=b;i+=1
    for q in(O+24,O+62):
        t=T(1.15);m.add(filt(np.sin(2*np.pi*np.cumsum(1050+130*np.sign(np.sin(2*np.pi*11*t)))/SR),700,4200)*env(len(t),.08,.25)*.14,q,.9,.45,.5)
    m.out('r10.wav')
def synth(f,d=.22,c=6):t=T(d);return filt(saw(f,t,24),60,500+3800*1)*np.exp(-t*c)*env(len(t),.004,.03)*.5
def r12():
    N=320;m=Mix(N);P_=42;A=84;X=A+118
    m.add(hum(50,2.0)*.25,0,.45,0,.1);m.add(clunk(),2,.7,-.3,.3);m.add(filt(noise(.5)*np.exp(-T(.5)*7),300,3000),3,.2)
    for f in(30,33,36,41):m.add(filt(np.sin(2*np.pi*100*T(.10))**9*np.exp(-T(.10)*20),200,6000),f,.35,.2,.2)
    m.add(filt(noise(1.1)*0+np.sin(2*np.pi*np.cumsum(np.interp(T(1.1),[0,.5,1.1],[190,150,95]))/SR)*env(int(1.1*SR),.1,.4),60,900)*.5,14,.45,0,.3)  # empty-stomach groan
    for i in range(10):m.add(clang(3000+90*i,.2),P_-12+i*2.4,.05+.02*i,(-1)**i*.5,.3)
    m.add(boom(2.4),P_,.9,0,.4);t=T(42/F);m.add(filt(saw(55,t,30)*(1+.6*np.sin(2*np.pi*np.cumsum(3+t*9)/SR)),80,2600)*np.interp(t,[0,.2,1.7],[0,.5,1.])*.35,P_,.7,0,.35);m.add(riser(40/F,110),A-40,.8,0,.3)
    b=3.0;f=A;i=0;arp=[110,220,261.6,329.6,440,329.6,523.3,659.3]
    while f<X-2:
        k=(f-A)/118;r=[1,1,.8909,.8909,1.189,1.189,1.335,1.335][int((f-A)/15)%8]
        m.add(synth(arp[i%8]*r*(2 if k>.6 else 1),.24,9-3*k),f,.42,(-1)**i*.45,.35)
        if i%4==0:m.add(kick(),f,.95);m.add(synth(55*r,.3,6),f,.75)
        if i%4==2:m.add(filt(noise(.06)*np.exp(-T(.06)*60),6000),f,.30,.2)
        if i%8==4:m.add(clap(),f,.5,0,.4)
        f+=b;i+=1
    for j in range(9):m.add(whoosh(.42,.5,250,6000),A+8+j*12,.42,(-1)**j*.7,.2)
    m.add(pad([110,164.8,220,329.6],4.9,3000,.5,.4),A,.45,0,.5);m.add(riser(30/F,220),X-30,.8,0,.4)
    m.add(boom(2.6),X,1.2,0,.4);m.add(filt(noise(1.5)*np.exp(-T(1.5)*3),500,9000),X,.4,0,.5)
    for i in range(6):m.add(whoosh(.35,.4,500,5000),X+6+i*3,.22,(-1)**i*.4,.2);m.add(sub(300+60*i,140,.14,20)+squish()[:int(.14*SR)]*.6,X+42+i*3,.55,(-1)**i*.3,.15)
    for f,c in((X+4,[87.3,174.6,261.6,349.2,440]),(X+40,[98,196,246.9,392,493.9]),(X+74,[130.8,261.6,329.6,392,659.3])):m.add(pad(c,2.6,2600,.3,1.0),f,.7,0,.6);[m.add(vib_(n*2,2),f+4+j*3,.20,-.4+.2*j,.6) for j,n in enumerate(c[1:])]
    m.add(door(),X+56,.7,-.2,.3);m.out('r12.wav')
def r14():
    N=316;m=Mix(N);B=150;C=208
    m.add(thud(),12,1.1,0,.2);m.add(clunk(),26,.5,.2,.3);m.add(whoosh(.8,.5,200,2600),28,.35)
    def qan(f,d=1.3):return pluck(f,d,.9975)*.6+pluck(f*1.003,d,.997)*.6
    S=[293.7,311.1,370,392,440,466.2,523.3,587.3];b=4.7;f=34;i=0;mel=[4,None,5,4,3,None,2,3,4,3,2,1,2,None,0,None,4,5,6,7,6,5,4,None,5,4,3,2,3,2,1,0]
    while f<B+38:
        n=mel[i%32]
        if n is not None:m.add(qan(S[n]*2),f,.42,.2,.45);m.add(qan(S[n],1.6),f+.4,.28,-.2,.35)
        if n is not None and i%4==0:[m.add(qan(S[n]*2,.35),f+q,.18,.3,.3) for q in(1.2,2.4,3.5)]
        if f>58:
            if i%8 in(0,5):m.add(dum(),f,.55)
            if i%8 in(2,3,6):m.add(tek(),f,.22,.3,.15)
        if i%16==0:m.add(strings([146.8,220,293.7],3.2,1.0,1.2,1500),f,.42,0,.6)
        f+=b;i+=1
    x=filt(noise(4.6),300,2600)*(1+.5*np.sin(T(4.6)*4))*env(int(4.6*SR),1.2,1.0);m.add(x,40,.035,0,.4)
    for f in(58,70,84):t=T(.13);m.add((np.sin(2*np.pi*1400*t)+np.sin(2*np.pi*1750*t))*env(len(t),.01,.03)*.2,f,.22,.3,.4)
    m.add(filt(noise(1.4)*(np.sin(2*np.pi*26*T(1.4))>0),1500,7000)*env(int(1.4*SR),.05,.2),62,.16,.1,.2)
    x=engine(np.linspace(3600,5200,int(4*SR)));m.add(filt(x,900,7000)*env(int(4*SR),.5,.1),104,.16,.1,.1);x=engine(np.linspace(3800,7000,int(58/F*SR)));m.add(filt(x,500,8000)*np.linspace(.2,1,len(x))**1.6,B,.42,0,.1)
    m.add(riser(40/F,146.8),B+6,.5,0,.3);m.add(whoosh(.7,.7,200,7000),C-12,.8)
    L=C+11;m.add(boom(2.2),L,1.1,0,.35);m.add(thud(),L,1.2);x=filt(noise(1.1),1100,5200)*np.exp(-T(1.1)*2.4);m.add(x,L+3,.28,.1,.3);x=engine(np.linspace(3000,1100,int(1.6*SR)));m.add(x*env(int(1.6*SR),.02,.5),L,.5);x=engine(np.full(int(2.6*SR),1100.));m.add(x*env(int(2.6*SR),.3,.8),L+34,.16)
    f=L+10;i=0
    while f<N-5:
        if i%8 in(0,3):m.add(dum(),f,.8);m.add(kick(),f,.4)
        if i%8 in(2,5,6):m.add(tek(),f,.32,.3,.15)
        n=mel[(i+16)%32]
        if n is not None:m.add(qan(S[n]*2),f,.46,.2,.4)
        if i%8==0:m.add(strings([[146.8,220,293.7,370],[196,233.1,293.7,392],[146.8,220,293.7,440]][(i//8)%3],1.8,.1,.6,2400),f,.55,0,.5)
        f+=b;i+=1
    m.add(door(),C+46,.6,0,.3);m.out('r14.wav')
def r15():
    """seamless: the last bar resolves into the first"""
    N=328;m=Mix(N);L=166;R_=176;D=222
    t=T(L/F+.2);k=np.linspace(0,1,len(t));x=sum(np.sin(2*np.pi*np.cumsum(55*2**j*2**(-k*1.0))/SR+j)*np.exp(-((j-k*1.0-2.4)**2)/2.6) for j in range(0,8));m.add(x*np.interp(k,[0,.08,.9,1],[.4,.7,1,.7])*.16,0,.9,0,.4)  # endless-fall tone
    b=6.0;f=0;i=0;c=[[220,261.6,329.6,440],[174.6,220,261.6,349.2],[130.8,196,261.6,329.6],[196,246.9,293.7,392]]
    while f<N-2:
        h=c[int(i//8)%4];q=[0,2,1,3,2,1,3,2][i%8];vol=.34 if f<L-6 or f>D else .20;m.add(vib_(h[q]*2,1.6),f,vol*.75,(-1)**i*.35,.6);m.add(pluck(h[q],1.0,.996),f,vol,.0,.4)
        if i%8==0:m.add(strings([h[0]/2]+h,2.4,.5,.8,1700),f,.42,0,.6);m.add(sub(h[0]/4+6,h[0]/4,.8,3),f,.55)
        if 26<f<L-10 and i%4==2:m.add(filt(noise(.05)*np.exp(-T(.05)*80),6000),f,.12,.3)
        f+=b;i+=1
    for q in(26,60,96,124):m.add(whoosh(1.0,.4,120,2400),q-6,.42,0,.35);m.add(boom(1.6),q,.30,0,.5)
    m.add(whoosh(.8,.8,150,2500),L-18,.7);m.add(thud(),L,1.7,0,.4);m.add(boom(1.8),L,.9,0,.4);m.add(clunk(),L+2,.8,0,.3)
    x=engine(np.concatenate([np.linspace(1500,4200,int(1.1*SR)),np.linspace(3000,4600,int(.9*SR))]));m.add(x*env(len(x),.05,.3),R_-2,.62,.0,.1);m.add(whoosh(.9,.5,300,7000),R_+8,.5,-.4,.1)
    for i,q in enumerate((D-16,D-9,D-2)):m.add(knock(1.1),q,.9,.1,.3)
    x=rainy(4.2)*env(int(4.2*SR),.3,.5);m.add(x,D+4,.07);m.add(door(),D+10,.7,.2,.3);m.add(blip(1046.5,.1),D+56,.3);m.add(blip(1568,.16),D+59,.3,0,.3);m.add(riser(30/F,220),N-31,.35,0,.4)
    m.out('r15.wav')
if __name__=='__main__':
    for k in sys.argv[1:]:globals()['r'+k]();print(k)
