"""Original scores + SFX for the 2027 campaign. Everything synthesised here (numpy), no samples. python3 snd.py R01 .. | all"""
import sys,os,numpy as np,audio as A;from audio import *
A.F=30;FR=30;n2f=lambda m:440*2**((m-69)/12)
def hat(d=.05,g=1):return filt(noise(d),7000)*np.exp(-T(d)*70)*g
def snap():return filt(noise(.18),1200,7000)*np.exp(-T(.18)*28)
def bass(m,d=.4,dr=2.2):t=T(d);f=n2f(m);return np.tanh((np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*dr)*np.exp(-t*3.2)*env(len(t),.004,.06)*.6
def ping2():return np.concatenate([bell(1318,.09),np.zeros(int(.02*SR))])[:int(.11*SR)]
def motif(m,f,g=.5):
    """sonic logo: rising fourth, answer, landing"""
    for k,(n,dt) in enumerate(((74,0),(81,5),(78,10),(86,16))):m.add(bell(n2f(n),1.8),f+dt,g*(.7+.1*k),(-.3,.3,-.1,0)[k],.6);m.add(pluck(n2f(n-12),1.0),f+dt,g*.5,0,.3)
def notif(m,f,g=.6):m.add(bell(n2f(88),.6),f,g,0,.25);m.add(bell(n2f(93),.8),f+3,g,0,.25)
def seqp(m,notes,f0,step,g=.35,d=.7,pan=.35,wet=.3):
    for i,n in enumerate(notes):
        if n is not None:m.add(pluck(n2f(n),d),f0+i*step,g*(1+.25*(i%4==0)),pan*(-1)**i,wet)
def beat(m,a,b,st=15,k=.8,h=.18,sn=.3,ba=None,off=0):
    i=0;f=a
    while f<b:
        if k and i%2==0:m.add(kick(),f,k)
        if sn and i%4==2:m.add(snap(),f,sn,.1,.2)
        if h:m.add(hat(),f,h,-.3);m.add(hat(.04),f+st/2,h*.6,.3)
        if ba:q=ba[i%len(ba)];q and m.add(bass(q,st/30*1.4),f,.55)
        f+=st;i+=1
def r01():
    N=522;m=Mix(N)
    for i,c in enumerate([(38,57,62,65),(34,53,58,65),(41,57,60,65),(36,55,60,64)]*2):
        if i*66<420:m.add(pad([n2f(x) for x in c],2.6,900+i*180),i*66-6,.30+.05*min(i,5),0,.5)
    m.add(filt(noise(6),80,420)*env(6*SR,1.5,2),0,.10,0,.2);m.add(boom(),0,.45,0,.4)
    sc=[62,65,69,72,74,77,81,84,86,89]
    for i in range(14):f=65+i*4.6;m.add(bell(n2f(sc[i%10]),1.6),f,.16+.012*i,-.6+.09*i,.7);m.add(whoosh(.5,.7,900,6000),f,.05,-.6+.09*i,.3)
    m.add(riser(2.4),84,.42,0,.3);beat(m,156,318,15,.75,.15,.25,[38,None,38,45,34,None,34,41]);seqp(m,[74,77,81,77,72,77,81,86]*2+[74,77,81,86]*1,156,7.5,.26)
    for f in(156,186,219):m.add(whoosh(.55,.75),f-10,.5,(f%3-1)*.4,.2);m.add(boom(1.2),f,.5,0,.3)
    m.add(riser(1.6,150),252,.45,0,.2);m.add(thud(),252+48,1.1,0,.3);m.add(boom(),252+48,.8,0,.4);m.add(click(),252+50,.5)
    n=int(3.4*SR);m.add(engine(np.linspace(3200,6200,n))*env(n,.2,.5),318,.10,.2,.1);beat(m,318,420,15,.7,.2,.3,[41,None,41,48,36,None,36,43]);seqp(m,[77,81,84,81,76,79,84,88]*2,318,6.4,.26);m.add(whoosh(.6),356,.5);m.add(bell(n2f(76),1.0),372,.4,.2,.3);m.add(bell(n2f(72),1.2),384,.4,.2,.3)
    m.add(riser(1.3,180),384,.4);m.add(boom(3),424,.9,0,.5)
    m.add(pad([n2f(x) for x in(38,57,62,66,69)],3.8,2600,.3,1.2),420,.62,0,.6);seqp(m,[74,78,81,86,78,81,86,90],426,6,.22,1.2);m.add(thud(),446,.7);motif(m,470,.55);return m
HJ=[62,63,66,67,69,70,72,74]
def r02():
    t=[0,60,114,198,264,354,432];m=Mix(432);r=rain(7.0);r=filt(r,None,2600)*env(len(r),.05,.6);m.add(r,0,.26,0,.1)
    for i in range(26):m.add(click(900+300*(i%4)),i*7+3*(i%3),.06+.05*(i%5==0),-.6)
    seqp(m,[50,None,62,None,57,None,62,63],2,7.5,.5,.45,.2,.1);m.add(squish(),4,.5)
    tt=T(1.7);gl=np.sin(2*np.pi*np.cumsum(620*2**(-tt*1.5))/SR);m.add(gl*env(len(tt),.02,.5)*(1+.3*np.sin(2*np.pi*7*tt)),t[1]+5,.16,0,.5);m.add(whoosh(1.6,.25,150,2500),t[1]+4,.7,0,.4);m.add(boom(1.6),t[1]+42,.6,0,.4);m.add(filt(noise(1.7),300,1200)*env(int(1.7*SR),.8,.3),t[1],.16)
    seqp(m,[50,None,None,None,57,None,None,None,50,None,62,None],t[2]+2,7,.40,.5,.1,.1)
    for f in(11,30,54):m.add(click(1800),t[2]+f,.8);notif(m,t[2]+f,.28 if f<54 else .5)
    m.add(whoosh(.9,.8,200,7000),t[3]-20,1.0,0,.2);m.add(boom(1.8),t[3],.9,0,.4);m.add(kick(),t[3],1)
    beat(m,t[3],414,13.2,.85,.2,.38,[38,None,38,50,39,None,38,45]);sq=[74,None,75,78,79,78,75,74,72,None,74,75,74,None,69,None];seqp(m,sq*2,t[3]+1,6.6,.42,.6,.25,.25)
    for i in range(9):m.add(crisp(),t[4]+3+i*8,.12+.05*(i%3==0),(-1)**i*.4)
    sz=filt(noise(3),3500,9000)*(.5+.5*np.sin(T(3)*23))**2;m.add(sz*env(len(sz),.2,.8),t[4],.05);m.add(squish(),t[4]+27,.5);m.add(whoosh(.4),t[4]+48,.4);m.add(thud(),t[5]+4,.8);m.add(thud(),t[5]+9,.5);motif(m,t[5]+28,.5);return m
def r03():
    t=[0,45,90,144,177,207,267,411];m=Mix(411)
    n=int(.75*SR);cr=np.sin(2*np.pi*np.cumsum(26+6*np.sin(T(.75)*60))/SR)*(.6+.4*np.sign(np.sin(T(.75)*70)));m.add(filt(cr+noise(.75)*.25,80,2400)*env(n,.01,.05),4,.55)
    n=int(3.0*SR);u=np.linspace(0,1,n);rp=1100+2600*np.exp(-((u-.16)/.09)**2)+200*np.sin(u*60);m.add(engine(rp)*env(n,.02,.8),24,.85,0,.15);m.add(boom(),24,.9,0,.4)
    m.add(pad([n2f(x) for x in(26,38,45)],9,500,.8,1),30,.55,0,.3)
    for k,f in enumerate(t[1:6]):m.add(boom(1.4),f,.75,0,.4);m.add(filt(noise(.35),1800,8000)*np.exp(-T(.35)*14)+bell(480+120*k,.35)*.4,f,.30,(-1)**k*.3,.4)
    m.add(whoosh(1.2,.5,1500,9000),t[1]+8,.35,.4,.3)
    q=t[2]+18.2;m.add(thud(),q,1.1);m.add(click(1500),q+1,1);m.add(click(2300),q+3,.8);m.add(whoosh(.7,.6),t[2]+26,.35,-.3)
    for i in range(16):m.add(click(700),t[3]+33*(1-(1-i/16)**1.7),.35)
    m.add(whoosh(1,.7,120,3000),t[3],.6);beat(m,t[1],t[5],15,.55,.10,0,[26,None,26,None]);m.add(riser(1.1,90),t[5]-32,.5)
    n=int(2.1*SR);u=np.linspace(0,1,n);m.add(engine(2500+3600*u-1300*(u>.45)*(1-u))*env(n,.05,.25)*(.5+.6*np.exp(-((u-.4)/.25)**2)),t[5],1.0,.1,.12);m.add(whoosh(1.6,.45,150,5000),t[5]+4,.8,.3,.2)
    beat(m,t[5],t[7]-36,12,.95,.22,.42,[26,None,26,38,29,None,24,None]);m.add(boom(2.6),t[6],1.1,0,.5);m.add(thud(),t[6]+20,.9);m.add(thud(),t[6]+27,.7);n=int(3.2*SR);m.add(engine(np.linspace(1500,1050,n))*env(n,.1,1.5),t[6],.28);m.add(pad([n2f(x) for x in(38,50,57,62)],4.6,1500,.2,1.4),t[6],.5,0,.5);motif(m,t[6]+54,.5);return m
def r04():
    t=[0,96,162,222,306,396];m=Mix(396);ch=[(41,60,64,67,72),(38,60,65,69,72),(43,59,65,69,74),(36,59,64,67,71)]
    for i in range(7):m.add(pad([n2f(x) for x in ch[i%4]],2.1,1500,.15,.6),i*58,.42,0,.4)
    n=int(2.9*SR);v=filt(noise(2.9),120,900)*(.6+.4*np.sin(T(2.9)*41+3*np.sin(T(2.9)*5)));m.add(v*env(n,.1,.7),2,.40,0,.1);m.add(boom(1.4),0,.5,0,.3)
    beat(m,0,360,14.5,.62,.13,.25,[29,None,29,36,26,None,26,33,31,None,31,38,24,None,24,31]);seqp(m,[84,None,88,91,None,88,None,86,84,None,81,84,None,86,None,None]*3,2,7.25,.17,.9,.4,.5)
    m.add(filt(noise(.5),2500,9000)*env(int(.5*SR),.3,.05),t[1]-4,.30);m.add(squish(),t[1]+8,.6);m.add(bell(2600,.5),t[1]+3,.10)
    for k in(9,17,25):m.add(squish(),t[2]+k*.9,.95);m.add(kick(),t[2]+k*.9,.5)
    for i in range(46):m.add(bell(4200+900*rg.random(),.12),t[2]+26+rg.random()*32,.025,rg.uniform(-.8,.8),.3)
    m.add(whoosh(.5),t[3]+14,.35);m.add(thud(),t[3]+31,.6);m.add(whoosh(.7,.8),t[3]+38,.45);m.add(thud(),t[3]+74,1.0);m.add(boom(1.6),t[3]+74,.6,0,.3);m.add(click(1500),t[3]+76,.6)
    for k in(4,14,24):m.add(filt(thud(),None,500),t[4]+k,.35)
    m.add(squish(),t[4]+28,.4);m.add(boom(2),t[4]+42,.6,0,.4);motif(m,t[4]+56,.5);return m
def r05():
    t=[0,72,150,216,300,381,471];m=Mix(471);w=filt(noise(10),150,700)*(.6+.4*np.sin(T(10)*1.3));m.add(w*env(len(w),.3,.4),0,.16)
    for i in range(14):m.add(click(1100 if i%2 else 800),i*15,.22,.3)
    seqp(m,[38,None,45,None,39,None,44,None,38,None,45,None,39,46,44,None],0,9,.8,.5,0,.1)
    for k,b in enumerate((8,16,24,32,40,42,48)):f=b*72/70;m.add(sub(180+45*k,90+40*k,.18,16),f,.9);m.add(squish(),f,.5)
    r=rain(5.2);m.add(r*env(len(r),.15,.7),t[1],.42,0,.1);seqp(m,[50,51,54,51,50,49,50,None,50,51,54,55,54,51,50,49],t[1],5,.32,.35,.4,.15)
    for i in range(5):m.add(filt(thud(),None,700),t[1]+i*16,.4)
    tt=T(.75);m.add(np.sin(2*np.pi*np.cumsum(1300*2**(-tt*1.8))/SR)*env(len(tt),.05,.1),t[1]+49,.13,.3,.2);m.add(squish(),t[1]+76,.8)
    m.add(thud(),t[2]+1,.8);m.add(ping2(),t[2]+1,.0)
    for f in(15.5,34):m.add(bell(n2f(76),.35),t[2]+f,.45);m.add(bell(n2f(72),.4),t[2]+f+2.5,.35)
    m.add(sub(95,40,1.4,2.2),t[2]+36,.9,0,.3);r=rain(2.9);m.add(r*env(len(r),.35,.6),t[3]-6,.55,0,.15);m.add(sub(48,44,2,1),t[3],.25)
    notif(m,t[3]+46,.95);m.add(riser(.9,160),t[3]+56,.5);m.add(boom(2.6),t[4],1.0,0,.5);m.add(whoosh(1.0,.4,150,5000),t[3]+54,.6)
    beat(m,t[4],453,13.2,.85,.2,.36,[38,None,38,45,43,None,45,None]);seqp(m,[74,78,81,None,86,81,78,None,79,83,86,None,85,81,76,None]*2,t[4]+1,6.6,.32,.7,.3,.3);m.add(pad([n2f(x) for x in(50,57,62,66)],5.5,1700,.2,1),t[4],.36,0,.4)
    for k in(8,17,26):m.add(filt(thud(),None,500),t[4]+k,.35)
    m.add(squish(),t[5]+9,.6);m.add(whoosh(.5),t[5]+12,.4);m.add(thud(),t[5]+19,.7);m.add(crisp(),t[5]+22,.3);motif(m,t[5]+44,.5);return m
def ada():
    t=[0,106,202,268,322,424];m=Mix(424);m.add(boom(2),1,.9,0,.4);m.add(kick(),1,1)
    for i,c in enumerate([(38,57,62,65),(34,53,58,65),(41,57,60,65),(36,55,60,64)]*2):
        if i*66<330:m.add(pad([n2f(x) for x in c],2.6,1100+i*180),i*66-4,.34,0,.4)
    seqp(m,[62,65,69,74,77,81,77,74]*2,6,6,.24);m.add(riser(1.6),58,.42,0,.3);beat(m,106,268,15,.78,.15,.25,[38,None,38,45,34,None,34,41]);seqp(m,[74,77,81,77,72,77,81,86]*2+[74,77,81,86],106,7.5,.26)
    for f in(106,136,169):m.add(whoosh(.55,.75),f-10,.5,(f%3-1)*.4,.2);m.add(boom(1.2),f,.5,0,.3)
    m.add(riser(1.6,150),202,.45,0,.2);m.add(thud(),250,1.1,0,.3);m.add(boom(),250,.8,0,.4);m.add(click(),252,.5)
    beat(m,268,322,15,.7,.2,.3,[41,None,41,48]);m.add(bell(n2f(76),1.0),276,.4,.2,.3);m.add(bell(n2f(72),1.2),288,.4,.2,.3);m.add(riser(1.2,180),288,.4);m.add(boom(3),326,.9,0,.5);m.add(pad([n2f(x) for x in(38,57,62,66,69)],3.8,2600,.3,1.2),322,.62,0,.6);seqp(m,[74,78,81,86,78,81,86,90],328,6,.22,1.2);m.add(thud(),348,.7);motif(m,372,.55);return m
def adb():
    t=[0,54,108,174,264,354];m=Mix(354);m.add(squish(),1,.8);m.add(squish(),6,.6);m.add(boom(1.4),1,.7,0,.3);r=filt(rain(3.8),None,2600);m.add(r*env(len(r),.05,.6),0,.22,0,.1)
    beat(m,0,100,13.2,.7,.16,.28,[38,None,38,45]);seqp(m,[50,None,62,None,57,None,62,63]*2,3,6.6,.42,.45,.2,.1)
    for f in(12,24):m.add(click(1800),t[1]+f,.8);notif(m,t[1]+f,.4)
    m.add(whoosh(.9,.8,200,7000),t[2]-20,1.0,0,.2);m.add(boom(1.8),t[2],.9,0,.4);m.add(kick(),t[2],1);beat(m,t[2],330,13.2,.85,.2,.38,[38,None,38,50,39,None,38,45]);seqp(m,[74,None,75,78,79,78,75,74,72,None,74,75,74,None,69,None]*2,t[2]+1,6.6,.42,.6,.25,.25)
    for i in range(9):m.add(crisp(),t[3]+3+i*8,.12+.05*(i%3==0),(-1)**i*.4)
    m.add(squish(),t[3]+27,.5);m.add(whoosh(.4),t[4]-6,.4);m.add(thud(),t[4]+4,.8);m.add(thud(),t[4]+9,.5);motif(m,t[4]+26,.5);return m
if __name__=='__main__':
    os.makedirs('wav',exist_ok=True)
    for n in (['R01','R02','R03','R04','R05'] if sys.argv[1]=='all' else sys.argv[1:]):globals()[n.lower()]().out(f'wav/{n}.wav');print(n)
