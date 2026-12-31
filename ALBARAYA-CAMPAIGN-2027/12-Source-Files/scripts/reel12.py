from kit3 import *
def swirl(name,R,parent=None,st=14,sc=3.2,tw=2.6,col=((.5,.03,.0),(1,.24,.02),(1,.72,.30)),fade=True):
    """spiral energy disc in the xy plane; returns object, rotation input, strength input"""
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;N.clear();o=N.new('ShaderNodeOutputMaterial');tc=N.new('ShaderNodeTexCoord');ln=N.new('ShaderNodeVectorMath');ln.operation='LENGTH';L.new(tc.outputs['Object'],ln.inputs[0]);dv=N.new('ShaderNodeMath');dv.operation='DIVIDE';dv.inputs[1].default_value=R;L.new(ln.outputs['Value'],dv.inputs[0]);lg=N.new('ShaderNodeMath');lg.operation='LOGARITHM';lg.inputs[1].default_value=math.e;mx=N.new('ShaderNodeMath');mx.operation='MAXIMUM';mx.inputs[1].default_value=.02;L.new(dv.outputs[0],mx.inputs[0]);L.new(mx.outputs[0],lg.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY_ADD';mu.inputs[1].default_value=tw;mu.inputs[2].default_value=0;L.new(lg.outputs[0],mu.inputs[0]);vr=N.new('ShaderNodeVectorRotate');vr.rotation_type='Z_AXIS';L.new(tc.outputs['Object'],vr.inputs['Vector']);L.new(mu.outputs[0],vr.inputs['Angle']);nm=N.new('ShaderNodeVectorMath');nm.operation='NORMALIZE';L.new(vr.outputs[0],nm.inputs[0]);ad=N.new('ShaderNodeCombineXYZ');L.new(dv.outputs[0],ad.inputs[2]);av=N.new('ShaderNodeVectorMath');av.operation='ADD';L.new(nm.outputs[0],av.inputs[0]);L.new(ad.outputs[0],av.inputs[1]);no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=sc;no.inputs['Detail'].default_value=5;L.new(av.outputs[0],no.inputs[0]);cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.40;e[0].color=(.02,.002,0,1);e[1].position=.72;e[1].color=(*col[2],1);q=e.new(.50);q.color=(*col[0],1);q=e.new(.60);q.color=(*col[1],1);L.new(no.outputs[0],cr.inputs[0]);em=N.new('ShaderNodeEmission');L.new(cr.outputs[0],em.inputs[0]);sm=N.new('ShaderNodeMath');sm.operation='MULTIPLY';sm.inputs[1].default_value=st;c2=N.new('ShaderNodeValToRGB');g=c2.color_ramp.elements;g[0].position=0;g[0].color=(1,1,1,1);g[1].position=1;g[1].color=(.0,.0,.0,1) if fade else (1,1,1,1);k=g.new(.30);k.color=(.35,.35,.35,1);k=g.new(.80);k.color=(.5,.5,.5,1);k=g.new(.93);k.color=(1.0,1.0,1.0,1);L.new(dv.outputs[0],c2.inputs[0]);L.new(c2.outputs[0],sm.inputs[0]);L.new(sm.outputs[0],em.inputs[1]);L.new(em.outputs[0],o.inputs[0]);n=96;ob=mesh(name,[(0,0,0)]+[(R*math.cos(2*pi*j/n),R*math.sin(2*pi*j/n),0) for j in range(n)],[(0,1+j,1+(j+1)%n) for j in range(n)],m,False,parent);return ob,mu.inputs[2],sm.inputs[1]
def lemon(parent):
    m=mat('lem',rough=.35,coat=.3,sss=.2,sscale=.004,ssr=(1,.8,.1),noisecol=(20,[(.3,(.72,.44,.02)),(.7,(.85,.60,.04))]),bump=(240,.6,.001));return lathe('lm',[(max(.0003,.031*math.sin(t)**(.85)),.040*-math.cos(t)*(1+.18*abs(math.cos(t))**6)) for t in np.linspace(0,pi,40)],m,60,parent,sharp=0)
def fridge(s):
    set_world((.10,.14,.26),.03);wl=mat('kw',rough=.7,noisecol=(1.2,[(.3,(.09,.085,.08)),(.7,(.15,.14,.13))]),bump=(20,.2,.004));bd=mat('fb',(.05,.052,.055),.28,metal=.85,bump=(400,.06,.0004));wh=mat('fw',(.72,.76,.80),.32,coat=.3);gl=mat('fg',(1,1,1),.02,trans=1,ior=1.3);cab=mat('cb',(.05,.028,.016),.45,coat=.2,bump=(18,.3,.003))
    box('wl',(6,.1,3.2),wl,(0,.85,1.6),bevel=0);mesh('fl',[(-3,-4,0),(3,-4,0),(3,1,0),(-3,1,0)],[(0,1,2,3)],mat('kf',(.05,.045,.04),.22,coat=.3,bump=(12,.1,.002)),False)
    for x in(-1.25,1.25):box('cb',(1.65,.62,.90),cab,(x,.45,.45),bevel=.01);box('ct',(1.70,.68,.04),mat('ctp',(.02,.02,.021),.15,coat=.5),(x,.42,.92),bevel=.006);box('uc',(1.65,.38,.75),cab,(x,.6,1.95),bevel=.01)
    W,H,D=.74,1.80,.66;Y=.12
    for q in(((.04,D,H),(-W/2,Y+D/2,H/2)),((.04,D,H),(W/2,Y+D/2,H/2)),((W,D,.04),(0,Y+D/2,H)),((W,D,.10),(0,Y+D/2,.05)),((W,.03,H),(0,Y+D,H/2))):box('fb',q[0],bd,q[1],bevel=.008)
    for q in(((.03,D-.06,H-.14),(-W/2+.035,Y+D/2,H/2+.02)),((.03,D-.06,H-.14),(W/2-.035,Y+D/2,H/2+.02)),((W-.06,D-.06,.03),(0,Y+D/2,H-.035)),((W-.06,D-.06,.03),(0,Y+D/2,.115))):box('fi',q[0],wh,q[1],bevel=.01)
    bk=box('bk',(W-.06,.02,H-.14),wh,(0,Y+D-.03,H/2+.02),bevel=0);SH=[]
    for z in(.50,.86,1.22,1.52):o=empty('shf',(0,Y+D/2-.01,z));box('sg',(W-.10,D-.12,.007),gl,bevel=.002,parent=o);box('se',(W-.10,.012,.016),mat('sem',(.7,.7,.7),.2,metal=1),(0,-(D-.12)/2,0),bevel=.003,parent=o);SH.append(o)
    pv=empty('fdh',(-W/2-.01,Y-.01,0));box('fd',(W+.02,.055,H),bd,(W/2+.01,-.03,H/2),bevel=.012,parent=pv);box('fdi',(W-.05,.03,H-.10),wh,(W/2+.01,.01,H/2),bevel=.01,parent=pv);limb([(W-.05,-.06,.75),(W-.05,-.10,.78),(W-.05,-.10,1.25),(W-.05,-.06,1.28)],[.010]*4,mat('hd2',(.6,.6,.6),.15,metal=1),pv,k=16)
    for z in(.45,.85,1.25):box('fr',(W-.12,.09,.07),gl,(W/2+.01,.06,z),bevel=.01,parent=pv)
    lm=lemon(None);lm.rotation_euler=(0,pi/2,.5);L0=Vector((.06,.32,1.258));cl=area((0,Y+.20,H-.06),(0,Y+.3,0),.42,0,(.78,.90,1));cl2=area((0,-.05,1.2),(0,.6,1.2),.5,0,(.78,.90,1));w=box('le',(.30,.10,.012),emis('le2',(.8,.92,1),0),(0,Y+.25,H-.055),bevel=0);we=w.data.materials[0].node_tree.nodes['Emission'].inputs[1];area((1.6,-1.8,2.3),(0,0,1),.8,14,(1,.55,.25))
    po,ro,stt=swirl('sw12',.36);po.location=(0,Y+D-.05,1.12);po.rotation_euler.x=pi/2;pt=point((0,.45,1.12),0,(1,.36,.06),.12);sp=[];b0=sphere('sk',1,emis('sk12',(1,.42,.08),40),None,6,8);b0.location=(0,0,-50);rnd=random.Random(8)
    for i in range(70):sp.append((inst(b0,(0,0,-9)),rnd.uniform(0,6.28),rnd.uniform(.05,.36),rnd.uniform(.5,1.8),rnd.uniform(0,12),rnd.uniform(.0015,.004)))
    c=camera((0,-1.6,1.3),(0,.5,1.1),30,3.2,(0,.3,1.2));c.data.clip_start=.01;I=42
    def fn(f):
        op=ease_out(-3,18,f,3);pv.rotation_euler.z=-(.25+1.75*op);L=ss(-2,8,f)*(1 if f<30 or f in(33,36,37,41) else (.25 if f<I else .12));cl.data.energy=16*L;cl2.data.energy=3.5*L;we.default_value=16*L;k=ss(I,I+9,f);po.scale=(max(k,1e-4)*(1+.03*math.sin(f*.9)),)*3;ro.default_value=-f*.22;stt.default_value=5.5*k;pt.data.energy=34*k*(1+.15*math.sin(f*1.7));w_=ss(I-14,I+10,f)
        for i,o in enumerate(SH):o.rotation_euler=(.006*w_*math.sin(f*1.9+i),.008*w_*math.sin(f*2.3+i*2),0)
        g=ss(I+10,I+30,f);lm.location=lerp(L0+Vector((.003*w_*math.sin(f*2.1),0,.004*w_*abs(math.sin(f*1.6)))),(0,Y+D-.06,1.12),g**2)+Vector((0,-.10*math.sin(pi*g),.10*math.sin(pi*g)));lm.rotation_euler=(g*5,pi/2+g*4,.5+g*9);lm.scale=(1-.92*ss(.8,1,g),)*3
        for o,a,r,v,p,q in sp:
            if f<I:o.scale=(1e-5,)*3;continue
            t=((f-I+p)%12)/12;R_=r*(1-t*.5)+.02;a2=a+3.5*t;o.location=(R_*math.cos(a2),Y+D-.08-v*t*.55,1.12+R_*math.sin(a2));o.scale=(q*(1-t),)*3
        z=ss(I+16,I+42,f)**1.6;cam_set(c,lerp((.02,-1.62+.004*f,1.30),(0,.66,1.12),z),(0,.80,lerp(1.14,1.12,z)),.9*z**2,(0,lerp(.30,.74,ss(I,I+20,f)),1.2),.003+.007*ss(I,I+8,f),f*2.5)
    return fn,[pv,po,lm,c]+SH+[q[0] for q in sp],[(cl.data,'energy'),(cl2.data,'energy'),(we,'default_value'),(ro,'default_value'),(stt,'default_value'),(pt.data,'energy'),(c.data.dof,'focus_distance')]
def tunnel(s):
    set_world((1,.3,.1),.0);m=bpy.data.materials.new('tun');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;N.clear();o=N.new('ShaderNodeOutputMaterial');em=N.new('ShaderNodeEmission');L.new(em.outputs[0],o.inputs[0]);uv=N.new('ShaderNodeAttribute');uv.attribute_name='tc';mp=N.new('ShaderNodeMapping');L.new(uv.outputs['Vector'],mp.inputs[0]);mp.inputs['Scale'].default_value=(2.6,2.6,.22);no=N.new('ShaderNodeTexNoise');no.inputs['Detail'].default_value=6;no.inputs['Roughness'].default_value=.62;no.inputs['Scale'].default_value=1.6;L.new(mp.outputs[0],no.inputs[0]);cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.44;e[0].color=(.006,.001,.0004,1);e[1].position=.74;e[1].color=(1,.66,.26,1);q=e.new(.54);q.color=(.16,.012,.0,1);q=e.new(.64);q.color=(1,.20,.012,1);L.new(no.outputs[0],cr.inputs[0]);L.new(cr.outputs[0],em.inputs[0]);em.inputs[1].default_value=.85
    cx=lambda y:.55*math.sin(y*.16);cz=lambda y:.42*math.sin(y*.13+1);n,k=150,64;v=[];A=[]
    for i in range(n):
        y=-2+i*.24
        for j in range(k):a=2*pi*j/k;r=1.55*(1+.10*nz((math.cos(a),math.sin(a),y*.6),1.2));v.append((cx(y)+r*math.cos(a),y,cz(y)+r*math.sin(a)));b=a+y*.42;A.append((math.cos(b),math.sin(b),y))
    tu=mesh('tun',v,grid_faces(n,k),m,True);at=tu.data.attributes.new('tc','FLOAT_VECTOR','POINT')
    for i,q in enumerate(A):at.data[i].vector=q
    B=[burger(None,.1)[0],pizza(None,.16,2),donut(None),fries(None),cup(None,.16),wrapped(None),donut(None,(.62,.10,.16),.052,4),donut(None,(.70,.24,.03),.052,6),cake(-.36,.36,.125,seed=5)[0]];S=[2.9,2.4,4.8,3.2,3.0,.62,4.6,4.6,3.0];rnd=random.Random(12);F_=[]
    def clone(e):
        r=bpy.data.objects.new('cl',None);link(r);r.empty_display_size=.01
        def rec(a,p):
            for c in a.children:q=c.copy();link(q);q.parent=p;q.matrix_parent_inverse=c.matrix_parent_inverse.copy();rec(c,q)
        rec(e,r);return r
    for i in range(27):
        k_=i%9;b=B[k_] if i<9 else clone(B[k_]);y=1.6+i*1.02;a=i*2.4;r=rnd.uniform(.50,.92);F_.append((b,y,a,r,S[k_]*rnd.uniform(.85,1.15),[rnd.uniform(-.06,.06) for _ in range(3)],rnd.uniform(0,6)))
    ne=emis('ne12',(1,.30,.03),7)
    for i in range(9):
        y=3.2+i*3.1;e=empty('ng',(cx(y),y,cz(y)));e.rotation_euler=(0,i*.5,0);P_=[(-.95,0,-.8),(-.95,0,.55),(-.6,0,.98),(0,0,1.12),(.6,0,.98),(.95,0,.55),(.95,0,-.8)];tube('nt',P_,.018,ne,e,cyclic=True)
    en=sphere('end',.9,emis('end',(1,.80,.52),40),None,24,32);en.location=(cx(31.5),31.5,cz(31.5));kl=area((0,0,0),(0,1,0),.9,30,(1,.86,.70));k2=point((0,0,0),24,(1,.45,.12),.2);c=camera((0,0,0),(0,1,0),21,None);sk=[];b0=sphere('st',1,emis('st12',(1,.62,.28),26),None,6,8);b0.location=(0,0,-50)
    for i in range(170):y=rnd.uniform(0,31);a=rnd.uniform(0,6.28);r=rnd.uniform(.35,1.35);inst(b0,(cx(y)+r*math.cos(a),y,cz(y)+r*math.sin(a)),(0,0,0),1).scale=(.0035,.05,.0035)
    n_=118
    def fn(f):
        t=f/n_;y=lerp(-.6,30.2,.72*t+.28*t**2.4);cam_set(c,(cx(y)*.92,y,cz(y)*.92),(cx(y+2.2),y+2.2,cz(y+2.2)),.7*math.sin(f*.035)+.010*f,None,.012,f*2);kl.location=c.location+Vector((.35,-.10,.45));kl.rotation_mode='QUATERNION';kl.rotation_quaternion=Vector((-.12,1,-.18)).to_track_quat('-Z','Y');k2.location=(cx(y+4),y+4,cz(y+4))
        for b,y0,a,r,s_,w,p in F_:a2=a+f*.012;b.location=(cx(y0)+r*math.cos(a2),y0,cz(y0)+r*math.sin(a2));b.rotation_euler=(p+f*w[0],p*1.7+f*w[1],p+f*w[2]);b.scale=(s_,)*3
    return fn,[b[0] for b in F_]+[c,kl,k2],[]
def exitb(s):
    set_world((.10,.14,.26),.06);dm=mat('dm',(1,1,1),0,trans=1,ior=1.33);fn0,ob,da=reel01.door(s,dm);bg_,e,e2,e3,pv,cam=ob[:6];X=60;b,l,h=brand_box(.50);b.location=(X,.10,.14);b.rotation_euler.z=.0;po,ro,stt=swirl('sw12b',.225,b);po.location=(0,0,h-.10);gl=point((X,.10,.14+h+.10),0,(1,.36,.06),.10);dv=ob[6:]
    P_=[(burger(None,.1)[0],1.15,(-.09,-.03,.02),(0,0,.3)),(fries(None),1.2,(.11,.03,-.05),(0,.12,.4)),(donut(None),1.25,(.05,-.13,.03),(1.15,0,.2)),(donut(None,(.62,.10,.16),.052,4),1.2,(-.13,.12,.05),(1.0,.3,.5)),(cup(None,.15),1.0,(.0,.12,-.05),(0,0,0)),(wrapped(None),.24,(.14,-.10,-.06),(0,.18,0))];stm=smoke_card((X,.12,.14+h+.32),.55,.5,(1,.62,.32),0,4,3)[0];mu=[n for n in stm.data.materials[0].node_tree.nodes if n.type=='MATH' and not n.inputs[1].is_linked][0].inputs[1];b0=sphere('sk',1,emis('sk12',(1,.42,.08),40),None,6,8);b0.location=(0,0,-50);rnd=random.Random(8);sp=[(inst(b0,(0,0,-9)),rnd.uniform(0,6.28),rnd.uniform(.05,.5),rnd.uniform(1.4,3.6),rnd.uniform(.0015,.004)) for _ in range(90)];fl=box('flr',(.44,.44,.02),mat('kr12',(.36,.20,.09),.8),(0,0,h-.115),bevel=0,parent=b)
    def fn(f):
        fn0(60)
        for x in(e,e2,e3):x.location=(0,0,-60)
        for o in dv:o.location.z-=50
        bg_.location=(X,0,-50);l.rotation_euler.x=-1.95-.10*math.exp(-f/8)*math.sin(f*.8);k=1-ss(34,52,f);po.scale=(max(k,1e-4),)*3;ro.default_value=-f*.24;stt.default_value=5.5*k;gl.data.energy=46*k+5;fl.location.z=h-.115 if f>34 else h-.16;mu.default_value=.7*ss(50,70,f);T=Vector((X,.10,.14+h-.10));pv.rotation_euler.z=1.45*ss(56,84,f)
        for i,(o,s_,p,r) in enumerate(P_):
            t0=6+i*3.0;t=max(f-t0,0)/24;u=ss(t0,t0+10,f);d=ss(t0+20,t0+36,f);a=i*1.05+f*.05;up=Vector((.42*math.cos(a),.30*math.sin(a)-.1,.62+.10*math.sin(f*.12+i)));q=lerp(lerp((0,0,-.10),up,u),Vector(p)+Vector((0,0,.055)),d);o.location=T+q+Vector((0,0,.10*math.sin(pi*d)));w=(1-d);o.rotation_euler=(r[0]+w*(f*.07+i),r[1]+w*(f*.05),r[2]+w*f*.08);o.scale=(s_*max(ss(t0,t0+8,f),1e-4),)*3
        for o,a,v,vz,q in sp:t=f/24;z=vz*t-3.2*t*t;o.location=T+Vector((math.cos(a)*v*t*1.6,math.sin(a)*v*t*1.6,z));o.scale=(q*max(0,1-t/1.6)+1e-5,)*3
        t=ease_out(0,58,f,2.4);cam_set(cam,lerp((X,.06,1.02),(X-.22,-2.55,1.18),t),lerp((X,.10,.60),(X+.0,.25,.66),t),1.1*(1-t)**2,lerp(T,Vector((X,-.12,.5)),ss(20,50,f)),.004+.02*math.exp(-f/6),f*2)
    return fn,ob+[b,l,po,fl,stm]+[p[0] for p in P_]+[q[0] for q in sp],[(ro,'default_value'),(stt,'default_value'),(gl.data,'energy'),(mu,'default_value')]+da
R={'fridge':(fridge,84),'tunnel':(tunnel,118),'exit':(exitb,118)}
if __name__=='__main__':run(R,'r12',None)
