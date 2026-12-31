"""campaign 2027 kit: uniformed courier, bundled customer, night town with light routes, bread, knit hands"""
from kit3 import *
import reel14,inspect,heapq
def uni():
    M=bpy.data.materials
    if M.get('uj'):return
    mat('uj',(.016,.016,.017),.62,bump=(60,.55,.004),sheen=.15);mat('uo',(.86,.12,.009),.55,bump=(60,.5,.003),sheen=.2);mat('ur',(.66,.66,.63),.28,metal=.45,coat=.4);mat('ug',(.012,.012,.012),.7,bump=(220,.5,.001));mat('uh',(.010,.010,.011),.13,coat=1);mat('uv',(.55,.10,.010),.05,metal=1,coat=1)
def helmet(parent,loc=(.03,0,1.66),s=1):
    uni();M=bpy.data.materials;H=empty('hel',loc,parent);H.scale=(s,)*3
    h=sphere('he',.145,M['uh'],H,44,64);h.scale=(1.12,.95,1.03);lo=lathe('nk',[(.112,-.115),(.120,-.105),(.118,-.09),(.10,-.09)],M['ug'],64,H,closed=True)
    v=[];n,m=16,34
    for i in range(n):
        for j in range(m):e=lerp(-.36,.36,i/(n-1));a=lerp(-1.28,1.28,j/(m-1));v.append((.151*1.12*math.cos(e)*math.cos(a),.151*.965*math.cos(e)*math.sin(a),.005+.151*1.03*math.sin(e)))
    mesh('vis',v,grid_faces(n,m,wrap_k=False),M['uv'],True,H);box('chin',(.09,.15,.07),M['uh'],(.115,0,-.095),(0,-.2,0),.03,5,H)
    # two orange racing stripes over the crown to the nape
    for s_ in(-1,1):
        v=[]
        for i in range(40):
            a=lerp(.42,pi*1.02,i/39)
            for k in(-1,1):y=s_*.030+k*.0115;r=.1462;q=math.sqrt(max(1-(y/(r*.95))**2,0));v.append((r*1.12*q*math.cos(a),y,r*1.03*q*math.sin(a)))
        mesh('strp',v,grid_faces(40,2,wrap_k=False),M['uo'],True,H)
    d=decal('mark_white.png',.062,decal_mat('mark_white.png',(.93,.92,.9),emit=.1),(-.1655,0,.022),(0,0,0),H);d.rotation_mode='QUATERNION';d.rotation_quaternion=Matrix(((0,0,-1),(-1,0,0),(0,1,0))).to_quaternion()
    return H
def courier4(pose='carry',bag=.40,back=False):
    """standing, facing +x. pose carry: bag held in front; walk: arms loose, mid step. back=True: bag worn as a backpack"""
    uni();M=bpy.data.materials;J,O,Rf,G=M['uj'],M['uo'],M['ur'],M['ug'];r=empty('cour')
    limb([(0,0,.93),(-.01,0,1.02),(0,0,1.18),(-.005,0,1.34),(-.01,0,1.46),(.0,0,1.55)],[.172,.175,.19,.205,.165,.075],J,r,wr=.010,flat=1.0,k=56,n=120).scale=(.70,1.12,1)
    # orange yoke + reflective hoops
    def hoop(z0,z1,m,dr,rad):
        o=lathe('hp',[(rad(z0)+dr,z0),(rad((z0+z1)/2)+dr+.002,(z0+z1)/2),(rad(z1)+dr,z1)],m,96,r);o.scale=(.70,1.12,1);return o
    prof=lambda z:float(np.interp(z,[.93,1.02,1.18,1.34,1.46,1.55],[.172,.175,.19,.205,.165,.075]))
    o=lathe('yk',[(prof(z)+.014+.024*ss(1.38,1.50,z),z) for z in np.linspace(1.33,1.545,22)],O,96,r,disp=lambda p,a:Vector((p.x*(1+.012*nz((math.cos(a)*2,math.sin(a)*2,p.z*9),2)),p.y*(1+.012*nz((math.cos(a)*2,math.sin(a)*2,p.z*9),2)),p.z)));o.scale=(.70,1.12,1)
    hoop(1.305,1.33,Rf,.0095,prof);hoop(1.06,1.085,Rf,.0095,prof);lathe('col',[(.085,1.515),(.092,1.53),(.088,1.585),(.076,1.585)],J,48,r,closed=True)
    for s in(-1,1):
        if pose=='carry':A=[(-.01,s*.135,1.455),(.0,s*.285,1.30),(.04,s*.30,1.12),(.20,s*.275,.97),(.36,s*.225,.92)];gp=(.385,s*.215,.915)
        else:sw=(.16 if pose=='walk' else .03)*s;A=[(-.01,s*.135,1.455),(-.01,s*.285,1.32),(-.02+sw*.35,s*.315,1.14),(.03+sw*.9,s*.32,.98),(.08+sw*1.25,s*.305,.86)];gp=(.085+sw*1.30,s*.304,.835)
        limb(A,[.092,.088,.068,.058,.052],J,r,wr=.007,seed=s+3,k=40,n=110);limb([Vector(A[0])+Vector((0,-s*.02,.004)),A[1],Vector(A[1]).lerp(Vector(A[2]),.45)],[.106,.102,.091],O,r,wr=.004,seed=s+3,k=40,n=50)
        p=Vector(A[3]).lerp(Vector(A[2]),.25);q=Vector(A[3]).lerp(Vector(A[2]),.42);limb([p,q],[.0655,.067],Rf,r,n=8,k=32)
        g=glove(G,r,gp,(0,.1 if pose=='carry' else 1.35,0) if pose=='carry' else (0,1.45,0),1.02,.75,s)
        st=.17*s*(pose=='walk');wd=1.0 if pose!='stand' else 1.45;limb([(.0,s*.085,.99),(.01+st*.35,s*.105*(1+(wd-1)*.4),.74),(.03+st*.75,s*.110*(1+(wd-1)*.7),.50),(-.0+st*1.15,s*.110*wd,.26),(-.02+st*1.5,s*.110*wd,.08)],[.118,.104,.084,.075,.072],J,r,wr=.009,seed=s+6,k=40,n=120)
        kp=Vector((.03+st*.75+.0,s*.110,.50));kp.y=s*.110*(1+(wd-1)*.7);limb([(kp.x+.045,kp.y,.60),(kp.x+.058,kp.y,.50),(kp.x+.048,kp.y,.41)],[.045,.058,.044],G,r,n=24,k=28,flat=1.2)
        loft('bot',[(-.10,.055,.05,.055,3),(-.05,.06,.058,.06,4),(.06,.052,.056,.052,4),(.15,.044,.055,.044,4),(.20,.036,.036,.030,3)],G,r,28,1).location=(st*1.5,s*.112*wd,0)
    helmet(r,(.03,0,1.665));b=l=None;h=0
    if bag:
        b,l,h=brand_box(bag,r)
        if back:
            b.location=(-.155-bag/2,0,.965);b.rotation_euler.z=-pi/2
            for s in(-1,1):limb([(-.13,s*.12,1.40),(-.06,s*.125,1.53),(.06,s*.13,1.50),(.145,s*.13,1.32),(.10,s*.17,1.12),(-.10,s*.17,1.02)],[.020]*6,G,r,n=70,k=16,flat=.35)
        else:b.location=(.27+bag/2,0,.80);b.rotation_euler.z=pi/2
    return r,b,l,h
def bundle(n=4,arms='down',sit=False):
    """a person lost inside too many winter layers: goggles, scarf, beanie. no face. facing +x, returns root, dict of layer groups"""
    r=empty('bun');cols=[(.055,.075,.115),(.16,.030,.022),(.075,.090,.060)];G=mat('bm',(.03,.03,.034),.8,bump=(300,.6,.001));kn=lambda nm,c:mat(nm,rough=.95,sheen=.4,noisecol=(60,[(.3,tuple(x*.6 for x in c)),(.7,c)]),bump=(210,1,.003));L={}
    puf=[mat('pf%d'%i,c,.34,coat=.12,bump=(26,.55,.010)) for i,c in enumerate(cols)]
    def coat(i,R,z0,z1,m):
        e=empty('ct%d'%i,parent=r);limb([(0,0,z0),(0,0,z0+.12),(0,0,(z0+z1)/2),(0,0,z1-.14),(0,0,z1)],[R*.93,R*1.05,R*1.06,R*.95,R*.42],m,e,ridge=.055,rn=6,wr=.012,k=64,n=170,seed=i).scale=(.86,1.05,1)
        for s in(-1,1):
            a=[(0,s*.08,1.20),(0,s*.25,1.265),(.02,s*.455,1.19),(.05,s*.535,1.03),(.10,s*.535,.86-.03*(2-i))] if arms=='down' else [(0,s*.08,1.20),(0,s*.25,1.265),(.06,s*.44,1.18),(.24,s*.42,1.05),(.44+.02*(2-i),s*.28,1.04)]
            limb(a,[.08+.022*i,.10+.026*i,.10+.028*i,.095+.026*i,.080+.022*i],m,e,ridge=.06,rn=6,wr=.010,k=44,n=120,seed=i+s)
        return e
    L['c0']=coat(0,.27,.62,1.42,puf[0]);L['c1']=coat(1,.325,.58,1.45,puf[1]);L['c2']=coat(2,.375,.66,1.47,puf[2])
    for s in(-1,1):
        P_=[(0,s*.12,.75),(.02,s*.13,.45),(.0,s*.13,.10)] if not sit else [(.10,s*.15,.72),(.42,s*.17,.72),(.60,s*.18,.58),(.62,s*.18,.18)]
        limb(P_,[.13,.115,.105] if not sit else [.13,.125,.12,.105],puf[0],r,ridge=.03,rn=5,wr=.010,seed=s);loft('bot',[(-.13,.07,.07,.07,3),(-.04,.08,.075,.08,4),(.10,.065,.07,.065,4),(.20,.045,.05,.045,3)],G,r,28,1).location=(.62*sit,s*(.13+.05*sit),.08*sit)
        g=sphere('mt',.085,kn('mtk%d'%s,(.55,.50,.44)),r,24,32);g.scale=(1.1,.75,1.2);g.location=(.12,s*.535,.73) if arms=='down' else (.55,s*.25,1.04);L['m%d'%s]=g
    hd=empty('hd',(.03,0,1.60),r);sphere('hh',.13,mat('bal',(.012,.012,.014),.9,bump=(200,.5,.001)),hd).scale=(1,.92,1.05);limb([(.0,0,1.36),(.01,0,1.44),(.03,0,1.56)],[.085,.075,.08],mat('bal',(.012,.012,.014),.9,bump=(200,.5,.001)),r,k=32,n=60)
    e=empty('sc',parent=r);sm=kn('scf',(.42,.36,.28))
    for k,(z,R,t) in enumerate(((1.475,.170,.056),(1.545,.150,.050),(1.60,.140,.040))):
        P=[(.02+R*math.cos(a)*1.02,R*math.sin(a),z+.014*math.sin(a*2+k)+.010*(a>3)) for a in np.linspace(0,2*pi*1.02,16)];limb(P,[t]*16,sm,e,k=26,n=140,wr=.007,seed=k)
    limb([(.13,.09,1.50),(.24,.12,1.42),(.27,.12,1.22),(.27,.12,1.05)],[.050,.055,.058,.055],sm,e,k=26,n=80,wr=.008,flat=.45);L['scarf']=e
    e=empty('bn',parent=hd);km=kn('bni',(.30,.055,.030));lathe('be',[(.150,.045),(.157,.055),(.157,.105),(.148,.112)]+[(.150*math.cos(a),.11+.115*math.sin(a)) for a in np.linspace(.05,1.5,16)],km,96,e,disp=lambda p,a:Vector((p.x*(1+.018*abs(math.sin(a*22))),p.y*.95*(1+.018*abs(math.sin(a*22))),p.z)));q=sphere('pom',.050,mat('pm',rough=1,sheen=1,noisecol=(40,[(.3,(.3,.27,.23)),(.7,(.7,.65,.58))]),bump=(120,1,.02)),e,32,40);q.location=(0,0,.262);L['hat']=e
    gg=empty('gg',parent=hd);v=[]
    for i in range(12):
        for j in range(30):el=lerp(-.30,.36,i/11);a=lerp(-1.0,1.0,j/29);v.append((.152*math.cos(el)*math.cos(a),.150*math.cos(el)*math.sin(a),.02+.150*math.sin(el)))
    o=mesh('gl',v,grid_faces(12,30,wrap_k=False),mat('glns',(.95,.42,.10),.04,metal=1,coat=1),True,gg);o.modifiers.new('s','SOLIDIFY').thickness=.006
    lathe('gs',[(.146,.0),(.150,.0),(.150,.045),(.146,.045)],G,64,gg,closed=True).scale=(1,.95,1);L['gog']=gg
    return r,L
def film():
    m=mat('pls',(1,1,1),.12,bump=(30,.8,.01));t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF'];o=[n for n in N if n.type=='OUTPUT_MATERIAL'][0];g=N.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.12;L.new(b.inputs['Normal'].links[0].from_socket,g.inputs['Normal']);tr=N.new('ShaderNodeBsdfTransparent');fr=N.new('ShaderNodeLayerWeight');fr.inputs[0].default_value=.35;x=N.new('ShaderNodeMixShader');L.new(b.inputs['Normal'].links[0].from_socket,fr.inputs['Normal']);r=N.new('ShaderNodeMath');r.operation='MULTIPLY';r.inputs[1].default_value=.55;L.new(fr.outputs['Fresnel'],r.inputs[0]);L.new(r.outputs[0],x.inputs[0]);L.new(tr.outputs[0],x.inputs[1]);L.new(g.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0]);return m
def bread(parent=None,n=7):
    """tied clear bag of flat Syrian bread"""
    r=empty('brd',parent=parent);m=mat('ptm',rough=.8,sss=.1,sscale=.01,noisecol=(16,[(.35,(.80,.60,.36)),(.55,(.72,.48,.24)),(.68,(.34,.16,.055))]),bump=(60,.5,.003))
    for i in range(n):
        o=lathe('pt',[(.001,.0),(.13,.001),(.142,.005),(.137,.009),(.10,.0135),(.001,.012)],m,72,r,disp=lambda p,a,i=i:Vector((p.x,p.y,p.z*(1+.35*nz((p.x*20,p.y*20,i),1))+.006*nz((p.x*9,p.y*9,i*3),1))),sharp=0);o.location=(0,0,.004+i*.0125);o.rotation_euler.z=i*1.3
    pl=film();h=n*.0125
    def d(p,a):return Vector((p.x*(1+.03*nz((math.cos(a)*3,math.sin(a)*3,p.z*20),1.5)),p.y*(1+.03*nz((math.cos(a)*3,math.sin(a)*3,p.z*20),1.5,4)),p.z+.006*nz((math.cos(a)*4,math.sin(a)*4,p.z*9),1.5,7)))
    lathe('pb',[(.001,-.001),(.14,-.001),(.152,.008),(.154,h),(.13,h+.018),(.05,h+.030),(.016,h+.045),(.020,h+.06),(.045,h+.095)],pl,110,r,disp=d,sharp=0);lathe('ti',[(.0175,h+.043),(.0205,h+.046),(.0175,h+.050)],mat('tio',ORANGE,.4),32,r,closed=True);return r
def hz4(x,y):
    q=ss(-.40,.45,y);return .006+.20*q**1.25+.045*math.exp(-((x+.055)**2+(y-.125)**2)/.012)+.055*math.exp(-((x-.25)**2+(y-.22)**2)/.030)+.050*math.exp(-((x+.30)**2+(y-.05)**2)/.028)+.008*nz((x,y,0),12)
def rx4(y):return .055*math.sin(y*11+.6)*ss(-.40,-.25,y)
def town4(parent=None,n=860,seed=11,EX=()):
    """bigger hillside town at night, returns root + list of house circles for routing"""
    s=inspect.getsource(reel14.town).replace('.172','.46').replace("range(n+1) for j in range(n+1)];mesh('ter'","range(n+1) for j in range(n+1)];mesh('ter'").replace('n=110','n=150').replace('lerp(-.174,.150,i/m)','lerp(-.46,.42,i/m)').replace('m=140','m=300').replace('uniform(-.160,.160),rnd.uniform(-.158,.162)','uniform(-.45,.45),rnd.uniform(-.45,.45)').replace('<175 and t<9000','<%d and t<%d'%(n,n*60)).replace('OC=[]','OC=[tuple(q) for q in EX]').replace('while k<70','while k<230').replace('uniform(-.165,.165),rnd.uniform(-.16,.165)','uniform(-.45,.45),rnd.uniform(-.45,.45)').replace('range(24)','range(60)').replace('-.165+i*.0133','-.44+i*.0140').replace('rnd=random.Random(11)','rnd=random.Random(%d)'%seed).replace('    # mosque','    GL["OC"]=OC\n    # mosque')
    g=dict(reel14.__dict__);G_={};g.update(hz=hz4,road_x=rx4,GL=G_,EX=EX);exec(s,g);return g['town'](parent),G_['OC'][len(EX):]
def route(OC,a,b,W=.45,N=180):
    """A* between houses on the hillside; returns 3D polyline just above ground"""
    bl=np.zeros((N,N),bool);X=np.linspace(-W,W,N);xx,yy=np.meshgrid(X,X,indexing='ij');cost=np.ones((N,N))
    for x,y,c in OC:d=np.hypot(xx-x,yy-y);bl|=d<c*.88;cost+=2*np.exp(-(d/(c*1.3))**2)
    rd=np.array([[rx4(y)] for y in X]).T;cost-=.55*(np.abs(xx-rd)<.008)
    I=lambda p:(int(round((p[0]+W)/(2*W)*(N-1))),int(round((p[1]+W)/(2*W)*(N-1))));A,B=I(a),I(b)
    for q in(A,B):bl[max(q[0]-3,0):q[0]+4,max(q[1]-3,0):q[1]+4]=False
    Q=[(0,A)];C={A:0};F={}
    while Q:
        _,u=heapq.heappop(Q)
        if u==B:break
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                v=(u[0]+dx,u[1]+dy)
                if v==u or not(0<=v[0]<N and 0<=v[1]<N) or bl[v]:continue
                c=C[u]+math.hypot(dx,dy)*max(cost[v],.3)
                if c<C.get(v,1e9):C[v]=c;F[v]=u;heapq.heappush(Q,(c+.3*math.hypot(v[0]-B[0],v[1]-B[1]),v))
    if B not in F:return None
    p=[B]
    while p[-1]!=A:p.append(F[p[-1]])
    p=np.array([(X[i],X[j]) for i,j in p[::-1]])
    for _ in range(6):p[1:-1]=(p[:-2]+2*p[1:-1]+p[2:])/4
    return [Vector((x,y,hz4(x,y)+.0022)) for x,y in p[::2]]
def glowline(P_,r=.00075,e=9,col=(1,.135,.004)):
    o=tube('gln',P_,r,bpy.data.materials.get('gln') or emis('gln',col,e),smooth=False,res=2);o.data.bevel_factor_mapping_end='SPLINE';return o
def hills(y=4,w=16,h=1.6,col=(.010,.012,.020),seed=3):
    v=[];n=160
    for i in range(n+1):
        x=(i/n-.5)*w;z=h*(.45+.35*math.sin(x*.55+seed)+.5*nz((x,0,seed),.35)+.12*nz((x,2,seed),1.4))
        v+=[(x,y,-2),(x,y+.3*z,max(z,.05))]
    return mesh('hls',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],mat('hls',col,1),True)
def spec(shot,R,argv):pass
