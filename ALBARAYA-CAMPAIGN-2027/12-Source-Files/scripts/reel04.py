from food2 import *
def heli():
    h=empty('heli');b=mat('hb',(.035,.037,.042),.3,coat=.6,metal=.4);g=mat('hg',(.01,.012,.016),.04,coat=1);o=mat('ho',ORANGE,.4);d=mat('hd',(.02,.02,.02),.5)
    loft('fu',[(-1.6,.35,.25,.28,3),(-1.0,.1,.75,.75,4),(0,.0,.95,.95,4),(1.0,-.05,.9,.85,3.4),(1.8,-.22,.6,.52,3),(2.25,-.32,.2,.18,2)],b,h,40,2);loft('gl',[(.75,.22,.80,.62,3),(1.3,.12,.76,.62,3),(1.85,-.06,.50,.42,3),(2.12,-.18,.2,.18,2.2)],g,h,40,2);limb([(-1.3,0,.40),(-3,0,.52),(-5.2,0,.75)],[.30,.20,.12],b,h);box('fin',(.7,.07,1.3),b,(-5.2,0,1.15),(0,-.35,0),.03,parent=h);box('st',(.5,1.6,.05),b,(-4.6,0,.72),bevel=.02,parent=h);box('sp',(1.8,1.96,.10),o,(-.2,0,.05),bevel=.02,parent=h)
    for s in(-1,1):
        tube('sk',[(-1.3,s*.95,-1.35),(1.2,s*.95,-1.35),(1.6,s*.95,-1.15)],.055,d,h)
        for x in(-.7,.7):tube('ss',[(x,s*.95,-1.35),(x,s*.55,-.7)],.045,d,h,smooth=False)
    tube('mast',[(0,0,.8),(0,0,1.35)],.09,d,h);r=empty('rot',(0,0,1.36),h);[box('bl',(5.6,.24,.03),d,(2.85*math.cos(a),2.85*math.sin(a),0),(0,0,a),.01,parent=r) for a in np.arange(4)*pi/2];t=empty('tr',(-5.35,.16,1.3),h);[box('tb',(.9,.02,.09),d,(0,0,0),(0,a,0),0,parent=t) for a in(0,pi/2)]
    e=emis('nl',(1,.05,.02),40);sphere('nl',.07,e,h,8,10).location=(-5.3,0,1.85);lt=spot((1.6,0,-.7),(4,0,-3),900,(1,.92,.8),30,.5);lt.parent=h;return h,r,t
def crane(x,y,H,J,rz,parent=None):
    c=empty('crane',(x,y,0));c.rotation_euler.z=rz;m=mat('cry',(.75,.30,.03),.45,metal=.2);w=.55
    def lat(a,b,n,q,up):
        a,b=Vector(a),Vector(b);d=(b-a)/n;S=[Vector((q,q,0)),Vector((-q,q,0)),Vector((-q,-q,0)),Vector((q,-q,0))] if up else [Vector((0,q,-q)),Vector((0,-q,-q)),Vector((0,0,q))]
        for s in S:tube('l',[a+s,b+s],.05,m,c,smooth=False,res=1)
        for i in range(n):
            for k in range(len(S)):tube('l',[a+d*i+S[k],a+d*(i+1)+S[(k+1)%len(S)]],.025,m,c,smooth=False,res=1)
    lat((0,0,0),(0,0,H),int(H/1.4),w,True);lat((-5,0,H+.4),(J,0,H+.4),int((J+5)/1.4),.45,False);box('cw',(1.6,1.2,1.4),mat('cwt',(.25,.24,.22),.8),(-4.4,0,H-.2),parent=c);box('cab',(1.2,1.0,1.4),mat('cab',(.02,.02,.022),.15,coat=.8),(.9,.9,H-.5),bevel=.06,parent=c);return c
def sky(night=False):
    w=bpy.context.scene.world.node_tree;N=w.nodes;tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');cr=N.new('ShaderNodeValToRGB');w.links.new(tc.outputs['Generated'],sx.inputs[0]);w.links.new(sx.outputs[2],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=0;e[0].color=(1.0,.36,.085,1);e[1].position=.75;e[1].color=(.045,.075,.18,1);q=e.new(.16);q.color=(.80,.27,.10,1);q=e.new(.36);q.color=(.26,.17,.22,1);bg=N['Background'];w.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.75
def sun(d,e=3.2,col=(1,.60,.30),a=.02):
    l=bpy.data.lights.new('sun','SUN');l.energy=e;l.angle=a;l.color=col;o=link(bpy.data.objects.new('sun',l));o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector(d).to_track_quat('-Z','Y')
def city():
    street();sky();sun((-.55,-.62,-.42),3.6);S=wrapped();S.location=(0,19,0);S.scale=(17,)*3;car((-1.95,5.2,0),-pi/2+.04);car((2.0,8.6,0),pi/2-.05,(.10,.02,.015));car((-1.8,11.0,0),-pi/2,(.12,.10,.07));C=[crane(-9.5,25,25,13,-.55),crane(10.5,17,22,12,pi-.1)]
    H=[heli(),heli()];cb=mat('cable',(.05,.05,.05),.4,metal=.8);return S,H,C,cb
def cables(cb,n):
    L=[]
    for i in range(n):o=lathe('cbl',[(.035,0),(.035,1)],cb,8,None);o.rotation_mode='QUATERNION';L.append(o)
    return L
def span(o,a,b):a,b=Vector(a),Vector(b);d=b-a;o.location=a;o.rotation_quaternion=d.to_track_quat('Z','Y');o.scale=(1,1,d.length)
def fly(H,f,zz=0,o=0):
    P_=[(-3.9+.25*math.sin(f*.05),17.4+.3*math.cos(f*.04),25.2+zz+.18*math.sin(f*.07)),(4.1+.25*math.sin(f*.045+2),20.6+.3*math.cos(f*.05),26.8+zz+.18*math.sin(f*.06+1))]
    for (h,r,t),p,a in zip(H,P_,(-.5,2.4)):h.location=p;h.rotation_euler=(.03*math.sin(f*.09),.05+.02*math.sin(f*.07),a);r.rotation_euler.z=f*1.35;t.rotation_euler.y=f*2.1
    return P_
def giant(s):
    S,H,C,cb=city();L=cables(cb,4);rnd=random.Random(1);c=camera((0,-3,1.2),(0,19,9),24,None)
    def fn(f):
        Q=fly(H,f);t=ss(-6,96,f)
        for i,(p,an) in enumerate(zip((Q[0],Q[0],Q[1],Q[1]),((-2.3,17.6),(-1.4,21),(1.6,17.4),(2.4,20.5)))):span(L[i],(an[0],an[1],11.4),(p[0],p[1],p[2]-1.0))
        cam_set(c,(lerp(-1.1,.6,t),lerp(-5.5,-2.0,t),lerp(1.0,2.3,t)),(0,19,lerp(7.2,12.6,t)),.015*math.sin(f*.04),None,.03,f*2)
    return fn,[c]+L+[x for h in H for x in h],[]
def lift(s):
    S,H,C,cb=city();L=cables(cb,4);mt=bpy.data.materials['meat'];rnd=random.Random(3);D=[(inst(bpy.data.objects['m'],(0,0,-9),scale=1),rnd.uniform(0,6.28),rnd.uniform(1.8,3.3),rnd.uniform(0,70),rnd.uniform(4,9)) for _ in range(46)];dm=[smoke_card((x,16.4-abs(x)*.2,1.1),7,3.4,(1,.55,.28),0,i+3,2) for i,x in enumerate((-2,1.6))];mul=[[n for n in q.data.materials[0].node_tree.nodes if n.type=='MATH' and not n.inputs[1].is_linked][0].inputs[1] for q,_ in dm];c=camera((0,-3,1.2),(0,19,9),30,None)
    def fn(f):
        up=1.5*ss(14,50,f)*(1-ss(58,64,f)**2);S.location.z=up+.05*math.sin(f*2.2)*(10<f<56);S.rotation_euler=(.022*math.sin(f*.16)*(up>0),.03*math.sin(f*.13)*(up>0),0);str_=.6*math.sin(min(f/18,1)*pi/2)-1.6*ss(14,56,f)*(f<58);Q=fly(H,f,str_*(-.6)+(1.6*ss(58,70,f)))
        for i,(p,an) in enumerate(zip((Q[0],Q[0],Q[1],Q[1]),((-2.3,17.6),(-1.4,21),(1.6,17.4),(2.4,20.5)))):
            a=(an[0],an[1],11.4+up)
            if f>=58:a=(p[0]+(an[0]-p[0])*.3,p[1]+(an[1]-p[1])*.3+.8*math.sin(f*.5+i),p[2]-7+1.2*math.sin(f*.4+i))
            span(L[i],a,(p[0],p[1],p[2]-1.0))
        for o,a,r,t0,v in D:
            t=((f-t0)%70)/24;z=17-3*t-4.9*t*t;o.location=(r*math.cos(a),19+r*math.sin(a),z) if f>8 and z>.1 else (0,0,-9);o.rotation_euler=(f*.2+a,f*.15,a);o.scale=(17*.045,17*.022,17*.010)
        for m in mul:m.default_value=.75*ss(62,66,f)*(1-ss(68,96,f))+.12
        sh=.22*math.exp(-abs(f-64)/5);t=f/86;cam_set(c,(lerp(2.0,1.2,t),lerp(-3.8,-2.2,t),lerp(6.4,4.4,t)),(0,19,lerp(8.2,9.6,t)),0,None,.03+sh,f*2.5)
    return fn,[S,c]+L+[x for h in H for x in h]+[d[0] for d in D],[(m,'default_value') for m in mul]
def match(s):
    street();sky();sun((-.55,-.62,-.42),3.0);r,B=motorcycle();rider(r);r.location=(0,3.0,0);r.rotation_euler.z=pi/2-.42;B['lid'].rotation_euler.x=-1.95;S=wrapped(B['box']);S.scale=(.44,)*3;S.location=(0,-.05,.20);ns=B['drl'].node_tree.nodes['Emission'].inputs[1];ns.default_value=10;car((-1.95,12,0),-pi/2);area((-1.4,-.6,2.2),(0,2.4,1.1),.8,55,(1,.80,.58));bpy.context.view_layer.update();T=B['box'].matrix_world@Vector((0,-.05,.52));c=camera((0,-3,1.2),T,50,4,T);d0=Vector((.30,-1,.06)).normalized()
    def fn(f):
        t=ss(10,62,f);dist=lerp(.80,4.3,t);d=lerp(d0,Vector((.70,-.80,.10)).normalized(),t).normalized();p=T+d*dist;p.z=max(p.z,.5);cam_set(c,p,lerp(T+Vector((0,0,-.02)),Vector((-.02,3.0,.98)),t),0,T,.006,f)
    return fn,[c],[(c.data.dof,'focus_distance')]
R={'giant':(giant,92),'lift':(lift,86),'match':(match,122)}
if __name__=='__main__':run(R,'r04',None)
