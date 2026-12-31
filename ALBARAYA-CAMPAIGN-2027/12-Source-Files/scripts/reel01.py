import sys;from street import *
STOP=20
def rain(n,vol,r,seed,dm):
    rnd=random.Random(seed);e=empty('rain');b=sphere('dp',1,dm,None,10,14);b.location=(0,0,-50);D=[]
    for i in range(n):
        p=[rnd.uniform(a,c) for a,c in vol];q=rnd.uniform(*r);D.append(inst(b,p,(rnd.uniform(-.2,.2),rnd.uniform(-.2,.2),0),(q*.9,q*.9,q*rnd.uniform(1.0,1.7)),e))
    return e,D
def common(w=720,h=1280,spp=8,blur=True):
    s=reset(w,h,spp,blur,exposure=.25); s.cycles.transmission_bounces=4; street(); dm=mat('dm',(1,1,1),0,trans=1,ior=1.33,emit=(1,.78,.55),es=.035); return s,dm
def oranges(n,c,spread,seed,parent=None):
    rnd=random.Random(seed);m=mat('orng',rough=.38,coat=.35,sss=.2,ssr=(1,.4,.1),sscale=.01,noisecol=(6,[(.3,(.80,.17,.008)),(.7,(.92,.30,.015))]),bump=(260,.5,.003),coord='Object');st=mat('ostem',(.10,.16,.03),.7);O=[]
    for i in range(n):
        o=sphere('or',.038,m,parent,36,48);t=(i+.5)/n;o.location=Vector(c)+Vector((rnd.gauss(0,1)*spread[0],rnd.gauss(0,1)*spread[1],rnd.uniform(-1,1)*spread[2]));o.rotation_euler=[rnd.uniform(0,6) for _ in range(3)]
        q=lathe('st',[(.001,.0385),(.005,.0385),(.007,.0365)],st,10,o);O.append(o)
    return O
def freeze(s,dm):      # hook: storm, then the world halts; camera keeps moving
    e,_=rain(1500,((-1.8,1.8),(-1.2,8),(-.2,4.6)),(.0035,.0075),1,dm); e2,_=rain(420,((-.8,.8),(-.75,2.2),(.75,2.3)),(.004,.0085),2,dm)
    u=umbrella(); O=oranges(15,(.12,1.25,1.12),(.17,.2,.55),4); bg=bag(); bg.location=(.42,1.35,1.72); pg=[pigeon() for _ in range(5)]
    car((-1.75,9.5,0),-pi/2-.03); car((1.6,15,0),pi/2,(.12,.02,.015)); k=area((1.3,-.9,2.6),(.1,1.3,1.3),.8,38,(1,.85,.68)); area((-1.6,3.2,2.3),(.1,1.2,1.3),.6,60,(1,.5,.18)); area((.9,5.5,3.4),(0,.5,1.4),1.2,210,(1,.72,.45)); area((-.9,-1.2,.9),(0,1.2,1.3),.5,9,(.7,.82,1))
    cam=camera((0,-2,1.3),(0,2,1.4),32,3.2,(.1,1.2,1.3))
    base=[o.location.copy() for o in O];rb=[Vector(o.rotation_euler) for o in O];P=[(-.7,3.2,2.35,.5),(.35,4.0,2.75,.2),(-.2,5.2,3.2,-.3),(.95,3.0,2.45,2.6),(-1.2,5,2.9,.1)]
    def fn(f):
        t=min(f,STOP);k=(t-STOP); e.location.z=-(k*.33); e2.location.z=-(k*.33); d=k/24
        u.location=(-.80+.9*d,2.7+.5*d,2.02-.25*d);u.rotation_euler=(.75+.8*d,-.65+1.2*d,.4+d)
        for o,b,r in zip(O,base,rb): o.location=b+Vector((0,0,-2.2*d+.0));o.rotation_euler=r+Vector((3*d,2*d,0))
        bg.location=(.40,1.4,1.74-.8*d);bg.rotation_euler=(.25+.6*d,2.35+.8*d,.2)
        for p,(x,y,z,a) in zip(pg,P): p.location=(x+1.2*d*math.cos(a),y+1.2*d*math.sin(a),z+.3*d);p.rotation_euler=(.2,-.25,a);p.scale=(1.35,)*3
        g=ss(STOP-4,100,f); cam_set(cam,lerp((.0,-1.15,1.22),(-.20,.0,1.40),g),lerp((0,2.2,1.42),(.10,1.9,1.38),g),.07*g,(.12,1.25,1.3),.05*(f<STOP),f*3)
    return fn,[e,e2,u,bg,cam]+O+pg,[(cam.data.dof,'focus_distance')]
def ride(s,dm):        # the only thing that moves
    r,B=motorcycle(); rider(r); setE=lambda m,v:setattr(m.node_tree.nodes['Emission'].inputs[1],'default_value',v); setE(B['drl'],16);setE(B['beam'],55)
    r.rotation_euler.z=-pi/2; hs=spot((.62,0,.87),(8,0,.2),900,(1,.86,.66),46,.6,.05); hs.parent=r
    hs.rotation_mode='QUATERNION'; e,D=rain(1700,((-1.7,1.7),(-2.2,9),(0,3.6)),(.0035,.008),7,dm)
    car((-1.9,11.5,0),-pi/2-.03); O=oranges(5,(-.75,.6,1.35),(.12,.3,.4),9); area((.9,-1.6,2.4),(0,1.5,.9),.8,45,(1,.85,.7)); area((0,9,3.2),(0,2,1),1.6,160,(1,.45,.14)); pg=[pigeon() for _ in range(3)]
    for p,(x,y,z,a) in zip(pg,[(.75,2.6,2.1,2.6),(-.9,3.6,2.5,.4),(.3,5,2.9,1)]): p.location=(x,y,z);p.rotation_euler=(.2,-.25,a);p.scale=(1.35,)*3
    cam=camera((0,-3,1),(0,2,1),38,3.5,(0,2,1)); N=[(o,o.location.copy()) for o in D if abs(o.location.x)<.95 and o.location.z<2.1]
    def yb(f): return 9.5-10.6*(f/92)**1.05
    def fn(f):
        y=yb(f); r.location=(.12+.10*math.sin(f*.035),y,0); r.rotation_euler=(.05*math.cos(f*.035+.4),0,-pi/2); w=-y/.31; B['fw'].rotation_euler.y=w;B['rw'].rotation_euler.y=w
        for o,p in N:
            a=max(0,(p.y-(y-.75))); q=1-math.exp(-a*2.2); dx=p.x-.1; dz=p.z-.9; n=math.hypot(dx,dz)+.05; o.location=p+Vector((dx/n,.25,dz/n*.7))*q*.75*max(0,1.1-n*.55)
        cam_set(cam,(lerp(-.62,-1.0,ss(40,92,f)),-2.35+.006*f,lerp(.62,.95,ss(0,92,f))),(.05,min(y,3.5)*.5+.5 if y>0 else .4+y*.45,lerp(1.15,1.02,ss(0,80,f))),0,(.1,max(y-.6,-1.3),.95),.01,f)
    return fn,[r,B['fw'],B['rw'],cam]+[o for o,_ in N],[(cam.data.dof,'focus_distance')]
LAND=30
def door(s,dm):        # bag touches the step -> time restarts
    st=mat('dst',rough=.8,noisecol=(3,[(.3,(.22,.165,.11)),(.7,(.36,.28,.2))]),bump=(14,.5,.02)); wd=mat('wood',rough=.42,coat=.25,noisecol=(6,[(.3,(.07,.026,.010)),(.7,(.17,.07,.028))]),bump=(22,.3,.006)); dk=mat('br',(.55,.32,.1),.25,metal=1); C=Vector((0,30,0))
    X=60 # isolated set
    fl=mat('dfl',rough=.3,noisecol=(4,[(.3,(.06,.05,.04)),(.7,(.12,.10,.08))]),bump=(30,.3,.005),rough_noise=(1.6,.04,.4,.42,.58)); mesh('gf',[(X-6,-8,0),(X+6,-8,0),(X+6,3,0),(X-6,3,0)],[(0,1,2,3)],fl,False)
    for sx in(-1,1): box('wl',(3,.4,5),st,(X+sx*2.12,1.0,2.5),bevel=.02); box('jm',(.16,.5,2.6),st,(X+sx*.64,.92,1.3),bevel=.03)
    box('lt',(1.5,.5,.24),st,(X,.92,2.66),bevel=.03); box('ww',(1.4,.4,2.4),st,(X,1.0,3.95),bevel=.02); box('stp',(1.9,.9,.14),st,(X,.42,.07),bevel=.02,seg=4)
    for i in range(10): 
        for sx in(-1,1): box('blk',(.0,.0,.0) if 0 else (3.02,.42,.012),mat('gr',(.05,.04,.03),.9),(X+sx*2.12,.99,.45*i+.2),bevel=0)
    pv=empty('hinge',(X-.55,.88,.14)); box('dr',(1.1,.06,2.36),wd,(.55,0,1.18),bevel=.008,parent=pv)
    for a in range(2):
        for b in range(3): box('pn',(.4,.03,.58),wd,(.29+a*.52,-.035,.44+b*.74),bevel=.014,seg=3,parent=pv)
    sphere('kn',.034,dk,pv,20,28).location=(1.0,-.09,1.1); box('num',(.12,.01,.05),dk,(.55,-.04,2.2),bevel=.004,parent=pv)
    pl=mat('pl',(.52,.40,.28),.85,bump=(20,.2,.01)); rf=mat('rf',rough=.18,coat=.3,noisecol=(2,[(.3,(.10,.05,.025)),(.7,(.17,.09,.045))]))
    for q in ((.1,4.2,3.2,-1.25,3.1,1.6),(.1,4.2,3.2,1.25,3.1,1.6),(2.6,.1,3.2,0,5.2,1.6),(2.6,4.2,.1,0,3.1,3.1)): box('in',q[:3],pl,(X+q[3],q[4],q[5]),bevel=0)
    box('if',(2.5,4.4,.1),rf,(X,3.05,.10),bevel=0); box('rug',(.8,3,.012),mat('rug',ORANGE,.95,bump=(200,.6,.004)),(X,2.9,.157),bevel=.004)
    box('pic',(.8,.05,1.0),dk,(X,5.13,1.75),bevel=.012); box('pic2',(.68,.05,.88),mat('art',rough=.7,noisecol=(3,[(.35,(.02,.02,.02)),(.5,ORANGE),(.65,(.7,.6,.45))])),(X,5.115,1.75),bevel=0)
    box('tb',(.9,.3,.05),wd,(X,4.9,.95),bevel=.01); [box('tl',(.05,.05,.8),wd,(X+a,4.9,.55),bevel=.005) for a in(-.4,.4)]
    sphere('gl',.13,emis('gb',(1,.62,.3),9),None,24,32).location=(X,3.0,2.62); tube('gc',[(X,3.0,3.1),(X,3.0,2.7)],.008,dk,smooth=False); point((X,2.8,2.35),60,(1,.62,.32),.13); inn=area((X,2.6,1.7),(X,0,.3),1.0,0,(1,.62,.3),sy=1.8)
    lamp=box('sc',(.13,.12,.24),emis('sc',(1,.6,.26),14),(X+.98,.72,1.95),bevel=.03); point((X+.98,.55,1.95),26,(1,.6,.28),.08); fa=[area((X-1.6,-2.2,2.7),(X,.3,.4),1,55,(.75,.85,1)),area((X+1.2,-1.8,1.4),(X,.2,.4),.6,20,(1,.75,.5))]
    for o in fa:o.visible_glossy=False
    es=dm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    b=bag(); b.scale=(1.35,)*3; dv=[(o,Vector(o.location)) for o in []]
    e,_a=rain(1500,((X-1.4,X+1.4),(-1.55,.35),(-.1,3.6)),(.0032,.007),11,dm); e2,_b=rain(1500,((X-1.4,X+1.4),(-1.55,.35),(3.6,7.4)),(.0032,.007),12,dm); e3,_c=rain(1500,((X-1.4,X+1.4),(-1.55,.35),(7.4,11.2)),(.0032,.007),13,dm)
    for o in _a+_b+_c:
        if abs(o.location.x-X)<.34 and o.location.y>-1.9: o.location.x+=math.copysign(.45,o.location.x-X)
    O=oranges(4,(X+.55,-1.0,1.1),(.12,.25,.35),3); ob=[o.location.copy() for o in O]
    rip=[];rm=mat('rip',(1,1,1),0,trans=1,ior=1.2,emit=(1,.7,.45),es=.03); rnd=random.Random(3)
    for i in range(70): o=lathe('rp',[(1+.05*math.cos(q),.05*math.sin(q)) for q in np.linspace(0,2*pi,7)[:-1]],rm,28,None,closed=True,sharp=0) if i==0 else inst(rip[0][0]); rip.append((o,(X+rnd.uniform(-1.1,1.1),rnd.uniform(-2.4,-.1),.004),rnd.uniform(0,12)))
    cam=camera((X,-3,1),(X,.5,.8),40,4,(X,.1,.4))
    def fn(f):
        q=min(f/LAND,1); b.location=(X,.18,.14+.62*(1-q)**1.6+.0); b.rotation_euler=(.10*(1-q),0,-.10-.35*(1-q)); sq=.05*math.exp(-max(f-LAND,0)/3)*math.cos((f-LAND)*.9)*(f>=LAND); b.scale=(1.35*(1+sq*.4),1.35*(1+sq*.4),1.35*(1-sq))
        k=max(f-LAND,0); L=11.4 
        z=k*.33
        for i,x in enumerate((e,e2,e3)): x.location.z=(3.8*i-z+3.8)%11.4-3.8-3.8*i
        for o,p in zip(O,ob): d=k/24; o.location=(p.x+.1*d,p.y,max(.037,p.z-4.6*d*d)); 
        for o,p,ph in rip:
            t=((k+ph)%12)/12 if k>2 else 0; o.location=p; o.scale=(max(.055*t,1e-4),)*2+(max(.02*(1-t),1e-4),) if k>2 else (1e-4,)*3
        es.default_value=lerp(.035,.95,ss(0,5,k))
        op=ss(LAND+16,LAND+44,f); pv.rotation_euler.z=1.45*op; inn.data.energy=60*op
        t=ss(0,LAND+70,f); cam_set(cam,(X+lerp(-.75,-.22,t),lerp(-2.0,-3.0,t),lerp(.42,.85,t)),(X+.02,.4,lerp(.62,.76,t)),0,(X,.1,.4),.03*math.exp(-k/4)*(k>0)+.004,f*2)
    return fn,[b,e,e2,e3,pv,cam]+O+[r[0] for r in rip],[(inn.data,'energy'),(cam.data.dof,'focus_distance'),(es,'default_value')]
R={'freeze':(freeze,92),'ride':(ride,92),'door':(door,126)}
def build(shot,**k):
    if shot=='door':
        s=reset(k.get('w',720),k.get('h',1280),k.get('spp',10),k.get('blur',True),exposure=.25); set_world((.10,.14,.26),.06); dm=mat('dm',(1,1,1),0,trans=1,ior=1.33,emit=(1,.78,.55),es=.035)
    else: s,dm=common(**k)
    return (s,)+tuple(R[shot][0](s,dm))
if __name__=='__main__':
    shot=sys.argv[2]
    if sys.argv[1]=='still':
        s,fn,o,d=build(shot,w=360,h=640,spp=8,blur=False)
        for f in map(int,sys.argv[3:]): fn(f); render(P+f'stills/r1_{shot}_{f:03d}.png')
    else:
        s,fn,o,d=build(shot); bake(fn,0,R[shot][1],o,d); a,b=int(sys.argv[3]),int(sys.argv[4]); render(P+f'frames/r1_{shot}',range(a,b))
