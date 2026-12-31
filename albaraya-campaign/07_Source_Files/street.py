from lib import *
def bag(parent=None,h=.34):
    root=empty('bag',parent=parent); w,d=.25,.14
    pm=mat('kraft',rough=.75,noisecol=(60,[(.3,(.32,.17,.075)),(.7,(.44,.25,.115))]),bump=(14,.35,.006)); 
    n=24;m=17;v=[]
    P=[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]
    for i in range(m):
        z=h*i/(m-1)
        for j in range(n*4):
            s,t=divmod(j,n);a,b=P[s],P[(s+1)%4];u=t/n;x=a[0]+(b[0]-a[0])*u;y=a[1]+(b[1]-a[1])*u
            q=math.sin(pi*u)*.006*math.sin(pi*z/h) ; side=(s%2==1); y2=y; x2=x-(math.copysign(1,x)*.02*(z/h)**2*(1-abs(2*u-1)) if side else 0)
            v.append((x2+.0025*nz((x,y,z),14),y2+(math.copysign(q,y) if not side else 0)+.0035*nz((x,y,z),12,3),z))
    o=mesh('bagb',v,grid_faces(m,n*4),pm,True,root); auto_smooth(o,40); o.modifiers.new('s','SOLIDIFY').thickness=.0015
    box('bagf',(w*.97,d*.97,.004),pm,(0,0,.004),bevel=0,parent=root)
    for s in(-1,1): tube('hd',[(-.055,s*d*.46,h-.03),(-.055,s*d*.47,h+.03),(0,s*d*.40,h+.075),(.055,s*d*.47,h+.03),(.055,s*d*.46,h-.03)],.0036,pm,root)
    lb=mat('lbl',CHAR,.4,coat=.2); box('lb',(.155,.0016,.165),lb,(0,-d/2-.0145,h*.5),bevel=.0005,parent=root)
    decal('logo_orange.png',.115,decal_mat('logo_orange.png',emit=.35),(0,-d/2-.0165,h*.5),(pi/2,0,0),root)
    return root
def rider(parent):
    """fully geared courier; helmet visor closed (no face)."""
    r=empty('rider',parent=parent); jk=mat('jk',(.012,.012,.013),.55,bump=(35,.6,.012)); og=mat('jo',ORANGE,.45,emit=ORANGE,es=.12); hm=mat('hm',(.01,.01,.011),.15,coat=1); vs=mat('vs',(.004,.004,.006),.03,metal=.6,coat=1); gl=mat('gl',(.01,.01,.01),.6)
    v=[];st=[(.88,-.24,.17,.12),(.98,-.24,.175,.125),(1.10,-.20,.17,.12),(1.24,-.14,.205,.125),(1.35,-.09,.215,.115),(1.42,-.05,.16,.095),(1.47,-.02,.075,.07)]
    k=32
    for z,x,hw,hd in st:
        for j in range(k): a=2*pi*j/k; v.append((x+hd*math.cos(a),hw*math.sin(a),z))
    mesh('tor',v,grid_faces(len(st),k),jk,True,r,2)
    for s in(-1,1):
        tube('arm',[(-.09,s*.20,1.36),(.03,s*.30,1.24),(.16,s*.355,1.12),(.32,s*.345,1.065)],.066,jk,r,radii=[1.15,1,.85,.62]); 
        o=sphere('glv',.047,gl,r,16,20);o.location=(.345,s*.35,1.06);o.scale=(1,1.2,.8)
        tube('leg',[(-.22,s*.10,.90),(.0,s*.19,.90),(.17,s*.205,.82),(.05,s*.20,.60),(-.14,s*.185,.38)],.09,jk,r,radii=[1.15,1.1,.95,.8,.65]); box('bt',(.26,.095,.10),gl,(-.13,s*.19,.36),(0,.1,0),.035,4,r)
        tube('strp',[(-.03+.008,s*.13,1.44),(.04,s*.14,1.32),(.015,s*.15,1.16),(-.05,s*.14,1.02)],.008,og,r)
    h=sphere('hel',.145,hm,r,40,56);h.location=(.03,0,1.60);h.scale=(1.12,.92,1.02)
    v=[];n,m=14,28
    for i in range(n):
        for j in range(m):
            e=lerp(-.38,.34,i/(n-1));a=lerp(-1.25,1.25,j/(m-1));v.append((.03+.151*1.12*math.cos(e)*math.cos(a),.151*.94*math.cos(e)*math.sin(a),1.605+.151*1.02*math.sin(e)))
    mesh('vis',v,grid_faces(n,m,wrap_k=False),vs,True,r); box('chin',(.09,.15,.07),hm,(.145,0,1.51),(0,-.2,0),.03,4,r)
    dl=decal('mark_orange.png',.05,decal_mat('mark_orange.png',emit=.4),(.115,0,1.70),(0,.9,0),r); dl.rotation_euler=(.0,.85,0); dl.rotation_mode='QUATERNION'; dl.rotation_quaternion=Vector((.8,0,.65)).to_track_quat('Z','Y')
    return r
def street(seed=4,length=46):
    rnd=random.Random(seed)
    st=[mat('st%d'%i,rough=.85,noisecol=(1.7,[(.3,tuple(x*.55 for x in c)),(.7,c)]),bump=(9,.5,.03)) for i,c in enumerate([(.34,.27,.19),(.27,.22,.17),(.40,.33,.25),(.22,.2,.18)])]
    dk=mat('dk',(.02,.02,.022),.4,metal=.5); warm=[emis('w%d'%i,c,e) for i,(c,e) in enumerate([((1,.55,.2),2.4),((1,.68,.34),1.5),((.75,.85,1),.8),((1,.42,.12),3)])]; off=mat('goff',(.015,.018,.024),.08,coat=1); alu=mat('shut',(.10,.095,.09),.45,metal=.7)
    road=mat('road',(.012,.012,.013),.3,coat=.0,bump=(55,.35,.006),rough_noise=(.8,.03,.42,.42,.6)); mesh('road',[(-3.1,-6,0),(3.1,-6,0),(3.1,60,0),(-3.1,60,0)],[(0,1,2,3)],road,False)
    sw=mat('side',rough=.4,noisecol=(3,[(.3,(.05,.045,.04)),(.7,(.09,.08,.07))]),bump=(30,.4,.006),rough_noise=(1.2,.08,.6,.4,.6))
    for s in(-1,1): box('sw',(2,66,.16),sw,(s*4.1,27,.06),bevel=.03)
    lm=mat('line',(.5,.5,.46),.5,bump=(40,.5,.003))
    for i in range(12): box('ln',(.12,1.7,.004),lm,(0,-1+i*4,.002),bevel=0)
    for s in(-1,1):
        y=-5
        while y<length:
            w=rnd.uniform(5,8);fl=rnd.choice([3,3,4,5]);H=3.5+fl*3;m=rnd.choice(st);x=s*(5.0+rnd.uniform(0,.25));cy=y+w/2
            box('bld',(6,w-.05,H),m,(x+s*3,cy,H/2),bevel=.05)
            for f in range(1,fl+1): box('cor',(.16,w,.14),m,(x-s*.05,cy,3.35+(f-1)*3),bevel=.03)
            # shopfront
            lit=rnd.random()<.6; box('shop',(.1,w*.72,2.35),rnd.choice(warm[:2]+[warm[3]]) if lit else alu,(x-s*.0,cy,1.4),bevel=.01)
            if lit:
                for k in range(4): box('mull',(.14,.05,2.4),dk,(x-s*.04,cy-w*.36+k*w*.24,1.4),bevel=.005)
                for k in range(3): box('goods',(.12,w*.6,.03),dk,(x-s*.05,cy,.7+k*.55),bevel=.002)
            aw=box('awn',(1.1,w*.78,.05),mat('aw',rnd.choice([ORANGE,(.03,.03,.03),(.35,.05,.03),(.05,.12,.09)]),.7),(x-s*.5,cy,2.85),(0,s*.32,0),.01)
            nw=max(2,int(w/1.9))
            for f in range(fl):
                bal=rnd.random()<.5
                for k in range(nw):
                    wy=y+w*(k+.5)/nw;wz=4.85+f*3;L=rnd.random()<.42
                    box('win',(.06,.95,1.45),rnd.choice(warm) if L else off,(x-s*.0,wy,wz),bevel=.004); 
                    for q in(-1,1): box('fr',(.12,.07,1.6),m,(x-s*.03,wy+q*.52,wz),bevel=.01)
                    box('frh',(.16,1.2,.1),m,(x-s*.05,wy,wz+.82),bevel=.01); box('frm',(.09,.035,1.45),dk,(x-s*.02,wy,wz),bevel=.003)
                    if not bal and rnd.random()<.3: box('ac',(.3,.75,.5),mat('ac',(.4,.39,.36),.5),(x-s*.18,wy+.1,wz-1.05),bevel=.02)
                if bal:
                    box('bs',(1.0,w*.8,.12),m,(x-s*.5,cy,3.75+f*3),bevel=.02); box('br',(.04,w*.8,.04),dk,(x-s*.98,cy,4.75+f*3),bevel=.008)
                    for k in range(int(w*.8/.16)): box('bb',(.018,.018,.96),dk,(x-s*.98,cy-w*.4+k*.16,4.27+f*3),bevel=0)
            y+=w
    for i in range(5):
        for s in(-1,1):
            y=4+i*8+(4 if s>0 else 0); tube('pole',[(s*3.3,y,0),(s*3.3,y,5.2),(s*3.0,y,5.7),(s*2.2,y,5.8)],.05,dk); box('lmp',(.6,.2,.07),dk,(s*2.1,y,5.8),bevel=.02); box('le',(.5,.15,.02),emis('le',(1,.62,.3),25),(s*2.1,y,5.75),bevel=0)
            if i<4: spot((s*2.1,y,5.7),(s*1.7,y,0),650,(1,.6,.28),110,.7,.12)
    for i in range(7):
        y=3+i*5.5+rnd.uniform(-1,1);a=(-5,y,rnd.uniform(6,8));b=(5,y+rnd.uniform(-2,2),rnd.uniform(6,8)); tube('cbl',[a,((a[0]+b[0])/2,(a[1]+b[1])/2,min(a[2],b[2])-.7),b],.012,dk,res=2)
    set_world((.10,.14,.26),.05)
def car(loc,rz,col=(.03,.04,.06)):
    c=empty('car',loc);c.rotation_euler.z=rz; pt=mat('cp',col,.25,coat=1,metal=.4);gl=mat('cg',(.01,.012,.016),.04,coat=1);tr=mat('ct',(.01,.01,.01),.7)
    loft('bd',[(-2.1,.62,.6,.2,3),(-2.0,.64,.78,.3,4),(-1.2,.66,.86,.34,5),(0,.64,.88,.34,5),(1.1,.62,.86,.32,5),(1.9,.56,.78,.25,4),(2.1,.52,.6,.17,3)],pt,c,40,2); loft('cb',[(-1.6,.98,.5,.05,3),(-1.1,1.12,.68,.24,4),(-.3,1.18,.7,.29,4),(.4,1.14,.68,.24,4),(1.0,.96,.55,.05,3)],gl,c,40,2)
    for x in(-1.3,1.3):
        for s in(-1,1): o=lathe('w',[(.001,-.1),(.2,-.1),(.31,-.09),(.33,0),(.31,.09),(.2,.1),(.001,.1)],tr,40,c,axis='y');o.location=(x,s*.8,.33)
    for s in(-1,1): box('hl',(.06,.32,.11),emis('hl',(1,.85,.65),30),(2.0,s*.55,.62),bevel=.02,parent=c); box('tl',(.06,.34,.1),emis('tl2',(1,.03,.01),8),(-2.02,s*.58,.72),bevel=.02,parent=c)
    return c
def umbrella():
    u=empty('umb'); m=mat('uf',(.75,.09,.03),.55,sheen=.3,sss=.2,sscale=.02); dk=mat('us',(.02,.02,.02),.3,metal=.8); v=[];n,k=16,96;R=.55
    for i in range(n):
        t=i/(n-1);
        for j in range(k):
            a=2*pi*j/k;sc=1-.10*t*abs(math.sin(4*a))**.7; r=R*t*sc; v.append((r*math.cos(a),r*math.sin(a),.30*(1-t**2)+.05*t*abs(math.sin(4*a))))
    o=mesh('uc',v,grid_faces(n,k),m,True,u); o.modifiers.new('s','SOLIDIFY').thickness=.002
    tube('uh',[(0,0,.36),(0,0,-.45),(.02,0,-.52),(.06,0,-.53),(.08,0,-.48)],.007,dk,u)
    for j in range(8): a=pi*j/4; tube('ur',[(0,0,.29),(R*.5*math.cos(a),R*.5*math.sin(a),.22),(R*math.cos(a),R*math.sin(a),.003)],.0025,dk,u,res=2)
    return u
def orange(m,lf,parent=None):
    o=sphere('or',.038,m,parent,32,44); return o
def pigeon():
    p=empty('pg'); m=mat('pf',rough=.6,noisecol=(30,[(.3,(.35,.35,.38)),(.7,(.75,.74,.74))]),sheen=.3); loft('pb',[(-.16,.0,.02,.006,2),(-.11,0,.035,.018,2),(0,.0,.05,.045,2),(.07,.012,.042,.042,2),(.11,.035,.028,.028,2),(.14,.045,.024,.024,2),(.165,.043,.012,.011,2),(.185,.038,.004,.004,2)],m,p,20,1)
    for s in(-1,1):
        v=[];n,k=14,8
        for i in range(n):
            t=i/(n-1)
            for j in range(k):
                u=j/(k-1); ch=.11*(1-t**2.2*.75)*(1-.12*(i%2)*u); v.append((.05-.06*t*t-ch*u, s*(.03+.27*t), .03+.20*t**1.1-.05*u*t))
        o=mesh('wg',v,grid_faces(n,k,wrap_k=False),m,True,p); o.modifiers.new('s','SOLIDIFY').thickness=.003
    return p
