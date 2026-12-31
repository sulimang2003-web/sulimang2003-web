from food2 import *
def table():
    w=mat('tbl',rough=.28,coat=.4,noisecol=(5,[(.3,(.018,.007,.003)),(.7,(.055,.022,.009))]),bump=(30,.2,.002));t=w.node_tree
    for n in t.nodes:
        if n.type=='TEX_NOISE':
            mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,9,1);l=n.inputs[0].links[0];src=l.from_socket;t.links.remove(l);t.links.new(src,mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs[0])
    box('tb',(3,3,.08),w,(0,0,-.04),bevel=.01)
def base():
    table();plate(.125);k,z=cake(-.32,.32,.125,seed=3);k.location=(-.055,0,.006);fa=fork();fb=fork();area((-.5,.45,.55),(0,0,.05),.35,20,(1,.85,.66));area((.55,.40,.32),(0,0,.06),.18,15,(1,.48,.16),sy=.6);area((0,-.7,.55),(0,0,.05),.5,8.0,(1,.82,.62),sy=.12);smoke_card((0,.9,.3),2,1.4,(1,.40,.12),.12,6,2.4)
    for i,(x,y) in enumerate([(-.5,1.0),(.35,1.15),(.05,1.4),(-.2,1.25),(.6,1.0)]):sphere('bk',.022,emis('bk',(1,.5,.18),16),None,12,16).location=(x,y,.18+.07*math.sin(i*2))
    return k,z,fa,fb
TIP=(0,.0,.060)
def forks(fa,fb,d,h=.055,ja=0,jb=0,tilt=.30):
    fa.location=(-d,-.035,h+ja);fa.rotation_euler=(0,tilt,0);fb.location=(d,-.035,h+jb);fb.rotation_euler=(0,tilt,pi)
def drip(s):
    k,z,fa,fb=base();k.rotation_euler.z=-pi/2+.10;k.location=(0,.055,.006);c=camera((0,-.3,.1),(0,0,.06),70,2.8,(0,-.06,.06));gn=bpy.data.materials['gan'];key=bpy.data.objects[k['pour']].data.shape_keys.key_blocks['dry']
    def fn(f):
        key.value=1-ss(0,62,f)**.8;d=lerp(.32,.026,ease_out(42,64,f,3));forks(fa,fb,d,.133,.0012*nz((f*.3,0,0),1),.0012*nz((0,f*.3,4),1));t=ss(16,66,f);cam_set(c,lerp((-.085,-.27,.105),(.0,-.56,.150),t),lerp((.004,-.03,.088),(0,-.01,.098),t),0,(0,-.066,.085) if f<30 else lerp((0,-.066,.085),(0,-.042,.13),ss(30,60,f)),.0015,f)
    return fn,[fa,fb,c],[(key,'value'),(c.data.dof,'focus_distance')]
def duel(s):
    k,z,fa,fb=base();k.rotation_euler.z=-pi/2+.10;k.location=(0,.055,.006);c=camera((0,-.3,.1),(0,0,.06),70,2.6,(0,-.06,.06));sk=[sphere('sp',.0009,emis('sk',(1,.7,.3),60),None,6,8) for _ in range(26)];rnd=random.Random(2);V=[(rnd.gauss(0,.16),rnd.uniform(-.2,.02),rnd.uniform(.05,.4)) for _ in sk];HIT=(34,48,60)
    def fn(f):
        d=.026;yaw=0;h=.133
        for i,t in enumerate(HIT):
            g=math.exp(-((f-t)/3.2)**2);d-=.020*g;yaw+=(.30 if i%2 else -.30)*g;h+=(.012+.008*i)*g
        w=.0016*(1+f/30);forks(fa,fb,d,h,w*nz((f*.45,0,0),1),w*nz((0,f*.45,4),1));fa.rotation_euler=(yaw,.30,yaw*.6);fb.rotation_euler=(-yaw,.30,pi+yaw*.6);t0=max([t for t in HIT if t<=f] or [-99]);dt=(f-t0)/24
        for o,v in zip(sk,V):o.location=(v[0]*dt,-.045+v[1]*dt,h+.004+v[2]*dt-1.6*dt*dt) if dt<.4 else (0,0,-1)
        a=lerp(-.5,.42,ss(0,74,f));sh=.004*max(0,math.exp(-dt*9)) if dt>=0 else 0;cam_set(c,(.46*math.sin(a),-.46*math.cos(a)-.02,.142),(0,-.02,.122),0,(0,-.04,.132),.002+sh,f*3)
    return fn,[fa,fb,c]+sk,[(c.data.dof,'focus_distance')]
def full(s):
    k,z,fa,fb=base();k.rotation_euler.z=-pi/2+.10;k.location=(0,.055,.006);b,lid,h=brand_box(.36);ck,zc=cake(0,2*pi,.125,seed=8);pl=plate(.15,None,False);gl=point((0,.46,.2),0,(1,.5,.18),.08);c=camera((0,-.6,.2),(0,.2,.12),48,4,(0,-.05,.06));L=16;area((-.7,-.2,.9),(0,.42,.35),.4,22,(1,.85,.68))
    def fn(f):
        y=1.1*max(1-f/L,0)**1.0*(1 if f<L else 0);b.location=(0,.44,y*y*1.0);b.rotation_euler.z=.0;sq=.05*math.exp(-max(f-L,0)/3)*math.cos((f-L)*1.1)*(f>=L);b.scale=(1+sq*.4,1+sq*.4,1-sq);j=max(f-L,0)/24
        op=ease_out(L+10,L+22,f,3);lid.rotation_euler.x=-1.95*op;gl.data.energy=14*op;u=ease_out(L+18,L+52,f,3);zz=.03+.36*u+.004*math.sin(f*.08)*u;pl.location=(0,.44,zz);ck.location=(0,.44,zz+.007);ck.rotation_euler.z=f*.010;hop=max(0,1.5*j-4.9*j*j) if j<.31 else 0;fall=ss(L+8,L+20,f)
        forks(fa,fb,.026+.10*fall+hop*.25,.133+hop-.127*fall);fa.rotation_euler=(1.2*hop*4,.30-.38*fall,-.5*fall);fb.rotation_euler=(-1.0*hop*4,.30-.38*fall,pi+.5*fall)
        sh=.018*math.exp(-abs(f-L)/4);t=ss(L,L+40,f);cam_set(c,lerp((0,-.62,.16),(-.08,-1.0,.56),t),lerp((0,0,.105),(0,.36,.27),t),0,lerp((0,-.04,.12),(0,.34,.40),ss(L+16,L+44,f)),.002+sh,f*2)
    return fn,[b,lid,pl,ck,fa,fb,c],[(gl.data,'energy'),(c.data.dof,'focus_distance')]
R={'drip':(drip,90),'duel':(duel,76),'full':(full,130)}
if __name__=='__main__':run(R,'r07',None)
