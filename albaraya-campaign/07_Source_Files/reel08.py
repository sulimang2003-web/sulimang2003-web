from kit3 import *
def ride(s):
    street(seed=9);r,B=motorcycle();rider(r);r.rotation_euler.z=pi/2;S=lambda m,v:setattr(m.node_tree.nodes['Emission'].inputs[1],'default_value',v);S(B['drl'],16);S(B['beam'],55);hs=spot((.62,0,.87),(8,0,.2),1100,(1,.84,.62),46,.6,.05);hs.parent=r
    box('tl8',(.02,.12,.035),emis('tl8',(1,.03,.01),30),(-.98,0,.83),bevel=.008,parent=r);tp=point((-1.15,0,.80),6,(1,.05,.02),.05,r)
    E_,st=rainbox(1100,((-2.2,2.2),(-3.2,9),(-.1,4.2)),5);car((-1.95,13,0),-pi/2);car((1.9,22,0),pi/2,(.10,.02,.015));area((-1.3,-3.0,2.5),(0,0,1),.8,34,(1,.80,.58));area((0,14,4),(0,1,1),1.8,420,(1,.45,.14));bg=smoke_card((0,20,2.4),12,7,(1,.42,.12),.10,3,2)
    spr=[];rnd=random.Random(4);dm=bpy.data.materials['dm'];b0=sphere('sd',1,dm,None,8,10);b0.location=(0,0,-50)
    for i in range(170):spr.append((inst(b0,(0,0,-9),scale=rnd.uniform(.004,.009)),rnd.uniform(0,14),rnd.gauss(0,.45),rnd.uniform(1.2,3.2),rnd.uniform(1.0,3.2)))
    c=camera((0,-4,1),(0,0,1),32,3.2,(0,0,1))
    def fn(f):
        y=.215*f;r.location=(.10*math.sin(f*.05),y,0);r.rotation_euler=(.045*math.cos(f*.05),0,pi/2);w=-y/.31;B['fw'].rotation_euler.y=-w;B['rw'].rotation_euler.y=-w;st(f)
        for e in E_:e.location.y=y
        for o,p,vx,vy,vz in spr:t=((f+p)%14)/24;yy=.215*(f-((f+p)%14));z=.05+vz*t-4.9*t*t;o.location=(vx*t+.05*vx,yy-.75-vy*t*.5,max(z,-.05))
        t=ss(0,90,f);cam_set(c,(lerp(-.95,.55,t),y-lerp(2.5,3.5,t),lerp(.45,1.15,t)),(.05,y+.6,lerp(.85,1.05,t)),.04*math.sin(f*.05),(0,y,.95),.012,f)
    return fn,[r,B['fw'],B['rw'],c]+E_+[q[0] for q in spr],[(c.data.dof,'focus_distance')]
def home(s):
    set_world((.10,.14,.26),.05);st=mat('st8',rough=.85,noisecol=(2.2,[(.3,(.16,.125,.09)),(.7,(.32,.26,.19))]),bump=(12,.6,.02));pl=mat('pl8',rough=.85,noisecol=(1.5,[(.3,(.42,.29,.18)),(.7,(.52,.37,.24))]),bump=(25,.15,.004));fl=mat('wf',rough=.24,coat=.3,noisecol=(3,[(.3,(.09,.040,.018)),(.7,(.19,.09,.042))]),bump=(18,.15,.002));wd=wood_()
    wall_hole(0,-4,4,4,-.62,.62,.95,2.45,st,.30)
    for i in range(9):
        if not .9<i*.45+.1<2.5:box('gv',(8,.31,.012),mat('gr8',(.05,.04,.03),.9),(0,-.002,i*.45+.1),bevel=0)
    for x in(-.62,.62):box('fr',(.07,.16,1.5),wd,(x,-.05,1.70),bevel=.01)
    for z in(.96,2.44):box('fr',(1.3,.16,.07),wd,(0,-.05,z),bevel=.01)
    box('sil',(1.6,.45,.07),st,(0,-.10,.90),bevel=.02)
    lv=[empty('hl%d'%k,((-.585 if k<0 else .585),-.05,0)) for k in(-1,1)]
    for k,e in zip((-1,1),lv):
        for x in(.02,.565):box('ls',(.045,.04,1.42),wd,(-k*x,0,1.70),bevel=.006,parent=e)
        for z in(1.01,1.70,2.39):box('lh',(.55,.04,.045),wd,(-k*.29,0,z),bevel=.006,parent=e)
    dm=mat('dm',(1,1,1),0,trans=1,ior=1.33,emit=(1,.78,.55),es=.10);b0=sphere('wd',1,dm,None,14,18);b0.location=(0,0,-50);rnd=random.Random(6);RD=[]
    for i in range(420):
        k=rnd.choice((0,1));q=rnd.uniform(.0025,.0085);o=inst(b0,((-1 if k else 1)*rnd.uniform(.05,.53),-.012,rnd.uniform(1.05,2.36)),(0,0,0),1,lv[k]);o.scale=(q,q*.45,q*rnd.uniform(1,1.6))
        if q>.0070:RD.append((o,o.location.z,rnd.uniform(.0008,.004)))
    mesh('fl',[(-3,.1,0),(3,.1,0),(3,5.0,0),(-3,5.0,0)],[(0,1,2,3)],fl,False);box('ce',(6.2,5.2,.1),pl,(0,2.5,3.05),bevel=0)
    for x in(-2.6,2.6):box('sw',(.1,5,3.1),pl,(x,2.5,1.5),bevel=0)
    wall_hole(5.0,-2.7,2.7,3.1,-.40,.62,0,2.17,pl,.18)
    for x in(-.46,.68):box('dj',(.12,.26,2.25),wd,(x,4.99,1.12),bevel=.012)
    box('dj',(1.26,.26,.12),wd,(.11,4.99,2.23),bevel=.012);pv=door_leaf(.62,4.92,1.02);pv.scale=(-1,1,1)
    box('rug',(2.5,2.6,.014),mat('rg8',rough=.95,sheen=.3,noisecol=(8,[(.35,(.16,.022,.010)),(.5,(.42,.085,.014)),(.65,(.20,.10,.05))]),bump=(180,.7,.004)),(.05,3.0,.007),bevel=.004)
    sb,fe=sobia((-1.05,3.55,0));fp=point((-1.05,3.0,.5),30,(1,.38,.09),.10);armchair((1.15,2.65,0),-.75);box('tt',(.46,.46,.035),wd,(.42,1.75,.50),bevel=.01)
    for a in(-.18,.18):
        for b in(-.18,.18):box('tl',(.035,.035,.48),wd,(.42+a,1.75+b,.24),bevel=.004)
    gls=mat('tgl',(1,1,1),.0,trans=1,ior=1.45);tea=mat('tea',(.55,.12,.015),.02,trans=.8,ior=1.33)
    for x,y in((.33,1.70),(.52,1.80)):
        lathe('tg',[(.001,.0),(.026,.0),(.029,.03),(.024,.05),(.032,.085),(.030,.085),(.022,.05),(.027,.03),(.024,.004),(.001,.004)],gls,48,None).location=(x,y,.529);lathe('ti',[(.001,.005),(.0238,.005),(.0262,.03),(.0215,.05),(.027,.070),(.001,.070)],tea,48,None).location=(x,y,.529);lathe('ts',[(.001,.0),(.03,.0),(.055,.009),(.053,.011),(.03,.004),(.001,.003)],mat('ps',(.8,.78,.74),.1,coat=.6),48,None).location=(x,y,.519);smoke_card((x,y,.70),.10,.22,(1,.75,.5),.35,int(x*10),7)
    lamp=lathe('shd',[(.13,0),(.17,-.20),(.168,-.20),(.128,0)],mat('sha',(.8,.55,.32),.8,emit=(1,.55,.22),es=2.2),64,None,closed=True);lamp.location=(1.95,4.2,1.65);tube('lp',[(1.95,4.2,0),(1.95,4.2,1.6)],.012,mat('br',(.55,.32,.1),.25,metal=1),smooth=False);point((1.95,4.2,1.52),46,(1,.60,.28),.06);area((0,2.4,2.9),(0,2.8,0),1.6,46,(1,.66,.36));area((-.9,-1.4,2.6),(0,0,1.5),.8,16,(.55,.72,1))
    box('pf',(.75,.03,.95),wd,(-1.55,4.88,1.65),bevel=.01);box('pc',(.65,.03,.85),mat('art8',rough=.8,noisecol=(2.2,[(.35,(.05,.03,.02)),(.5,(.55,.16,.03)),(.65,(.75,.6,.4))])),(-1.55,4.865,1.65),bevel=0)
    cr,b,l,h=courier();cr.location=(.11,5.75,0);cr.rotation_euler.z=-pi/2;box('stp',(2.4,2.4,.06),st,(.11,6.3,-.03),bevel=.01);bk=area((.9,8.2,2.6),(.1,5.8,1.2),.7,150,(1,.45,.16));area((-1.3,7.4,2.2),(.1,5.8,1.2),.5,60,(.5,.7,1));df=area((.1,4.2,2.5),(.1,5.8,1.1),.5,0,(1,.72,.45));smoke_card((.1,9.2,1.6),6,4,(1,.45,.16),.14,8,2);stm=[smoke_card((.11,5.28,1.52),.42,.42,(1,.72,.45),0,4,4)[0]];mu=[n for n in stm[0].data.materials[0].node_tree.nodes if n.type=='MATH' and not n.inputs[1].is_linked][0].inputs[1]
    for i in range(7):sphere('bk',.09,emis('bk8',(1,.45,.13),14),None,12,16).location=(.1+(i-3)*.75,13,1.0+.5*math.sin(i*2.3))
    E1,s1=rainbox(380,((-1.2,1.2),(-1.9,-.25),(.4,3.0)),31);E2,s2=rainbox(420,((-1.1,1.3),(6.25,8.2),(-.1,2.9)),41);bg,_=burger(b,.085);bg.location=(-.07,0,h-.075);p2=fries(b);p2.location=(.10,.0,h-.15);p2.scale=(1.0,)*3
    c=camera((0,-1.9,1.7),(0,3,1.4),30,2.6,(0,0,1.7));D=138
    def fn(f):
        s1(f);s2(f)
        for o,z,v in RD:o.location.z=1.05+(z-1.05-v*f)%1.31
        op=ss(26,54,f);lv[0].rotation_euler.z=1.5*op;lv[1].rotation_euler.z=-1.5*op
        fe.default_value=9+2.2*nz((f*.35,0,0),1);fp.data.energy=30*(1+.30*nz((f*.35,0,0),1,2))
        k=ss(D,D+26,f);pv.rotation_euler.z=-1.62*k+(.012*math.sin(f*2.6)*math.exp(-min((f-q)%11,9)/3) if 0 else 0);df.data.energy=34*k;q=ss(D+18,D+58,f);cr.location.y=lerp(5.95,5.42,q);cr.location.z=.012*abs(math.sin(q*pi*2));lo=ease_out(D+48,D+70,f,3);l.rotation_euler.x=-1.9*lo;stm[0].location=(.11,cr.location.y-.40,1.45);mu.default_value=.9*lo
        for t in(D-34,D-26,D-18):
            if 0<=f-t<8:pv.rotation_euler.z-=.010*math.sin((f-t)*2.4)*math.exp(-(f-t)/2.5)
        a=ss(-14,112,f);y=lerp(-2.0,1.35,a);b_=ss(D-6,D+66,f);y=lerp(y,3.02,b_);x=lerp(0,.10,ss(60,130,f));z=lerp(1.70,1.42,ss(30,120,f))+.22*ss(D+20,D+70,f);cam_set(c,(x,y,z),lerp((0,3,1.52),lerp((-.62,4,.92),(.11,5.6,1.10),ss(D-30,D+14,f)),ss(20,84,f)),0,lerp(lerp((0,-.05,1.7),(-.4,3.4,.8),ss(18,60,f)),(.11,5.0,1.2),ss(D-20,D+30,f)),.004,f)
    return fn,lv+[pv,cr,l,stm[0],c]+E1+E2+[q[0] for q in RD],[(fe,'default_value'),(fp.data,'energy'),(df.data,'energy'),(mu,'default_value'),(c.data.dof,'focus_distance')]
R={'ride':(ride,88),'home':(home,222)}
if __name__=='__main__':run(R,'r08',None)
