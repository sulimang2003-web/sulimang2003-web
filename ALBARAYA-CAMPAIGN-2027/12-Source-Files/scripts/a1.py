"""REEL 01 scenes: night drone over the town + light routes / converge"""
from kit4 import *
def night(W=.34,EX=()):
    set_world((.045,.085,.20),.55);T,OC=town4(EX=EX);M=bpy.data.materials
    area((-1.2,-.4,1.5),(0,.1,.1),.9,5.5,(.45,.62,1));area((.9,1.0,.7),(0,.1,.1),.5,5,(1,.50,.22));hills(1.6,9,.42,(.010,.018,.040),3);hills(2.6,14,.75,(.016,.028,.060),8)
    # sky glow
    sky=smoke_card((0,3.4,.55),9,2.2,(.9,.34,.12),.10,4,1.2)[0];return T,OC
END=(0.012,-.415)
SRC=[(-.36,.36),(-.14,.40),(.10,.38),(.33,.34),(-.40,.10),(.40,.08),(-.30,-.14),(.32,-.16),(-.18,.20),(.20,.20),(-.10,-.02),(.14,-.06),(.40,.28),(-.42,.25)]
def drone(s):
    T,OC=night();LN=[]
    for i,p in enumerate(SRC):
        q=route(OC,END,p)
        if q:LN.append((glowline(q,.00085 if i<4 else .0006),i))
    if not LN:raise SystemExit('no routes')
    c=camera((0,-.6,.3),(0,0,.1),34,None);c.data.clip_start=.004;c.data.dof.use_dof=True;c.data.dof.aperture_fstop=60
    def fn(f):
        for o,i in LN:q=ss(54+i*1.2,112+i*2.2,f);o.data.bevel_factor_end=max(q,1e-4);o.hide_render=False;o.location.z=0 if q>0.001 else -5
        a=ss(-20,135,f);cam_set(c,(lerp(-.20,.05,a),lerp(-.60,-.36,a),lerp(.16,.40,a)),(lerp(.05,-.0,a),lerp(.16,.12,a),lerp(.13,.07,a)),lerp(.05,-.02,a),(0,.05,.1),.004,f)
    return fn,[c]+[o for o,_ in LN],[(o.data,'bevel_factor_end') for o,_ in LN]+[(c.data.dof,'focus_distance')]

def counter():
    set_world((.10,.12,.2),.04);w=mat('ctr',(.010,.009,.008),.16,coat=.5,bump=(40,.12,.001),rough_noise=(3,.08,.34,.4,.6));box('ct',(9,2.4,.08),w,(0,.4,-.04),bevel=.01)
def pass_(s):
    """one continuous trucking move past three dishes, light route running along the counter"""
    counter();X=(-1.25,0,1.25);b,_=burger(None,.1);b.location=(X[0],0,.0);b.scale=(1.1,)*3
    lathe('bd',[(.001,0),(.20,0),(.205,.006),(.20,.016),(.001,.016)],wood_(),96).location=(X[1],0,0);p=pizza(None,.16);p.location=(X[1],0,.022);p.rotation_euler=(0,0,.4)
    plate(.16).location=(X[2],0,0);k,z=cake(.35,2*pi-.25,.125,seed=2);k.location=(X[2],0,.006);k.rotation_euler.z=-pi/2;f=fries(None);f.location=(X[0]+.24,.10,.035)
    for x in X:
        area((x-.55,.55,.65),(x,0,.06),.35,26,(1,.80,.55));area((x+.45,.50,.45),(x,0,.06),.2,16,(1,.42,.12),sy=.7);area((x,-.75,.6),(x,0,.05),.5,7,(1,.86,.70),sy=.12);smoke_card((x,.05,.26),.42,.40,(1,.80,.62),.20,int(x*7)+3,5)
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.location.y>0:o.visible_glossy=False
    rnd=random.Random(5)
    for i in range(26):sphere('bk',.03,emis('bk',(1,.46+rnd.random()*.2,.15),12),None,12,16).location=(rnd.uniform(-2.4,2.4),rnd.uniform(1.5,2.3),rnd.uniform(.12,.75))
    pts=[Vector((-2.6+i*.04,-.17+.035*math.sin(i*.33),.004)) for i in range(131)];g=glowline(pts,.0026,8);c=camera((-1.3,-.6,.2),(-1.25,0,.06),52,3.2,(0,-.05,.06))
    def fn(f):
        # holds on every dish with a slow drift, fast moves between
        u=X[0]+(X[1]-X[0])*ss(23,31,f)+(X[2]-X[1])*ss(50,58,f)+.0016*(f-(14 if f<27 else 40 if f<54 else 70));g.data.bevel_factor_end=min(1,max(.001,(u+2.6+.34)/5.2));cam_set(c,(u-.10,-.74+.05*math.sin(f*.11),.27),(u,0,.085),0,(u,-.07,.07),.004,f)
    return fn,[c],[(g.data,'bevel_factor_end'),(c.data.dof,'focus_distance')]
def converge(s):
    set_world((.10,.13,.24),.03);studio_floor(.10);b,l,h=brand_box(.42);b.location=(0,0,0);r,B=motorcycle();r.location=(.95,1.9,0);r.rotation_euler.z=.30
    for q,e in(('drl',14),('beam',16)):B[q].node_tree.nodes['Emission'].inputs[1].default_value=e
    area((-1.6,1.2,1.7),(0,0,.3),.5,60,(1,.42,.12),sy=1.6);area((1.6,-.6,1.8),(0,0,.25),.6,38,(1,.90,.80));area((0,-2.2,1.1),(0,0,.25),1.2,14,(1,.85,.7),sy=.2);area((-.4,3.6,2.2),(.3,1.3,.7),.4,150,(1,.50,.2),sy=2.4);smoke_card((0,3.4,.8),7,3.4,(1,.42,.14),.16,4,3)
    G=[];gl=point((0,0,.30),0,(1,.45,.12),.06)
    for i in range(16):
        a=i/16*2*pi+.17;R=4.2;P_=[Vector((lerp(R,.10,t)*math.cos(a+.75*math.sin(t*3+i)*(1-t)),lerp(R,.10,t)*math.sin(a+.75*math.sin(t*3+i)*(1-t)),.005)) for t in np.linspace(0,1,60)]
        for t in range(8):q=t/7;P_.append(Vector((.0,0,0))+Vector((lerp(.10,.0,q)*math.cos(a),lerp(.10,0,q)*math.sin(a),.005)))
        G.append((glowline(P_,.0036,8),i))
    c=camera((0,-3,1),(0,0,.3),42,3.6,(0,-.2,.25))
    def fn(f):
        for o,i in G:e=ss(0+(i%5)*2,26+(i%5)*2,f);st=ss(16+(i%5)*2,42+(i%5)*2,f);o.data.bevel_factor_end=max(e,.002);o.data.bevel_factor_start=min(st,e-.001 if e>.002 else 0)
        q=ss(20,38,f);gl.data.energy=60*q*(1-.75*ss(42,50,f));l.rotation_euler.x=-1.75*(1-ss(38,48,f)**1.6)-.07*math.sin(pi*min(max((f-48)/5,0),1));b.location.z=.02*math.sin(pi*min(max((f-47)/6,0),1))
        t=ss(0,62,f);cam_set(c,(lerp(-.85,.42,t),lerp(-2.0,-1.75,t),lerp(1.5,.62,t)),(0,.1,lerp(.12,.30,t)),0,(0,-.21,.22),.006,f)
    return fn,[c,l,b],[(o.data,p) for o,_ in G for p in('bevel_factor_end','bevel_factor_start')]+[(gl.data,'energy'),(c.data.dof,'focus_distance')]
R={'drone':(drone,130),'pass':(pass_,84),'converge':(converge,66)}

