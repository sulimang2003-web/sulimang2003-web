"""REEL 04: sweets, general version (no shop named)"""
from kit4 import *
GN=(.022,.007,.003)
def set_():
    set_world((.12,.10,.12),.04);w=mat('ctr',(.020,.012,.009),.22,coat=.5,bump=(40,.12,.001),rough_noise=(3,.12,.34,.4,.6));box('ct',(5,3,.08),w,(0,.5,-.04),bevel=.01);rnd=random.Random(8)
    for i in range(16):sphere('bk',.035,emis('bk',(1,.46+rnd.random()*.2,.15),10),None,12,16).location=(rnd.uniform(-1.4,1.4),rnd.uniform(1.6,2.2),rnd.uniform(.05,.9))
    for o in(area((-.55,.50,.62),(0,0,.06),.35,24,(1,.82,.60)),area((.5,.42,.42),(0,0,.06),.2,20,(1,.42,.12),sy=.7),area((0,-.8,.55),(0,0,.05),.6,5,(1,.88,.76),sy=.14)):o.visible_glossy=True
def pour(s):
    set_();plate(.17).location=(0,0,0);k,z=cake(0,2*pi,.125,deco=False);k.location.z=.006;K=bpy.data.objects[k['pour']].data.shape_keys.key_blocks['dry'];g=bpy.data.materials['gan'];H=.52
    st=lathe('strm',[(.0105,0),(.0072,.03),(.0062,.10),(.0066,.25),(.0085,H)],g,28,None,disp=lambda p,a:Vector((p.x+.0016*math.sin(p.z*38),p.y+.0016*math.cos(p.z*31),p.z)));pd=lathe('pud',[(.001,.0060),(.35,.0056),(.70,.0050),(.93,.0036),(1,.0)],g,120,None,disp=lambda p,a:Vector((p.x*(1+.05*nz((math.cos(a)*2,math.sin(a)*2,0),1.5)),p.y*(1+.05*nz((math.cos(a)*2,math.sin(a)*2,0),1.5)),p.z)));top=z+.005
    c=camera((0,-.6,.3),(0,0,.1),62,3.2,(0,0,.1))
    def fn(f):
        q=ss(8,52,f);r=.012+.118*q**.7;pd.location=(0,0,top);pd.scale=(r,r,1);pd.hide_render=False;pd.location.z=top if f>=6 else -1
        a=f*.16;w=.030*ss(10,40,f)*(1-ss(58,72,f));dn=ease_out(0,6,f,1);end=ss(62,76,f);st.location=(w*math.cos(a),w*math.sin(a),top+.004+H*(1-dn)+.62*end);st.rotation_euler.z=f*.3;st.scale=(1-.4*end,1-.4*end,1);K.value=1-ss(36,78,f)
        t=f/90;az=lerp(-.55,.25,t);d=lerp(.62,.74,ss(0,80,f));cam_set(c,(d*math.sin(az),-d*math.cos(az),lerp(.30,.24,t)),(0,0,lerp(.105,.075,t)),0,(.05*math.sin(az),-.06,.10),.002,f)
    return fn,[pd,st,c],[(K,'value'),(c.data.dof,'focus_distance')]
def cut(s):
    """a slice leaves the cake on a server"""
    set_();plate(.17).location=(0,0,0);A=-pi/2;w=.36;k,z=cake(A+w,A+2*pi-w,.125,seed=3);k.location.z=.006;k2,_=cake(A-w,A+w,.125,seed=3);k2.location.z=.006
    m=mat('ag',(.78,.77,.75),.12,metal=1);e=empty('srv');v=[(0,.03,0),(-.050,-.085,0),(.050,-.085,0),(-.03,-.12,.002),(.03,-.12,.002)];o=mesh('sv',v,[(0,1,2),(1,3,4,2)],m,False,e);o.modifiers.new('s','SOLIDIFY').thickness=.0018;limb([(0,-.115,.002),(0,-.16,.022),(0,-.21,.030),(0,-.34,.034)],[.012,.007,.008,.010],m,e,flat=.5)
    c=camera((0,-.6,.3),(0,0,.1),66,3.0,(0,0,.1));sm=[smoke_card((0,.10,.20),.3,.3,(1,.8,.65),.10,5,5)]
    def fn(f):
        q=ss(6,46,f);up=ss(2,26,f);y=-.115*q-.03*ss(40,70,f);h=.052*up+.012*math.sin(f*.09)*q;k2.location=(0,y,.006+h);e.location=(0,y-.028,.0045+h);k2.rotation_euler.z=.10*q;e.rotation_euler.z=.10*q
        t=f/66;az=lerp(.55,.95,t);cam_set(c,(.80*math.sin(az),-.80*math.cos(az)-.08,lerp(.30,.22,t)),(0,lerp(-.06,-.13,t),.080),0,(0,y-.05,.10),.002,f)
    return fn,[k2,e,c],[(c.data.dof,'focus_distance')]
def rings(s):
    """donuts drop onto a stack, sugar rains"""
    set_();D=[];G=[(.055,.014,.005),(.62,.42,.24),(.70,.13,.012)]
    for i,(x,y,z,rx,rz) in enumerate([(0,0,.026,0,0),(.012,.006,.070,.08,1),(-.008,0,.114,-.06,2.2)]):d=donut(None,G[i],seed=i+2);d.location=(x,y,z);d.rotation_euler=(rx,0,rz);D.append((d,z))
    d=donut(None,G[2],seed=7);d.location=(.135,-.055,.030);d.rotation_euler=(-.05,0,1);d=donut(None,G[0],seed=9);d.location=(-.14,.03,.027);sg=mat('sug',(.9,.88,.84),.4,sss=.3);b0=box('sg',(.0022,.0022,.0022),sg,(0,0,-5),bevel=.0003);rnd=random.Random(3);S=[(inst(b0,(0,0,-1)),rnd.gauss(0,.05),rnd.gauss(0,.04),rnd.uniform(0,40),rnd.uniform(0,6)) for _ in range(190)]
    c=camera((0,-.5,.2),(0,0,.07),70,3.0,(0,-.05,.08))
    def fn(f):
        for i,(d,z) in enumerate(D):t=2+i*8;q=min(max((f-t)/7,0),1);la=max(f-t-7,0);k=.16*math.exp(-la/3.5)*math.cos(la*.8)*(q>=1);d.location.z=z+.30*(1-q*q);d.scale=(1+k*.5,1+k*.5,1-k)
        for o,x,y,p,r in S:
            t=(f-26-p*.7);z=.36-.0009*t*t-.004*t;floor=.142 if .025<math.hypot(x,y)<.078 else .002;o.location=(x,y,max(z,floor)) if t>0 else (0,0,-1);o.rotation_euler=(r+max(t,0)*.4*(z>floor),r,0)
        a=lerp(-.5,.45,f/66);cam_set(c,(.62*math.sin(a),-.62*math.cos(a),lerp(.13,.24,f/66)),(0,0,lerp(.075,.082,f/66)),0,(.04*math.sin(a),-.055,.10),.002,f)
    return fn,[d for d,_ in D]+[q[0] for q in S]+[c],[(c.data.dof,'focus_distance')]
def cbox():
    """plain pastry box with a tie; hinge at back"""
    r=empty('cb');m=mat('crd',(.74,.70,.63),.55,bump=(180,.2,.0008));W,H,T=.34,.115,.004
    for a in range(4):q=a*pi/2;box('cw',(W,T,H),m,(math.sin(q)*W/2,-math.cos(q)*W/2,H/2+.002),(0,0,q),.0008,parent=r)
    box('cf',(W,W,T),m,(0,0,.002),bevel=0,parent=r);l=empty('cl',(0,W/2+.003,H+.004),r);box('ct',(W+.012,W+.012,T),m,(0,-W/2-.003,.002),bevel=.001,parent=l)
    for a in range(4):
        q=a*pi/2;box('cs',(W+.014,T*.7,.032),m,(math.sin(q)*(W/2+.0065),-W/2-.003-math.cos(q)*(W/2+.0065),-.014),(0,0,q),.0005,parent=l)
    return r,l,W,H
def fillbox(r):
    p=empty('fl',(0,0,.006),r);k,_=cake(-pi/2-.38,-pi/2+.38,.125,parent=p,seed=3);k.location=(-.080,.145,0);k.rotation_euler.z=.0
    for i,(x,y,g) in enumerate([(.085,.085,(.055,.014,.005)),(.085,-.080,(.70,.13,.012)),(-.084,-.086,(.62,.42,.24))]):d=donut(p,g,seed=i+4);d.location=(x,y,.026);d.rotation_euler.z=i
    return p
def pack(s):
    """box closes, then sinks into the glowing orange bag"""
    set_world((.12,.10,.12),.04);studio_floor(.12);b,l,h=brand_box(.48);l.rotation_euler.x=-1.9;r,cl,W,H=cbox();kk=fillbox(r).children[0];r.scale=(1.12,)*3;gl=point((0,0,h*.55),14,(1,.5,.18),.08)
    area((-1.0,-1.0,1.5),(0,-.1,.6),.5,26,(1,.90,.78));area((1.2,.3,1.3),(0,0,.5),.3,26,(1,.42,.12),sy=1.2);area((-.9,.9,1.2),(0,0,.5),.3,20,(1,.62,.32),sy=1.2);smoke_card((0,1.6,.6),4,2.4,(1,.42,.13),.12,4,3);c=camera((0,-1,1.4),(0,0,.6),46,3.6,(0,0,.6))
    def fn(f):
        kk.scale=(1,1,1 if f<25.4 else .62);q=ss(12,30,f);cl.rotation_euler.x=-1.95*(1-q**1.4)-.05*math.sin(pi*min(max((f-30)/5,0),1));dn=ss(36,58,f);r.location=(0,0,lerp(h+.10,.02,dn)+.008*math.sin(f*.1)*(1-dn));r.rotation_euler.z=lerp(-.25,0,ss(0,40,f));l.rotation_euler.x=-1.9*(1-ss(60,72,f)**1.6)-.05*math.sin(pi*min(max((f-72)/5,0),1));gl.data.energy=14*(1-ss(66,72,f))
        t=ss(30,80,f);cam_set(c,lerp((.12+.12*f/40,-.95,h+.72),(.45,-1.75,.80),t),lerp((0,-.02,h+.10),(0,0,.27),t),0,lerp((0,-.10,h+.18),(0,-.2,.3),t),.003+.012*math.exp(-max(f-72,0)/2)*(f>=72),f)
    return fn,[r,cl,l,c,kk],[(gl.data,'energy'),(c.data.dof,'focus_distance')]
def give(s):
    """courier offers the open bag to camera"""
    set_world((.16,.18,.30),.10);studio_floor(.16);cr,b,l,h=courier4('carry',.42);cr.rotation_euler.z=-pi/2;r,cl,W,H=cbox();r.parent=b;fillbox(r);r.location=(0,0,.175);cl.rotation_euler.x=-1.0;r.scale=(1.0,)*3;cl.scale=(1e-3,)*3;rnd=random.Random(4)
    for i in range(34):o=sphere('bk',.06,emis('bk%d'%(i%3),[(1,.46,.15),(1,.62,.30),(1,.30,.06)][i%3],9),None,12,16);o.location=(rnd.uniform(-3.4,3.4),rnd.uniform(6,9),rnd.uniform(.2,3.6))
    area((-1.2,-2.2,2.6),(0,-.4,1.1),.8,62,(1,.88,.76));area((1.6,1.2,2.2),(0,0,1.2),.5,90,(1,.42,.12),sy=1.6);area((-1.6,1.2,2.0),(0,0,1.2),.5,60,(1,.62,.34),sy=1.6);smoke_card((0,3.4,1.4),8,4,(1,.42,.14),.12,4,2);gl=point((0,-.45,1.15),0,(1,.55,.22),.05);c=camera((0,-3,1.4),(0,0,1.2),40,3,(0,-.6,1.1))
    def fn(f):
        q=ss(0,26,f);cr.location=(0,lerp(.9,0,q),.010*abs(math.sin(q*pi*3)));l.rotation_euler.x=-1.85*ease_out(24,44,f,3);gl.data.energy=5*ss(26,40,f);gl.location=(0,cr.location.y-.47,1.22);t=ss(16,70,f);cam_set(c,lerp((.35,-2.9,1.35),(.05,-1.36,1.86),t),lerp((0,0,1.18),(0,-.40,1.06),t),0,lerp((0,-.65,1.1),(0,-.47,1.06),t),.005,f)
    return fn,[cr,l,gl,c],[(gl.data,'energy'),(c.data.dof,'focus_distance')]
R={'pour':(pour,90),'cut':(cut,66),'rings':(rings,66),'pack':(pack,84),'give':(give,80)}
