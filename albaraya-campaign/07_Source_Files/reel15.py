from kit3 import *
import reel08
IMG=TEX+'loop.jpg'
K=14.0
if os.path.exists(P+'frames/r08_home/0214.png') and not os.path.exists(P+'tex/.final'):
    import shutil;Image.open(P+'frames/r08_home/0214.png').convert('RGB').save(IMG,quality=97);open(P+'tex/.final','w').close()
def knit():
    return mat('knit',rough=.95,sheen=.5,noisecol=(40,[(.35,(.50,.085,.010)),(.65,(.78,.18,.025))]),bump=(330,1,.0016))
def holder(parent,w=.075):
    """phone held by two knitted gloves, screen facing -y; returns root"""
    e=empty('hold',parent=parent);p,S=phone([IMG],e,w);p.rotation_euler.z=pi
    m=knit();cu=mat('cuff',rough=.9,sheen=.4,noisecol=(60,[(.3,(.045,.042,.04)),(.7,(.09,.085,.08))]),bump=(260,.8,.0012));h=w*2.05
    for s in(-1,1):
        # palm behind the phone, thumb over the front edge
        limb([(s*.075,.028,-.105),(s*.062,.024,-.070),(s*.050,.020,-.030),(s*.040,.018,.004)],[.026,.031,.030,.020],m,e,flat=1,n=40,wr=.001,seed=s+2)
        limb([(s*.060,.010,-.104),(s*.054,-.004,-.089),(s*.043,-.0125,-.080),(s*.031,-.0150,-.0755)],[.0145,.0135,.0125,.0100],m,e,n=30,k=18,wr=.0006)
        for i in range(4):z=-.028+i*.021;limb([(s*.046,.020,z),(s*.0465,.009,z+.002),(s*.0435,-.0005,z+.004)],[.0105,.0105,.0085],m,e,n=20,k=16)
        limb([(s*.076,.030,-.108),(s*.115,.060,-.200),(s*.190,.130,-.300)],[.031,.044,.058],cu,e,wr=.006,seed=s+9)
    return e
def person(parent):
    """hooded viewer seen from behind only"""
    r=empty('viewer',parent=parent);m=mat('hood',rough=.92,sheen=.5,noisecol=(50,[(.3,(.20,.185,.165)),(.7,(.34,.31,.28))]),bump=(420,.8,.001))
    v=[];st=[(.40,.24,.15),(.60,.25,.155),(.78,.255,.15),(.92,.245,.135),(1.02,.19,.115),(1.08,.12,.105),(1.12,.10,.10)]
    for z,hw,hd in st:
        for j in range(40):a=2*pi*j/40;v.append((hw*math.cos(a),hd*math.sin(a),z+.0*math.cos(a)))
    mesh('tors',v,grid_faces(len(st),40),m,True,r,2);h=sphere('hood',.135,m,r,40,56)
    for q in h.data.vertices:
        c=q.co;c*=1+.05*nz(c*8,1.5,3);c.x*=.86;c.z*=1.10
        if c.y<-.02:c.z+=.018*math.exp(-(c.x/.03)**2)
    h.location=(0,.0,1.25)
    tube('sm',[(0,-.137*math.cos(a)*1.02,1.25+.15*math.sin(a)*1.01) for a in np.linspace(-.7,1.3,12)],.003,m,r)
    for s in(-1,1):limb([(s*.20,.02,1.0),(s*.29,.10,.84),(s*.27,.28,.76),(s*.19,.40,.80)],[.085,.075,.062,.055],m,r,wr=.010,seed=s+5)
    return r
def room(parent=None):
    """living-room corner that will turn out to live inside the box; z=0 floor"""
    r=empty('room',parent=parent);wd=wood_();fl=mat('wf',rough=.24,coat=.3,noisecol=(3,[(.3,(.09,.040,.018)),(.7,(.19,.09,.042))]),bump=(18,.15,.002));box('fl',(5.0,5.0,.04),fl,(0,0,-.02),bevel=.01,parent=r)
    for i in range(24):box('ps',(.008,5.0,.002),mat('psm',(.02,.01,.005),.8),(-2.5+i*.21,0,.0005),bevel=0,parent=r)
    box('rug',(3.2,2.5,.02),mat('rg8',rough=.95,sheen=.3,noisecol=(8,[(.35,(.16,.022,.010)),(.5,(.42,.085,.014)),(.65,(.20,.10,.05))]),bump=(180,.7,.004)),(0,.2,.012),bevel=.004,parent=r)
    f=mat('fab',rough=.9,sheen=.5,noisecol=(60,[(.3,(.16,.085,.040)),(.7,(.24,.135,.07))]),bump=(400,.5,.001))
    # sofa faces +y (its back towards the camera)
    box('sb',(2.0,.85,.26),f,(0,-.55,.30),bevel=.08,seg=6,parent=r);box('sk',(2.0,.24,.80),f,(0,-.93,.55),(.12,0,0),.10,6,r)
    for s in(-1,1):box('sa',(.22,.90,.55),f,(s*1.02,-.56,.38),bevel=.09,seg=6,parent=r);box('cu',(.85,.60,.16),f,(s*.45,-.48,.50),bevel=.07,seg=6,parent=r);box('pl',(.42,.14,.42),mat('pil%d'%s,ORANGE if s>0 else (.55,.48,.38),.9,sheen=.4,bump=(200,.6,.002)),(s*.72,-.68,.76),(.25,s*.3,0),.06,6,r)
    for a in(-.9,.9):
        for b in(-.85,-.2):box('sl',(.05,.05,.18),wd,(a,b,.09),bevel=.006,parent=r)
    sb,fe=sobia((1.55,1.25,0));sb.parent=r;box('ct',(1.0,.50,.045),wd,(0,.62,.40),bevel=.012,parent=r)
    for a in(-.42,.42):
        for b in(-.18,.18):box('cl',(.04,.04,.38),wd,(a,.62+b,.19),bevel=.004,parent=r)
    box('tvs',(1.9,.40,.42),wd,(-.35,2.05,.21),bevel=.012,parent=r);box('sh',(1.3,.24,.04),wd,(-.7,2.30,1.75),bevel=.006,parent=r)
    rnd=random.Random(3)
    x=-1.28
    while x<-.25:w=rnd.uniform(.025,.06);h=rnd.uniform(.19,.29);box('bk',(w,.17,h),mat('bk%d'%rnd.randrange(5),[(.45,.08,.02),(.06,.10,.10),(.55,.42,.24),(.03,.03,.03),(.22,.06,.03)][rnd.randrange(5)],.7),(x,2.30,1.77+h/2),bevel=.003,parent=r);x+=w+.004
    pt=lathe('pot',[(.001,0),(.10,0),(.14,.22),(.13,.22),(.09,.02),(.001,.18)],mat('pot',(.50,.14,.05),.7),48,r);pt.location=(-1.95,1.7,0);lf=mat('leaf',rough=.4,coat=.2,sss=.1,noisecol=(20,[(.3,(.020,.07,.015)),(.7,(.05,.14,.03))]))
    for i in range(26):
        a=i*2.4;L=rnd.uniform(.35,.75);el=rnd.uniform(.5,1.25);v=[]
        for k in range(9):
            t=k/8;q=el-1.1*t*t;p=Vector((math.cos(a)*L*t*math.cos(q*.8),math.sin(a)*L*t*math.cos(q*.8),L*t*math.sin(max(q,.1))+.2));w=.05*math.sin(pi*min(t*1.02,1))**.7;n=Vector((-math.sin(a),math.cos(a),0))
            for u in(-1,0,1):v.append(p+n*w*u+Vector((0,0,.012*abs(u))))
        mesh('lf',v,grid_faces(9,3,wrap_k=False),lf,True,r).location=(-1.95,1.7,0)
    lm=lathe('shd',[(.15,0),(.21,-.24),(.208,-.24),(.148,0)],mat('sha',(.8,.55,.32),.8,emit=(1,.55,.22),es=2.2),64,r,closed=True);lm.location=(-1.65,-.55,1.62);tube('lp',[(-1.65,-.55,0),(-1.65,-.55,1.58)],.013,mat('br',(.55,.32,.1),.25,metal=1),r,smooth=False)
    for i,(x,y) in enumerate(((-.2,.58),(.22,.68))):lathe('ts',[(.001,.0),(.04,.0),(.065,.012),(.06,.014),(.03,.004),(.001,.003)],mat('ps',(.8,.78,.74),.1,coat=.6),48,r).location=(x,y,.424);lathe('ti',[(.001,.005),(.026,.005),(.028,.03),(.024,.05),(.030,.085),(.001,.080)],mat('tea',(.45,.09,.012),.05,coat=1),48,r).location=(x,y,.434)
    return r,fe
def zoom(s):
    set_world((.10,.12,.20),.05);b,l,h=brand_box(.40*K);l.rotation_euler.x=-1.95;r,fe=room();r.location=(0,0,.55);v=person(r);v.location=(0,-.50,.13);hd=holder(r);hd.location=(0,.05,1.08);hd.rotation_euler.x=-.18;bpy.context.view_layer.update()
    S=hd.matrix_world@Vector((0,-.0052,0));N=(hd.matrix_world.to_quaternion()@Vector((0,-1,0))).normalized();U=(hd.matrix_world.to_quaternion()@Vector((0,0,1))).normalized()
    fp=point((1.55,.75,1.05),70,(1,.38,.09),.10);lp=point((-1.65,-.55,2.05),95,(1,.60,.28),.08);kl=area((-1.2,-1.6,4.4),(0,0,1),1.4,150,(1,.70,.44));sc=area(S+N*.02,S+N,.07,.10,(1,.75,.5),sy=.14)
    wd=mat('wt9',rough=.35,coat=.3,noisecol=(.45,[(.3,(.05,.020,.009)),(.7,(.13,.055,.023))]),bump=(2,.3,.05));box('tb',(70,48,.8),wd,(0,8,-.4),bevel=.1);X1=area((-12,-13,19),(0,0,5),5,3600,(1,.82,.62));area((14,7,13),(0,0,4),4,4200,(1,.45,.15));area((0,14,16),(0,0,4),6,1800,(1,.66,.40));smoke_card((0,28,11),70,42,(1,.42,.13),.010,6,.17);rnd=random.Random(3)
    for i in range(9):sphere('bk',.7,emis('bk15',(1,.48,.16),14),None,12,16).location=((i-4)*5.9+rnd.uniform(-1,1),38+rnd.uniform(-3,6),7.7+rnd.uniform(-3,5))
    G=empty('gnt',(0,-.40*K-.1,.045*K),l);glove(mat('gk',(.013,.013,.014),.6,bump=(300/K,.4,.001*K)),G,(.0,.02*K,.012*K),(.0,-.10,pi/2),1.1*K,.35);limb([(0,-.05*K,.012*K),(0,-.20*K,.03*K),(.03*K,-.55*K,.12*K)],[.040*K,.055*K,.070*K],mat('sl5',(.012,.012,.013),.6,bump=(35/K,.6,.012*K)),G,wr=.006*K)
    c=camera((0,-1,1.6),(0,0,1.6),35,None);c.data.clip_start=.003;c.data.dof.use_dof=True;c.data.dof.aperture_fstop=60
    # exponential pull: (frame, position, target)
    d0=(.0697)*35/ (36*9/16)*1.0
    Q=[(0,S+N*d0,S),(26,S+N*.24+U*.015,S-U*.005),(42,Vector((.50,-.40,1.98)),Vector((.03,.05,1.62))),(62,Vector((.44,-1.40,2.26)),Vector((.02,.05,1.58))),(94,Vector((.30,-2.1,6.3)),Vector((0,.25,.9))),(122,Vector((-.6,-5.2,15.2)),Vector((0,.0,1.4))),(146,Vector((-1.9,-14.8,14.0)),Vector((0,0,3.5))),(176,Vector((-2.2,-16.5,12.2)),Vector((0,0,3.3)))]
    def at(f,i):
        j=max(k for k in range(len(Q)-1) if Q[k][0]<=max(f,0));a,b_=Q[j],Q[j+1];t=(max(f,0)-a[0])/(b_[0]-a[0]);p=[Q[min(max(k,0),len(Q)-1)] for k in(j-1,j,j+1,j+2)]
        def tan(k0,k1,k2):return (k2[i]-k0[i])/max(k2[0]-k0[0],1e-6)
        m1=tan(p[0],p[1],p[2]);m2=tan(p[1],p[2],p[3]);L=b_[0]-a[0]
        if j==0:m1=(b_[i]-a[i])*0
        # limit tangents so the first moves stay on the lens axis
        g=min(1,3*(b_[i]-a[i]).length/max(m2.length*L,1e-6)) if hasattr(m2,'length') else 1;m2=m2*min(g,1);g=min(1,3*(b_[i]-a[i]).length/max(m1.length*L,1e-6));m1=m1*min(g,1)
        h00=2*t**3-3*t*t+1;h10=t**3-2*t*t+t;h01=-2*t**3+3*t*t;h11=t**3-t*t;return a[i]*h00+m1*L*h10+b_[i]*h01+m2*L*h11
    def fn(f):
        p=at(f,1);g=at(f,2);cam_set(c,p,g,0,lerp(S,g,ss(20,90,f)),0,f)
        fe.default_value=9+2.2*nz((f*.35,0,0),1);fp.data.energy=70*(1+.30*nz((f*.35,0,0),1,2));k=ss(134,150,f);cl=ss(148,166,f)**1.4;l.rotation_euler.x=-1.95*(1-cl)-.03*math.exp(-max(f-166,0)/2)*(f>166);G.location=lerp((0,-.40*K-3.0,.045*K+9),(0,-.40*K-.1,.045*K),k);G.location.z+=0 if f<170 else .25*(f-170)
        v.rotation_euler=(.012*math.sin(f*.05),0,.02*math.sin(f*.04))
    return fn,[c,l,G,v],[(fe,'default_value'),(fp.data,'energy'),(c.data.dof,'focus_distance')]
def rideby(s):
    street(seed=12);r,B=motorcycle();rider(r);S=lambda m,v:setattr(m.node_tree.nodes['Emission'].inputs[1],'default_value',v);S(B['drl'],16);S(B['beam'],55);hs=spot((.62,0,.87),(8,0,.2),900,(1,.84,.62),46,.6,.05);hs.parent=r;r.rotation_euler.z=pi/2;car((-1.95,30,0),-pi/2);area((1.6,0,2.8),(0,8,1),1,170,(1,.8,.6)).parent=r;ap=point((-1.0,-.9,1.7),95,(1,.78,.52),.25,r);c=camera((0,-4,1),(0,0,1),26,3.2,(0,0,1))
    def fn(f):
        y=.42*f;r.location=(.25*math.sin(f*.07),y,0);r.rotation_euler=(.16*math.cos(f*.07),0,pi/2);B['fw'].rotation_euler.y=B['rw'].rotation_euler.y=y/.31;t=ss(0,50,f);A=lerp(-2.55,-.70,t);cam_set(c,(1.95*math.cos(A)+.15,y+2.6*math.sin(A),lerp(.55,1.25,t)),(0,y-.05,lerp(.80,1.02,t)),lerp(.10,-.04,t),(0,y-.2,.95),.018,f*2)
    return fn,[r,B['fw'],B['rw'],c],[(c.data.dof,'focus_distance')]
def loop(s):
    """resident's view: the real courier at the door, then the phone shows the same picture and swallows the frame"""
    fn8,ob,da=reel08.home(s);bpy.context.scene.camera;c=ob[[o.type for o in ob].index('CAMERA')];hd=holder(None);kl=point((0,0,0),1.1,(1,.80,.6),.06);d0=(.0697)*35/(36*9/16)*1.0
    def fn(f):
        fn8(126+f if f<88 else 214);t=ss(52,82,f);z=ss(78,104,f);m=c.matrix_basis.copy() if 0 else None;bpy.context.view_layer.update();M=c.matrix_world.copy();c.data.lens=lerp(30,35,ss(60,86,f));dist=lerp(.30,d0,z);off=lerp(Vector((.03,-.42,-dist)),Vector((0,0,-dist)),t);hd.matrix_world=M@Matrix.Translation(off)@Matrix.Rotation(-pi/2-.30*(1-t),4,'X');kl.location=M@Vector((-.12,.10,-dist+.15));q=c.data.dof;q.focus_distance=lerp(q.focus_distance,dist,ss(58,80,f));q.aperture_fstop=lerp(2.6,16,ss(66,96,f))
    return fn,ob+[hd,kl],da+[(c.data,'lens'),(c.data.dof,'aperture_fstop')]
R={'zoom':(zoom,176),'ride':(rideby,46),'loop':(loop,106)}
if __name__=='__main__':run(R,'r15',None)
