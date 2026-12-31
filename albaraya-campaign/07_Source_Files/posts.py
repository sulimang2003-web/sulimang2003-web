import sys;from lib import *
def stars(n=900,r=80,seed=1):
    rnd=random.Random(seed);m=emis('star',(1,.93,.85),2.2);b=sphere('s',1,m,None,5,6);b.location=(0,0,-999)
    for i in range(n):
        v=Vector((rnd.gauss(0,1),abs(rnd.gauss(0,1))+.2,rnd.gauss(0,1))).normalized()*r;inst(b,v,scale=.028*rnd.paretovariate(2.4))
def moon():
    rnd=random.Random(8);stars();N=420;S=26;cr=[(rnd.uniform(-9,9),rnd.uniform(-1,22),rnd.uniform(.25,2.2)) for _ in range(70)]+[(1.5,1.9,.75),(-1.5,.4,.45)]
    X=np.linspace(-1,1,N);xs=np.sign(X)*np.abs(X)**1.8*S/2;Y=np.linspace(0,1,N);ys=-3+Y**1.8*S;gx,gy=np.meshgrid(xs,ys,indexing='ij');z=np.zeros_like(gx)
    for x,y,r in cr:
        if math.hypot(x,y)<r*1.3+.5:continue
        d=np.hypot(gx-x,gy-y)/r;z+=np.where(d<1,(d**2-1)*.22*r,0)*1+.10*r*np.exp(-((d-1.03)/.17)**2)
    v=[]
    for i in range(N):
        for j in range(N):
            x,y=gx[i,j],gy[i,j];zz=z[i,j]+.10*nz((x,y,0),.5,1)+.03*nz((x,y,0),2.6,2)+.008*nz((x,y,0),11,3);far=max(0,y-9);zz+=far*.10*(1+.9*nz((x,y,0),.22,6));v.append((x,y,zz*min(1,(math.hypot(x,y)/.8)**2+.12)))
    m=mat('reg',rough=.95,noisecol=(3,[(.3,(.13,.125,.12)),(.7,(.27,.26,.25))]),bump=(38,.8,.02));mesh('g',v,grid_faces(N,N,wrap_k=False),m)
    b,l,h=brand_box(.62,lid_open=.42);b.rotation_euler=(0,.03,-.42);b.location=(0,0,-.03);point((0,0,.42),42,(1,.45,.1),.08,b)
    ro=mat('rock',rough=.95,noisecol=(4,[(.3,(.1,.1,.095)),(.7,(.24,.23,.22))]),bump=(9,.8,.05))
    for i in range(110):
        a=rnd.uniform(0,6.28);q=rnd.uniform(.7,6);r=.018*rnd.paretovariate(1.3);r=min(r,.16);o=sphere('r',r,ro,None,10,14);o.data=o.data
        for vv in o.data.vertices: vv.co*=1+.35*nz(vv.co,.9/r,i)
        o.location=(q*math.cos(a),q*math.sin(a),.02+r*.2)
    e=mat('earth',rough=.45,noisecol=(.42,[(.40,(.006,.035,.13)),(.5,(.012,.06,.18)),(.54,(.07,.085,.03)),(.66,(.20,.14,.07))]),coat=.3); E=sphere('ea',3.1,e,None,64,96);E.location=(-3.9,26,9.5)
    c=mat('cl',(1,1,1),.9);t=c.node_tree;tc=t.nodes.new('ShaderNodeTexCoord');n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.6;n.inputs['Detail'].default_value=9;n.inputs['Distortion'].default_value=.8;r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.5;r.inputs[2].default_value=.72;t.links.new(tc.outputs['Object'],n.inputs[0]);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Alpha']);C=sphere('clo',3.14,c,None,64,96);C.location=E.location
    l=bpy.data.lights.new('sun','SUN');l.energy=5.4;l.angle=.006;l.color=(1,.95,.88);o=link(bpy.data.objects.new('sun',l));o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector((.9,.42,-.30)).to_track_quat('-Z','Y'); area((1.8,-2.4,1.6),(0,0,.4),1.5,26,(1,.6,.35))
    camera((.25,-3.6,.82),(.06,0,1.02),42,8,(0,-.2,.4))
def planet():
    stars(1100,80,3);R=1.0;p=empty('pl');rnd=random.Random(6);m=mat('pp',rough=.28,coat=.45,coat_rough=.15,sss=.12,sscale=.02,ssr=(1,.5,.2),noisecol=(3.2,[(.36,(.36,.022,.005)),(.45,(.58,.11,.015)),(.52,(.9,.55,.17)),(.68,(.95,.72,.36)),(.8,(.55,.24,.05))]),bump=(9,.8,.05))
    v,f=uvs(260,400);v=[Vector(q)*(1+.035*nz(q,3.2,0)+.018*nz(q,9,1)+.006*nz(q,25,2)) for q in v];mesh('pla',v,f,m,True,p)
    pp=mat('pep',rough=.22,coat=.6,sss=.1,noisecol=(11,[(.35,(.2,.012,.006)),(.6,(.42,.03,.012)),(.8,(.6,.16,.08))]),bump=(18,.4,.015));bm=mat('bas',rough=.35,coat=.3,sss=.25,ssr=(.3,1,.1),sscale=.02,noisecol=(3,[(.3,(.025,.12,.012)),(.7,(.09,.27,.03))]),bump=(5,.3,.05));ol=mat('ol',(.012,.01,.012),.1,coat=.7)
    pts=[]
    for i in range(400):
        q=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized();r=rnd.choice([.15,.17,.13]) if len(pts)<34 else rnd.choice([.05,.08])
        if all((q-a).length>r+b+.015 for a,b in pts):pts.append((q,r))
    for i,(q,r) in enumerate(pts):
        if r>.12:o=lathe('pe',[(.001,.012),(r*.7,.014),(r*.92,.03),(r,.045),(r*1.03,.03),(r*.95,-.03)],pp,64,p,disp=lambda a,_:a*(1+.05*nz(a,6,i)),sharp=0)
        elif r>.06:o=leafmesh(bm,p,.24)
        else:o=lathe('o',[(.045+.018*math.cos(z),.018*math.sin(z)+.01) for z in np.linspace(0,2*pi,13)[:-1]],ol,32,p,closed=True,sharp=0)
        o.location=q*1.012;o.rotation_mode='QUATERNION';o.rotation_quaternion=q.to_track_quat('Z','Y')@Euler((0,0,rnd.uniform(0,6))).to_quaternion()
    ring=empty('ring');ring.rotation_euler=(.30,-.34,0);ch=mat('ch',(.62,.02,.008),.08,coat=.7,sss=.3,ssr=(1,.15,.05),sscale=.02);bn=mat('bn',(.05,.017,.006),.35,coat=.4);cz=mat('cz',(.95,.6,.18),.4,sss=.3,sscale=.01);sm=mat('sm',(.86,.69,.42),.4)
    B=[sphere('c',.026,ch,ring,14,20),sphere('b',.019,bn,ring,12,16),box('z',(.034,.028,.02),cz,bevel=.004,parent=ring),sphere('s',.009,sm,ring,8,10),box('z2',(.06,.012,.012),cz,bevel=.002,parent=ring)]
    for b in B:b.scale=(0,0,0)
    for i in range(3000):
        a=rnd.uniform(0,6.28);band=rnd.random();q=rnd.uniform(1.42,1.62) if band<.45 else rnd.uniform(1.70,2.02);inst(rnd.choices(B,[2,3,3,6,2])[0],(q*math.cos(a),q*math.sin(a),rnd.gauss(0,.014)),[rnd.uniform(0,6) for _ in range(3)],rnd.uniform(.5,1.15),ring)
    b,l,h=brand_box(.34);b.location=(.80,-1.7,.92);b.rotation_euler=(.25,.18,-.5)
    area((-3.2,-3.0,3.2),(0,0,0),1.4,560,(1,.9,.76));area((3.2,2.6,.6),(0,0,0),1.2,650,(1,.4,.1),sy=4);area((-2.5,3,-1.5),(0,0,0),1,120,(.6,.7,1));area((1.4,-3.6,1.2),(.6,-1.7,.7),.5,22,(1,.85,.7))
    camera((0,-6.9,.75),(.02,0,.36),50,11,(0,-1.0,.2))
def black():
    studio_floor(rough=.08,col=(.004,.004,.004),wet=False);b,l,h=brand_box(.42,lid_open=.16);b.rotation_euler.z=0;point((0,0,.2),46,(1,.42,.08),.1,b)
    area((0,1.0,1.7),(0,0,.42),1.1,34,(1,.85,.7),sy=.05);area((-1.3,.5,.6),(0,0,.25),.05,16,(1,.5,.2),sy=1.3);area((1.3,.5,.6),(0,0,.25),.05,16,(1,.5,.2),sy=1.3);area((0,-2.6,1.9),(0,-.2,.2),1.6,9,(1,.85,.7),sy=.4)
    smoke_card((0,.7,.7),1.8,1.2,(1,.4,.1),.10,5,3); camera((0,-3.3,.50),(0,0,.50),62,8,(0,-.21,.25))
def still(name,scale,spp):
    q={'moon':moon,'planet':planet,'black':black}
    if name in q: s=reset(int(1080*scale),int(1350*scale),spp,False); q[name]()
    else:
        import reel01,reel03,reel06
        M,shot,f={'cover01':(reel01,'ride',69),'cover03':(reel03,'hero',142),'cover06':(reel06,'hero',112)}[name]
        s,fn,o,d=M.build(shot,w=int(1080*scale),h=int(1920*scale),spp=spp,blur=False);fn(f);c=bpy.context.scene.camera.data;k,sh={'cover01':(.80,.17),'cover03':(.95,.07),'cover06':(.80,.15)}[name];c.lens*=k;c.shift_y=sh
    s.cycles.adaptive_threshold=.02;s.cycles.denoising_prefilter='ACCURATE';s.cycles.denoising_quality='HIGH'
    render(P+(f'stills/p_{name}.png' if scale<1 else f'frames/hi_{name}.png'))
if __name__=='__main__': still(sys.argv[1],float(sys.argv[2]),int(sys.argv[3]))
