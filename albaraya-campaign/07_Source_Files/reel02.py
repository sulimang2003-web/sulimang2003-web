from kit2 import *
import reel01
def glowmat(col,st):
    m=bpy.data.materials.new('gw');m.use_nodes=True;t=m.node_tree;N=t.nodes;N.clear();L=t.links;e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=st;tr=N.new('ShaderNodeBsdfTransparent');a=N.new('ShaderNodeAddShader');o=N.new('ShaderNodeOutputMaterial')
    lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;iv=N.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;L.new(lw.outputs[1],iv.inputs[1]);pw=N.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=1.6;L.new(iv.outputs[0],pw.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=st;L.new(pw.outputs[0],mu.inputs[0]);L.new(mu.outputs[0],e.inputs[1])
    L.new(e.outputs[0],a.inputs[0]);L.new(tr.outputs[0],a.inputs[1]);L.new(a.outputs[0],o.inputs[0]);return m,e.inputs[0],mu.inputs[1]
def beam(r0,r1,h,col,st,parent=None):
    m,c,s=glowmat(col,st);o=lathe('beam',[(r0,0),(r1,-h)],m,96,parent);o.visible_shadow=False;o.visible_diffuse=False;return o,c,s
def ufo(R=7.):
    u=empty('ufo');b=mat('uh',(.045,.047,.052),.30,metal=.95,bump=(1.4,.25,.03),rough_noise=(2.2,.18,.5,.35,.65));d=mat('ud',(.012,.012,.014),.5,metal=.7);q=R/7
    lathe('hull',[(z*q,y*q) for z,y in[(.001,1.9),(1.2,1.85),(2.2,1.5),(2.6,1.05),(3.4,.85),(5.6,.42),(6.8,.10),(7.0,-.04),(6.9,-.18),(6.3,-.34),(6.2,-.30),(6.05,-.42),(4.4,-.74),(4.3,-.68),(4.15,-.82),(2.4,-1.05),(2.3,-.95),(1.7,-.95)]],b,160,u,sharp=25)
    em=emis('ue',(.62,.82,1),26);lathe('core',[(.001,-.93*q),(1.7*q,-.95*q)],em,96,u,sharp=0);ring=empty('ring',parent=u);lm=emis('ul',(.7,.86,1),22)
    for i in range(28):
        a=2*pi*i/28;o=box('l',(.46*q,.12*q,.05*q),lm,(6.55*q*math.cos(a),6.55*q*math.sin(a),-.30*q),(0,-.22,a),.02*q,parent=ring);o.rotation_euler=(0,.25,a)
    for i in range(48):
        a=2*pi*i/48;box('rib',(1.55*q,.07*q,.07*q),d,(5.2*q*math.cos(a),5.2*q*math.sin(a),-.60*q),(0,-.19,a),.012*q,parent=u)
    for i in range(12):
        a=2*pi*i/12;box('p',(.7*q,.5*q,.14*q),d,(3.3*q*math.cos(a),3.3*q*math.sin(a),-.93*q),(0,-.12,a),.03*q,parent=u)
    return u,ring,em,lm
E1=lambda m:m.node_tree.nodes['Emission'].inputs[1]
COLD=(.45,.72,1);WARM=(1,.36,.07)
def setup():
    street();car((-1.95,7.2,0),-pi/2+.05);car((2.0,15,0),pi/2,(.09,.02,.015));u,ring,em,lm=ufo();u.location=(0,15,15.2);bm,bc,bs=beam(1.6,3.3,15,COLD,.20,u);bm.location.z=-.95;b2,c2,s2=beam(1.1,2.2,15,COLD,.16,u);b2.location.z=-.95
    sp=spot((0,15,14),(0,15,0),24000,COLD,30,.4,.8);k=area((0,7.5,2.0),(0,15,6),3,420,(1,.72,.45));bg,L=burger();bg.location=(0,15,5);bg.scale=(24,)*3;smoke_card((0,24,9),22,20,(.35,.6,1),.10,3,2.5)
    lf=mat('lett',rough=.4,sss=.2,ssr=(.4,1,.2),sscale=.02,noisecol=(5,[(.3,(.04,.16,.015)),(.7,(.16,.36,.05))]));sd=mat('sd2',(.86,.69,.42),.4);rnd=random.Random(3);D=[]
    for i in range(90):
        o=leafmesh(lf,None,rnd.uniform(.12,.32)) if i%4==0 else inst(D[1][0],scale=rnd.uniform(.6,1.4)) if i>1 else sphere('sds',.05,sd,None,8,12)
        if i==1:o.data.transform(Matrix.Diagonal((.65,1.1,.45,1)))
        a=rnd.uniform(0,6.28);D.append((o,a,rnd.uniform(.6,2.9),rnd.uniform(0,14),rnd.uniform(.03,.09)))
    return u,ring,em,lm,bc,bs,c2,s2,sp,bg,D
def debris(D,f,up=1):
    for o,a,r,z,v in D:o.location=(r*math.cos(a+f*.02),15+r*math.sin(a+f*.02),(z+v*f*up)%14);o.rotation_euler=(f*.04+a,f*.05*(1+z%1),a)
def pull(s):
    u,ring,em,lm,bc,bs,c2,s2,sp,bg,D=setup();c=camera((0,0,1.2),(0,15,7),30,None)
    def fn(f):
        z=lerp(3.4,8.6,ss(0,100,f)**1.1);bg.location=(.12*math.sin(f*.09),15,z+.12*math.sin(f*.17));bg.rotation_euler=(.10*math.sin(f*.05),.13*math.sin(f*.043+1),f*.012);ring.rotation_euler.z=f*.05;u.rotation_euler=(.03*math.sin(f*.04),.03*math.cos(f*.05),0)
        fl=1-.35*(f in(3,4,7,40,41,72));sp.data.energy=24000*fl;bs.default_value=.20*fl;s2.default_value=.16*fl;debris(D,f);cam_set(c,(lerp(-1.6,-.5,f/100),lerp(-2.5,.8,ss(0,100,f)),lerp(.55,1.25,f/100)),(0,15,lerp(6.3,8.3,ss(0,100,f))),.02*math.sin(f*.04),None,.035,f*2.2)
    return fn,[u,ring,bg,c]+[d[0] for d in D],[(sp.data,'energy'),(bs,'default_value'),(s2,'default_value')]
def twist(s):
    u,ring,em,lm,bc,bs,c2,s2,sp,bg,D=setup();b,lid,h=brand_box(1.05);b.location=(0,4.4,.0);b.rotation_euler.z=.32;gl=point((0,0,.5),0,(1,.42,.09),.2,b);o3,oc,os_=beam(.42,2.6,-13,WARM,0);o3.location=(0,4.4,.9);wl=spot((0,4.4,1.0),(0,8,12),0,(1,.42,.1),46,.7,.2);area((-2.2,.4,2.6),(0,4.4,.5),1.2,60,(1,.85,.7));c=camera((0,0,1),(0,4,2),30,None);A,B_=24,58
    def fn(f):
        op=ease_out(8,18,f,3)*(1-ss(B_+4,B_+9,f)**2);lid.rotation_euler.x=-2.0*op;gl.data.energy=160*op;on=ss(12,20,f)*(1-ss(B_+3,B_+8,f));os_.default_value=.13*on;wl.data.energy=9000*on;cold=1-ss(16,24,f)*(1)+.0
        fl=cold if f<B_ else .0+.5*(f%7<2)*(f<B_+26);sp.data.energy=24000*fl;bs.default_value=.20*fl;s2.default_value=.16*fl;E1(em).default_value=26*max(fl,.12);E1(lm).default_value=22*max(fl,.25 if f%9<6 else .05)
        g=ss(A,B_,f)**2.2;w=1-g;bg.location=(.25*math.sin(f*.8)*(18<f<30)*.6+.0,lerp(15,4.4,g**.8),lerp(8.8,.55,g));k=lerp(24,2.7,g**.75);bg.scale=(k if f<B_+3 else 1e-4,)*3;bg.rotation_euler=(.5*g,0,1.2+f*.02+g*7)
        sq=.10*math.exp(-max(f-B_-9,0)/4)*math.cos((f-B_-9)*1.0)*(f>=B_+9);b.scale=(1+sq*.4,1+sq*.4,1-sq);ring.rotation_euler.z=5+f*.05*cold;q=ss(B_+14,B_+30,f)*(1-ss(B_+44,B_+60,f));lv=ss(B_+30,102,f)**2;u.rotation_euler=(.30*q+.5*lv,.10*q,0);u.location=(4*lv,15-2.2*q+26*lv,15.2-2.0*q+16*lv)
        debris(D,f,1 if f<20 else -3 if f<60 else 0)
        for o,*_ in D:o.location.z=o.location.z if f<62 else max(.05,o.location.z-(f-62)*.4)
        t=ss(B_-22,B_+8,f);sh=.09*math.exp(-abs(f-B_-9)/5);cam_set(c,(lerp(-1.1,-.55,t),lerp(-.6,.55,t),lerp(.7,1.0,t)),lerp((0,9,5.6),(.0,4.6,1.6),t) if f<B_+14 else lerp((0,4.6,1.6),(0,5.2,2.15),ss(B_+14,B_+34,f)),0,None,.02+sh,f*3)
    return fn,[u,ring,bg,b,lid,c]+[d[0] for d in D],[(sp.data,'energy'),(bs,'default_value'),(s2,'default_value'),(os_,'default_value'),(wl.data,'energy'),(gl.data,'energy'),(E1(em),'default_value'),(E1(lm),'default_value')]
def door(s):
    set_world((.10,.14,.26),.06);dm=mat('dm',(1,1,1),0,trans=1,ior=1.33);fn0,ob,da=reel01.door(s,dm);bg_,e,e2,e3,pv,cam=ob[:6];X=60;u,ring,em,lm=ufo(.42);bm,bc,bs=beam(.10,.27,1.32,COLD,.2,u);bm.location.z=-.05;sp=spot((0,0,-.07),(0,0,-3),0,COLD,26,.5,.03);sp.parent=u;sp.rotation_mode='XYZ';sp.rotation_euler=(0,0,0)
    dv=ob[6:]
    def fn(f):
        fn0(100)
        for x in(e,e2,e3):x.location=(0,0,-60)
        for o in dv:o.location.z-=50
        a=ss(14,44,f);hov=.03*math.sin(f*.13);u.location=(X+lerp(-1.5,.0,a)+.03*math.sin(f*.08),.10+lerp(-.6,0,a),lerp(2.2,1.52,a)+hov);u.rotation_euler=(.12*math.sin(f*.1),lerp(.35,0,a)+.05*math.sin(f*.12),0);ring.rotation_euler.z=f*.12;on=ss(46,54,f)*(1 if f not in(50,51) else .3);sp.data.energy=260*on;bs.default_value=.2*on
        up=ss(58,100,f);bg_.location=(X+.012*math.sin(f*.9)*(54<f<70),.18,.14+.42*up);bg_.rotation_euler=(.05*math.sin(f*.2)*up,.06*math.sin(f*.17)*up,-.10+.5*up);bg_.scale=(1.35,)*3
        cam_set(cam,(X+lerp(-.30,-.12,f/104),-3.05+.002*f,.92),(X+.02,.4,.98),0,(X,.1,.5),.006,f)
    return fn,ob+[u,ring],[(sp.data,'energy'),(bs,'default_value')]+da
R={'pull':(pull,92),'twist':(twist,104),'door':(door,104)}
if __name__=='__main__':run(R,'r02',None)
