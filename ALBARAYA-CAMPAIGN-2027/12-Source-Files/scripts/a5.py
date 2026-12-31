"""REEL 05: a day without Albaraya"""
from kit4 import *
import reel08
from a2 import rm
def layers(s):
    """cold morning: one more layer on every beat"""
    set_world((.30,.42,.62),.10);mat('bal',(.30,.27,.235),.9,sheen=.4,bump=(200,.8,.002));r,L=bundle();r.rotation_euler.z=-pi/2;fl=mat('ff',rough=.35,coat=.2,noisecol=(3,[(.3,(.10,.10,.11)),(.7,(.17,.17,.18))]),bump=(18,.15,.002));mesh('fl',[(-6,-6,0),(6,-6,0),(6,2.2,0),(-6,2.2,0)],[(0,1,2,3)],fl,False);wall_hole(2.2,-6,6,3.6,-.55,.55,0,2.15,mat('wlx',rough=.9,noisecol=(1.5,[(.3,(.22,.24,.27)),(.7,(.30,.32,.35))]),bump=(25,.2,.004)),.2)
    dv=door_leaf(-.55,2.14,1.1)
    for x in(-.61,.61):box('dj',(.12,.28,2.25),wood_(),(x,2.18,1.12),bevel=.012)
    box('dj',(1.36,.32,.12),wood_(),(0,2.18,2.22),bevel=.012);area((-2.4,-1.4,2.4),(0,0,1),1.2,95,(.72,.86,1));area((2.2,.9,2.4),(0,0,1.2),.5,55,(.80,.90,1),sy=1.4);area((0,-3,.8),(0,0,1),1.5,10,(.8,.9,1),sy=.4);c=camera((0,-3.4,1.25),(0,0,1.02),38,4,(0,-.4,1.1));O=['c1','c2','scarf','hat','m1','m-1','gog'];bt=[8,16,24,32,40,42,48];par=[L[k] for k in O];z0=[Vector(o.location) for o in par]
    def fn(f):
        pop=0
        for o,t,z in zip(par,bt,z0):
            q=min(max((f-t+3)/3,0),1);o.scale=((1.35-.35*q),)*3 if f>=t-3 else (1e-4,)*3
            if o.name.startswith('mt'):o.scale=tuple(Vector((1.1,.75,1.2))*(1 if f>=t else 1e-4))
            o.location=z+Vector((0,0,(1-q)*.35))*(not o.name.startswith('mt'));pop+=math.exp(-max(f-t,0)/2.2)*(f>=t)
        r.scale=(1+.018*pop,1+.018*pop,1-.030*pop);r.rotation_euler.z=-pi/2+.10*math.sin(f*.2)*ss(48,54,f);t=f/70;cam_set(c,(lerp(.35,-.1,t),lerp(-4.3,-3.3,t),lerp(1.1,1.3,t)),(0,0,lerp(.98,1.10,t)),.01*pop,(0,-.4,1.1),.006+.012*pop,f)
    return fn,par+[r,c],[(c.data.dof,'focus_distance')]
def things(e,arms=True):
    """an absurd armful"""
    import reel06;ks=[]
    def ad(o,x,y,z,rz=0,sc=1,rx=0,ry=0):o.parent=e;o.location=(x,y,z);o.rotation_euler=(rx,ry,rz);o.scale=(sc,)*3;ks.append((o,Vector((x,y,z)),(rx,ry,rz)))
    cb=lambda w,d,h,c:box('pk',(w,d,h),mat('pk%s'%h,c,.7,bump=(150,.2,.001)),bevel=.004)
    ad(cb(.42,.44,.05,(.42,.40,.37)),0,0,.03,.05);ad(cb(.40,.40,.05,(.40,.38,.36)),.01,.0,.082,-.10);ad(cb(.36,.30,.20,(.30,.27,.22)),0,-.02,.21,.10);ad(cb(.30,.32,.12,(.44,.42,.40)),.0,.01,.372,-.16);b=bread();ad(b,0,0,.44,.3,.95);ad(cup(None,.17),.02,.08,.56,.3,1,.10,-.12);return ks
def tower(s):
    """crossing the wet street with far too many things"""
    from street import street;street(seed=7);r,L=bundle(arms='carry');r.rotation_euler.z=-pi/2;e=empty('hold',(.50,0,.98),r);ks=things(e);B=[]
    for q in ks[5][0].children_recursive:
        if q.type=='MESH' and any(n.type=='TEX_IMAGE' for m_ in q.data.materials if m_ and m_.use_nodes for n in m_.node_tree.nodes):q.scale=(0,0,0)
    for s_ in(-1,1):
        for k in range(3):
            b=__import__('street').bag();b.scale=(1.05,)*3;b.parent=r;b.location=(.14+.02*k,s_*(.50+.06*k),.36-.03*k);b.rotation_euler.z=.3*k+s_*.2;B.append((b,b.location.z,s_*k))
            for q in b.children:
                if q.name.startswith(('dec','lb','logo')):q.scale=(0,0,0)
    for o in list(bpy.data.objects):
        if o.name.startswith('awn'):o.data.materials[0]=mat('awg',(.10,.11,.12),.7)
    E_,st=rainbox(700,((-2,2),(-3.4,5),(-.1,4)),5);area((-1.6,-2.6,2.8),(0,0,1.2),1.0,150,(.75,.87,1));area((1.4,2.2,3.0),(0,0,1.3),.6,120,(.8,.9,1),sy=1.6);smoke_card((0,20,2.4),14,8,(.5,.65,.9),.10,3,2);c=camera((0,-3.4,1.2),(0,0,1.2),36,3.2,(0,-.4,1.2))
    def fn(f):
        st(f);y=1.4-.022*f;w=math.sin(f*.42);r.location=(.05*math.sin(f*.21),y,.018*abs(w));r.rotation_euler=(.0,.03*math.sin(f*.21),-pi/2+.05*w)
        for i,(o,p,ro) in enumerate(ks):
            sl=.012*(i+1)**1.25*math.sin(f*.21-i*.22);o.location=p+Vector((sl*.35,sl,0));o.rotation_euler=(ro[0]+.02*(i+1)*math.sin(f*.21-i*.22),ro[1],ro[2])
            if i==5:o.location.z-=.112*ss(47,55,f)
            if i==4 and f>44:t=f-44;o.location+=Vector((.05*min(t/8,1),.020*t,.012*t-.0021*t*t));o.rotation_euler=(ro[0]-.075*t,.03*t,ro[2]+.05*t)
        for b,z,k in B:b.rotation_euler.x=.12*math.sin(f*.42+k);b.location.z=z
        for q in E_:q.location.y=0
        t=f/72;cam_set(c,(lerp(.55,-.25,t),y-lerp(3.5,2.7,t),lerp(.70,1.0,t)),(0,y,lerp(1.05,1.30,t)),.03*math.sin(f*.1),(0,y-.7,1.3),.012,f)
    return fn,[r,c]+[q[0] for q in ks]+[q[0] for q in B]+E_,[(c.data.dof,'focus_distance')]
def forgot(s):
    """back home, everything on the table, then the message"""
    chat(TEX+'f0.png',[('br','وصلت؟')],head='البيت',fs=84,br=(88,98,112),av=False);chat(TEX+'f1.png',[('br','وصلت؟'),('me','إي وصلت')],head='البيت',fs=84,br=(88,98,112),av=False);chat(TEX+'f2.png',[('br','وصلت؟'),('me','إي وصلت'),('br','ووين الخبز؟')],head='البيت',fs=84,br=(88,98,112),av=False)
    set_world((.30,.42,.62),.08);w=mat('wg5',rough=.45,coat=.2,noisecol=(6,[(.3,(.07,.055,.045)),(.7,(.15,.12,.10))]),bump=(22,.3,.004));box('tb',(3,2,.06),w,(0,.4,-.03),bevel=.01)
    for i,(x,y,ww,hh) in enumerate([(-.30,.55,.30,.24),(.06,.62,.34,.16),(.40,.52,.26,.30)]):box('pk',(ww,.26,hh),mat('pq%d'%i,[(.30,.27,.22),(.42,.40,.37),(.22,.20,.18)][i],.7,bump=(150,.2,.001)),(x,y,hh/2),(0,0,.2*(i-1)),.004)
    for i,(x,y) in enumerate([(-.17,.36),(-.12,.41)]):o=orange(mat('orr',(.42,.40,.36),.4,bump=(300,.3,.001)),None);o.location=(x,y,.038)
    p,S=phone([TEX+f'f{i}.png' for i in range(3)],None,.13);p.rotation_euler=(-.62,0,pi);p.location=(0,.10,.125);gm=mat('mtg',rough=.95,sheen=.4,noisecol=(60,[(.3,(.30,.28,.25)),(.7,(.50,.47,.42))]),bump=(210,1,.002))
    for s_ in(-1,1):o=sphere('mt',.052,gm,None,28,36);o.scale=(.75,1.0,1.35);o.location=(s_*.090,.125,.055);o.rotation_euler=(-.4,s_*.25,0);q=sphere('mt',.022,gm,None,20,28);q.scale=(.9,.9,1.5);q.location=(s_*.066,.060,.082);q.rotation_euler=(-.62,-s_*.7,0);limb([(s_*.10,.14,.01),(s_*.17,.02,-.01),(s_*.30,-.30,.0)],[.050,.065,.08],mat('pfg',(.05,.07,.10),.4,bump=(26,.55,.006)),None,ridge=.05,rn=4)
    area((-.8,.2,1.0),(0,.1,.1),.5,17,(.78,.88,1));area((.7,.9,.7),(0,.2,.1),.3,9,(.8,.9,1));c=camera((0,-.4,.4),(0,.1,.12),52,3.2,(0,.1,.13));c.data.clip_start=.01
    def fn(f):
        i=0 if f<14 else 1 if f<30 else 2
        for j,q in enumerate(S):q.location.y=.0048+.0002*j if j<=i else -.0002
        k=math.exp(-max(f-30,0)/3)*(f>=30);z=ease_out(30,38,f,3);p.location.z=.125+.004*k;cam_set(c,lerp((.02,-.38,.42),(0,-.27,.385),z),lerp((0,.13,.115),(0,.092,.120),z),.02*k,(0,.085,.13),.002+.006*k,f)
    return fn,[p,c]+S,[(c.data.dof,'focus_distance')]
def stare(s,ar=False):
    """from inside: a mountain of coats staring at the rain. ar: headlight, then the courier steps in"""
    from street import street;street(seed=12);r,L=bundle();r.location=(-.05,-3.0,0) if not ar else (-.62,-3.35,0);r.rotation_euler.z=pi/2 if not ar else pi/2-.35
    for o in list(bpy.data.objects):
        if o.name.startswith(('sw','road','line','ln')) or (o.name.startswith('bld') and 0):pass
    W=mat('wlr',rough=.9,noisecol=(1.5,[(.3,(.10,.10,.11)),(.7,(.15,.15,.16))]),bump=(25,.2,.004));wall_hole(-2.0,-3,3,4.4,-.80,.80,0,2.35,W,.25);mesh('fl',[(-3,-9,.03),(3,-9,.03),(3,-1.9,.03),(-3,-1.9,.03)],[(0,1,2,3)],mat('ff2',(.05,.045,.04),.18,coat=.4,rough_noise=(3,.08,.3,.4,.6)),False)
    for x in(-.86,.86):box('dj',(.12,.36,2.45),wood_(),(x,-2.0,1.22),bevel=.012)
    box('dj',(1.90,.40,.12),wood_(),(0,-2.0,2.41),bevel=.012);E_,st=rainbox(900,((-2.2,2.2),(-1.7,5),(-.1,4)),9);area((0,-1.7,3.0),(0,-2.6,1.0),1.0,30,(.70,.84,1)).visible_camera=False;area((-1.9,-5.6,2.6),(0,-3,1.1),1.2,(70 if not ar else 34),(.62,.78,1) if not ar else (1,.8,.6)).visible_camera=False;smoke_card((0,20,2.4),14,8,(.5,.65,.9) if not ar else (1,.5,.2),.12,3,2);area((0,14,5),(0,0,1),2.2,520,(.55,.75,1) if not ar else (1,.55,.24));ex=[];K=[]
    if ar:
        m,B=motorcycle();m.location=(1.25,2.6,0);m.rotation_euler.z=-pi/2-.35;B['beam'].node_tree.nodes['Emission'].inputs[1].default_value=60;B['drl'].node_tree.nodes['Emission'].inputs[1].default_value=20;cr,b,l,h=courier4('carry',.42);cr.rotation_euler.z=-pi/2;area((-1.0,-3.0,2.5),(0,-1.4,1.1),.5,26,(1,.82,.62));area((1.6,1.4,2.8),(0,-1,1.2),.6,150,(1,.45,.14),sy=1.6);area((-1.6,1.2,2.6),(0,-1,1.2),.5,80,(1,.62,.32),sy=1.6);ex=[cr,l]
    c=camera((0,-6,1.4),(0,0,1.2),34,3.0,(0,-2.8,1.2))
    def fn(f):
        st(f)
        if not ar:t=f/90;r.scale=(1,1,1+.006*math.sin(f*.16));cam_set(c,(lerp(.10,.0,t),lerp(-6.6,-5.4,t),lerp(1.05,1.25,t)),(0,0,1.22),0,(0,-3.1,1.2),.003,f)
        else:
            q=ss(0,34,f);cr.location=(.12,lerp(1.6,-1.75,q),.03*(q>.9)+.016*abs(math.sin(q*pi*4)));l.rotation_euler.x=0;t=ease_out(0,72,f,2);r.scale=(1+.03*math.exp(-max(f-36,0)/5)*math.sin(max(f-36,0)*.8),)*3;cam_set(c,(lerp(.35,.42,t),lerp(-6.0,-4.7,t),lerp(1.30,1.38,t)),(lerp(0,.06,t),0,lerp(1.18,1.12,t)),0,(.12,lerp(-.6,-2.2,q),1.2),.005,f)
    return fn,[r,c]+E_+ex,[(c.data.dof,'focus_distance')]
def comeback(s):return stare(s,True)
def bread_(s):
    """the lid opens: he even brought the bread"""
    studio_floor(.14);b,l,h=brand_box(.46);p=bread(None);[setattr(q,'hide_render',True) for q in p.children_recursive if q.name.startswith(('pb','ti'))];p.scale=(1.15,)*3;p.location=(0,0,.20);area((-1.0,-1.0,1.5),(0,-.1,.5),.5,26,(1,.90,.78));area((1.2,.3,1.3),(0,0,.4),.3,26,(1,.42,.12),sy=1.2);area((-.9,.9,1.2),(0,0,.4),.3,22,(1,.62,.32),sy=1.2);sm=smoke_card((0,.0,.85),.6,.6,(1,.80,.58),.28,4,4);gl=point((0,0,.25),0,(1,.55,.22),.08);smoke_card((0,1.7,.6),4,2.4,(1,.42,.13),.12,4,3);rnd=random.Random(3)
    for i in range(14):sphere('bk',.05,emis('bk',(1,.46+rnd.random()*.2,.15),8),None,12,16).location=(rnd.uniform(-2,2),rnd.uniform(4,5),rnd.uniform(.6,3))
    c=camera((0,-1.4,.8),(0,0,.35),48,3.4,(0,-.2,.4))
    def fn(f):
        op=ease_out(8,24,f,3);l.rotation_euler.x=-1.9*op;gl.data.energy=20*op;up=ease_out(14,34,f,3);p.location=(0,0,.20+.27*up+.010*math.sin(f*.11)*up);p.rotation_euler=(.42*up,0,f*.010);sm[1].inputs['Location'].default_value=(0,-f*.02,f*.004);t=ss(0,40,f);cam_set(c,(lerp(.30,-.05,f/80),lerp(-1.35,-1.75,t),lerp(.62,.98,t)),(0,0,lerp(.26,.43,t)),0,lerp((0,-.23,.35),(0,-.12,.62),up),.003,f)
    return fn,[l,p,c],[(gl.data,'energy'),(sm[1].inputs['Location'],'default_value'),(c.data.dof,'focus_distance')]
R={'layers':(layers,70),'tower':(tower,72),'forgot':(forgot,60),'stare':(stare,90),'comeback':(comeback,72),'bread':(bread_,80)}
