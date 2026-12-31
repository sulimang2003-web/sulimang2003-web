from kit3 import *
def boots(par=None):
    """lower legs for the walk: returns two pivots at ankle"""
    jk=mat('jk',(.012,.012,.013),.55,bump=(35,.6,.012));gl=mat('gl',(.01,.01,.01),.32,coat=.4);sl=mat('sl0',(.03,.03,.03),.7);L=[]
    for s in(-1,1):
        p=empty('leg%d'%s,parent=par);b=empty('ft',parent=p);loft('bot',[(-.115,.055,.045,.050,3),(-.08,.075,.056,.072,4),(.0,.078,.058,.075,4),(.08,.058,.056,.052,4),(.15,.048,.056,.042,4),(.20,.042,.048,.034,3.4),(.225,.036,.026,.02,2.6)],gl,b,36,2)
        loft('sol',[(-.12,.012,.050,.013,4),(-.03,.012,.055,.013,4),(.08,.012,.060,.013,4),(.19,.014,.054,.013,4),(.232,.018,.03,.011,3)],sl,b,32,1);lathe('clf',[(.058,.06),(.066,.12),(.068,.20),(.064,.21)],gl,48,b,disp=lambda q,a:q+Vector((.006*nz((math.cos(a),math.sin(a),q.z*14),2),0,0)))
        for i in range(5):tube('lc',[(.055+.012*i*.0,-.035,.085+.024*i),(.075,0,.092+.024*i),(.055,.035,.085+.024*i)],.0035,mat('lcm',ORANGE,.6),b)
        limb([(0,0,.17),(.005,0,.32),(.02,0,.52),(.03,0,.85)],[.073,.082,.092,.12],jk,p,wr=.012,seed=s+4);L.append((p,b))
    return L
def walk(L,f,y0,T=38,S=1.05,z0=0):
    """legs walking toward +y"""
    by=y0+S*f/T
    for i,(p,b) in enumerate(L):
        q=f/T+i*.5;n=math.floor(q);u=q-n;k=ss(.5,1,u);y=y0+S*(n-i*.5+k)+S*.25;lift=.11*math.sin(pi*max(0,(u-.5)*2))**1.2;p.location=((-.10 if i else .10),y,z0+lift);lean=math.atan((by-y)/.9);p.rotation_euler=(-lean*.85,0,0);b.rotation_euler=(0,0,pi/2);b.rotation_euler.x=lean*.85;b.rotation_mode='XYZ'
        pit=.55*math.sin(pi*min(max((u-.42)/.35,0),1))-.28*math.sin(pi*min(max((u-.80)/.25,0),1));b.rotation_mode='QUATERNION';b.rotation_quaternion=(Matrix.Rotation(lean*.85-pit,3,'X')@Matrix.Rotation(pi/2,3,'Z')).to_quaternion()
        for c in p.children:
            if c.name.startswith('limb'):c.rotation_mode='QUATERNION';c.rotation_quaternion=Matrix.Rotation(pi/2,3,'Z').to_quaternion()
    return by
def alley(s):
    st=mat('st0',rough=.9,noisecol=(2,[(.3,(.07,.065,.06)),(.7,(.16,.145,.13))]),bump=(6,.9,.05));gd=mat('gd0',(.018,.018,.020),.25,coat=.2,bump=(16,.6,.010),rough_noise=(1.4,.02,.45,.42,.60));mesh('g',[(-3,-4,0),(3,-4,0),(3,26,0),(-3,26,0)],[(0,1,2,3)],gd,False);set_world((.10,.16,.30),.035)
    for x in(-1,1):box('w',(.5,30,6),st,(x*1.75,11,3),bevel=.02)
    rnd=random.Random(5)
    for i in range(46):x=rnd.choice((-1,1));box('sb',(.09,rnd.uniform(.3,.7),rnd.uniform(.18,.34)),st,(x*1.49,rnd.uniform(-2,16),rnd.uniform(.1,2.6)),bevel=.03)
    dm=mat('dm',(1,1,1),0,trans=1,ior=1.33,emit=(1,.78,.55),es=.10)
    for q in((7.5,1),(13.5,-1)):box('lp',(.16,.16,.26),emis('l0',(1,.58,.24),22),(q[1]*1.36,q[0],2.7),bevel=.03);spot((q[1]*1.2,q[0],2.65),(0,q[0]-1.5,0),900,(1,.56,.24),120,.7,.10)
    area((0,18,2.2),(0,2,0),1.0,480,(1,.50,.20));area((-.9,-1.2,1.3),(0,1.6,.3),.4,16,(.55,.72,1));smoke_card((0,15,1.4),6,3.6,(1,.52,.22),.35,7,2.2);smoke_card((0,5.5,.45),3,1.2,(.8,.6,.45),.16,5,3)
    L=boots();rm=mat('rip',(1,1,1),0,trans=1,ior=1.2,emit=(1,.45,.14),es=.6);RI=[lathe('rp',[(1+.05*math.cos(q),.05*math.sin(q)) for q in np.linspace(0,2*pi,7)[:-1]],rm,56,None,closed=True,sharp=0) for _ in range(6)];b0=sphere('d',1,dm,None,8,10);b0.location=(0,0,-50);DR=[(inst(b0,(0,0,-9)),rnd.uniform(0,6.28),rnd.uniform(.4,1.3),rnd.uniform(.7,1.9),rnd.uniform(.003,.008)) for _ in range(60)]
    T=30;S=.98;Y=1.0;E_,rst=rainbox(420,((-1.3,1.3),(-1.0,7),(0,2.6)),51);c=camera((0,-1,.2),(0,2,.3),30,2.8,(0,1.5,.2))
    def fn(f):
        by=walk(L,f,Y,T,S);rst(f);hits=[]
        for n in range(-1,6):
            for i in(0,1):hits.append(((n+i*.5)*T if 0 else (n+(1 if i==0 else .5))*T,(-.10 if i else .10),Y+S*(n+1-i*.5)+S*.25+.05))
        rec=sorted([h for h in hits if h[0]<=f and f-h[0]<20],key=lambda h:-h[0])[:2]
        for j,o in enumerate(RI):
            k=j//3
            if k<len(rec):t=(f-rec[k][0]-(j%3)*3)/20;o.location=(rec[k][1],rec[k][2],.004);o.scale=((.10+.55*max(t,0)),)*2+(.05*(1-t),) if 0<t<1 else (1e-5,)*3
            else:o.scale=(1e-5,)*3
        for o,a,v,vz,q in DR:
            if rec:t=(f-rec[0][0])/24;z=.01+vz*t-4.9*t*t;o.location=(rec[0][1]+math.cos(a)*(.07+v*t),rec[0][2]+math.sin(a)*(.10+v*t),z);o.scale=(q,)*3 if z>.005 else (1e-5,)*3
            else:o.scale=(1e-5,)*3
        cam_set(c,(-.34+.002*f,by-1.75,.13),(.03,by+.5,.36),.05,(0,by+.1,.2),.006,f)
    return fn,[q for p in L for q in p]+[x for p,_ in L for x in p.children if x.name.startswith('limb')]+RI+[d[0] for d in DR]+E_+[c],[(c.data.dof,'focus_distance')]
KN=(34,44,54)
def hallset():
    set_world((.10,.14,.26),.03);wl=mat('wl0',rough=.8,noisecol=(1.3,[(.35,(.055,.075,.085)),(.55,(.085,.11,.12)),(.7,(.16,.15,.13))]),bump=(10,.35,.01));wd=wood_();dk=mat('dk0',(.02,.02,.022),.4,metal=.5);fl=mat('fl0',rough=.25,coat=.25,noisecol=(4,[(.3,(.030,.018,.012)),(.7,(.075,.042,.026))]),bump=(16,.2,.003))
    mesh('f',[(-1.1,-5,0),(1.1,-5,0),(1.1,3,0),(-1.1,3,0)],[(0,1,2,3)],fl,False);[box('w',(.12,8,3),wl,(x*1.16,-1,1.5),bevel=0) for x in(-1,1)];box('c',(2.4,8,.1),wl,(0,-1,3.02),bevel=0)
    for x in(-1,1):
        box('sk',(.03,8,.16),wd,(x*1.09,-1,.08),bevel=.008);box('rl',(.03,8,.06),wd,(x*1.09,-1,1.0),bevel=.01)
        for i in range(12):box('pn',(.02,.05,.84),wd,(x*1.09,-4.6+i*.66,.56),bevel=.006)
    rnd=random.Random(2);A=[mat('pa%d'%i,rough=.7,noisecol=(2.5+i,[(.35,(.03,.025,.02)),(.5,c),(.65,(.5,.42,.32))])) for i,c in enumerate([(.5,.13,.03),(.12,.16,.15),(.34,.2,.08)])]
    for i,(x,y,z,w,h) in enumerate([(-1,-1.7,1.70,.55,.75),(1,-1.1,1.75,.45,.6),(-1,-.5,1.62,.40,.52),(1,.3,1.66,.60,.80),(-1,1.0,1.72,.62,.84)]):box('pf',(.035,w,h),wd,(x*1.085,y,z),(.05 if i==1 else 0,0,0),.01);box('pc',(.02,w-.1,h-.1),A[i%3],(x*1.072,y,z),(.05 if i==1 else 0,0,0),0)
    box('rug',(1.0,6.5,.012),mat('rg0',rough=.95,sheen=.3,noisecol=(7,[(.35,(.09,.015,.010)),(.55,(.26,.050,.015)),(.7,(.10,.07,.05))]),bump=(180,.7,.004)),(0,-.9,.006),bevel=.003)
    wall_hole(3.05,-1.2,1.2,3.05,-.55,.55,0,2.20,wl,.18)
    for x in(-.60,.60):box('dj',(.12,.24,2.28),wd,(x,3.0,1.14),bevel=.012)
    box('dj',(1.32,.24,.12),wd,(0,3.0,2.26),bevel=.012);pv=door_leaf(-.545,2.96,1.09,2.18)
    cn=box('cn',(.30,.16,.03),wd,(.0,0,-9),bevel=.005);ch=empty('chain',(.50,2.90,1.35));cm=mat('chr0',(.6,.55,.45),.2,metal=1)
    for i in range(9):t=lathe('ck',[(.010+.0022*math.cos(q),.0022*math.sin(q)) for q in np.linspace(0,2*pi,9)[:-1]],cm,20,ch,closed=True,sharp=0);t.location=(-.020-.017*i,-.006,-.030*math.sin(pi*i/8));t.rotation_euler=(pi/2*(i%2)+.4,0,0);t.scale=(1.25,.8,1)
    bu=empty('bulb',(0,1.0,3.0));tube('cd',[(0,0,0),(0,0,-.62)],.005,dk,bu,smooth=False);lathe('sk',[(.001,-.62),(.02,-.62),(.022,-.68),(.018,-.70),(.001,-.70)],dk,28,bu);be=emis('be0',(1,.62,.30),30);sphere('bg',.045,be,bu,20,28).location=(0,0,-.745);bl=point((0,0,-.84),60,(1,.62,.32),.05,bu);return pv,ch,bu,be.node_tree.nodes['Emission'].inputs[1],bl
def shake(f):return sum(math.exp(-(f-t)/2.6)*math.sin((f-t)*2.3+1.2) for t in KN if 0<=f-t<14)
def hall(s):
    pv,ch,bu,be,bl=hallset();cr,b,l,h=courier();cr.location=(0,3.85,0);cr.rotation_euler.z=-pi/2;g=mesh('og',[(-3,3.05,-.005),(3,3.05,-.005),(3,12,-.005),(-3,12,-.005)],[(0,1,2,3)],mat('og0',(.25,.2,.15),.35),False);u=area((0,5.6,.25),(0,2.4,.0),.9,420,(1,.56,.20),sy=.3);area((0,6,2),(0,4,1),1,120,(1,.5,.18));fi=area((.4,-3.4,2.6),(0,1,.9),.6,22,(.50,.70,1));dust=[];db=sphere('du',.0022,emis('dus',(1,.7,.45),1.2),None,6,8);db.location=(0,0,-50);rnd=random.Random(9)
    for i in range(80):p=Vector((rnd.uniform(-.7,.7),rnd.uniform(1.6,2.85),rnd.uniform(.3,2.3)));dust.append((inst(db,p),p,rnd.uniform(0,6)))
    c=camera((0,-3,1),(0,3,1),30,2.8,(0,3,1.1))
    def fn(f):
        k=shake(f);pv.rotation_euler.z=-.010*abs(k);pv.location.x=-.545+.003*k;ch.rotation_euler=(0,.35*k,0);last=max([t for t in KN if t<=f] or [-99]);d=(f-last)/24
        bu.rotation_euler=(.10*math.sin(f*.16),.05*math.sin(f*.13+1)+.06*k,0);fk=(.35 if int(f*.9)%13 in(4,5) else 1)*(.12 if 0<=f-KN[2]<30 and int(f*1.3)%3 else 1)*(.05 if f>72 else 1);be.default_value=30*fk;bl.data.energy=60*fk
        for o,p,a in dust:o.location=p+Vector((.02*math.sin(f*.05+a),(-.35*min(d,.5)) if d<9 else 0,-.01*f/24+(.05*math.sin(a) if d<1 else 0)))
        cr.location.x=lerp(-.55,0,ss(0,22,f));cr.location.y=3.85;t=f/92;q=ss(KN[2]+4,92,f);cam_set(c,lerp((-.22,-2.1,.62),(.10,1.35,1.12),ss(-6,96,f)),lerp((0,3,.92),(.30,3,1.04),q),lerp(.06,-.05,t),(0,2.95,1.0),.004+.012*math.exp(-max(d,0)*7)*(d<5),f*2)
    return fn,[pv,ch,bu,cr,c]+[d[0] for d in dust],[(be,'default_value'),(bl.data,'energy'),(c.data.dof,'focus_distance')]
def openup(s):
    pv,ch,bu,be,bl=hallset();cr,b,l,h=courier();cr.location=(0,3.75,0);cr.rotation_euler.z=-pi/2;gd=mesh('og',[(-6,3.05,-.005),(6,3.05,-.005),(6,20,-.005),(-6,20,-.005)],[(0,1,2,3)],mat('og0',(.25,.2,.15),.30),False);back=area((0,8.5,2.4),(0,2.5,1),1.8,0,(1,.50,.17));kf=area((.0,1.2,2.5),(0,3.7,1.1),.6,0,(1,.80,.58));rim=[area((x*1.5,5.0,2.0),(0,3.7,1.3),.4,0,(1,.52,.2)) for x in(-1,1)];hl=area((0,-1.2,2.85),(0,-1,0),1.4,0,(1,.66,.34));smoke_card((0,9.5,2),9,5,(1,.48,.16),.85,8,2);rnd=random.Random(4)
    for i in range(26):sphere('bk',.07,emis('bk0%d'%(i%2),((1,.45,.13),(1,.72,.36))[i%2],15),None,12,16).location=((i-13)*.42+rnd.uniform(-.1,.1),11+rnd.uniform(0,3),1.0+rnd.uniform(0,2.3))
    # festoon in the hall that lights up
    fe=emis('fe0',(1,.60,.22),0);FE=fe.node_tree.nodes['Emission'].inputs[1]
    for x in(-1,1):
        pts=[(x*1.05,-1.5+i*.28,2.72-.16*math.sin(pi*((i%5)/5))) for i in range(16)];tube('fc',pts,.005,mat('dk0'),res=2)
        for p in pts:sphere('fb',.026,fe,None,12,16).location=(p[0],p[1],p[2]-.035)
    bg,_=burger(b,.085);bg.location=(-.08,0,h-.075);fr=fries(b);fr.location=(.10,0,h-.15);st=smoke_card((0,3.2,1.50),.42,.42,(1,.72,.45),0,4,4)[0];mu=[n for n in st.data.materials[0].node_tree.nodes if n.type=='MATH' and not n.inputs[1].is_linked][0].inputs[1]
    cm=[mat('cf%d'%i,q,.35,sheen=.2) for i,q in enumerate([ORANGE,(.8,.76,.7),(.02,.02,.02)])];C0=[mesh('cf',[(-.011,-.007,0),(0,-.007,.002),(.011,-.007,0),(.011,.007,0),(0,.007,.002),(-.011,.007,0)],[(0,1,4,5),(1,2,3,4)],m) for m in cm];CF=[]
    for o in C0:o.location=(0,0,-50)
    for i in range(130):CF.append((inst(C0[i%3],(0,0,-50)),Vector((rnd.gauss(0,.75),rnd.uniform(-2.6,-.4),rnd.uniform(1.4,3.6))),[rnd.uniform(-9,9) for _ in range(3)]))
    c=camera((0,0,1),(0,3,1),32,3.0,(0,3,1.1));O=10
    def fn(f):
        k=ease_out(O,O+16,f,3);pv.rotation_euler.z=-(1.62*k-.10*math.sin(min(max((f-O-14)/10,0),1)*pi)*1)+(-.004*0);pv.rotation_euler.z=-1.62*k;ch.scale=(1,)*3 if f<O-2 else (1e-5,)*3;p=ss(O,O+8,f);back.data.energy=950*p;kf.data.energy=46*p;[setattr(x.data,'energy',90*p) for x in rim];g=ss(O+10,O+22,f);FE.default_value=22*g*(1 if f>O+22 else (1 if f%3 else .3));hl.data.energy=42*g;be.default_value=1.5+28*g;bl.data.energy=1.5+24*g;bu.rotation_euler=(.08*math.sin(f*.16)*math.exp(-f/50),0,0)
        lo=ease_out(O+16,O+34,f,3);l.rotation_euler.x=-1.9*lo;mu.default_value=.8*lo;st.location=(0,cr.location.y-.42,1.44);hop=.05*abs(math.sin((f-O-16)*.26))*math.exp(-max(f-O-16,0)/16)*(f>O+16);cr.location.z=hop;cr.rotation_euler=(0,.03*math.sin(f*.13)*g,-pi/2)
        for o,v,w in CF:
            t=max(f-O-18,0)/24
            if t<=0:o.location=(0,0,-50);continue
            q=(1-math.exp(-2.6*t))/2.6;o.location=(v.x*q+.05*math.sin(t*5+w[0]),3.2+v.y*q*1.5,1.25+v.z*q-.42*t*t if 0 else 1.25+(v.z+1.9)*q-.75*t);o.rotation_euler=(w[0]*t,w[1]*t,w[2]*t)
            if o.location.z<.015:o.location.z=.015
        t=ss(O,O+60,f);cam_set(c,lerp((.10,1.35,1.12),(-.10,.0,1.52),t),lerp((.30,3,1.04),(0,3.6,1.10),ss(O-4,O+22,f)),lerp(-.05,0,t),lerp((0,2.95,1),(0,3.3,1.2),ss(O,O+14,f)),.004+.02*math.exp(-abs(f-O-3)/4),f*2)
    return fn,[pv,ch,bu,cr,l,st,c]+[q[0] for q in CF],[(x,'energy') for x in(back.data,kf.data,rim[0].data,rim[1].data,hl.data,bl.data)]+[(FE,'default_value'),(be,'default_value'),(mu,'default_value'),(c.data.dof,'focus_distance')]
R={'alley':(alley,84),'hall':(hall,92),'open':(openup,132)}
if __name__=='__main__':run(R,'r10',None)
