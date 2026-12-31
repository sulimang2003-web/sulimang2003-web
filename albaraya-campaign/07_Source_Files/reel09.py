from kit3 import *
def cone_top(col,R,H,parent,seed,drip=None):
    """ice-cream mountain: scooped dome with craggy skirt"""
    m=mat('ice%d'%seed,rough=.45,sss=.35,sscale=.004,ssr=(1,.7,.5),noisecol=(120,[(.35,tuple(c*.72 for c in col)),(.6,col)]),bump=(160,.9,.0016))
    def dp(p,a):
        q=1+.10*nz(p*(1/R),2.2,seed)+.05*nz(p*(1/R),6,seed+1)+.03*abs(nz((math.cos(a),math.sin(a),p.z/R*2.5),3.5,seed+2));sk=.13*max(0,1-p.z/(H*.16))*(1+.8*nz((math.cos(a)*3,math.sin(a)*3,0),2,seed));return Vector((p.x*(q+sk),p.y*(q+sk),p.z*(1+.06*nz(p*(1/R),3,seed+4))))
    r=empty('mt',parent=parent);lathe('mt',[(max(.0004,R*math.cos(t)**.62),H*math.sin(t)) for t in np.linspace(0,pi/2,56)],m,140,r,disp=dp,sharp=0)
    if drip:
        n=120;K=26;v=[]
        for i in range(K+1):
            for j in range(n):
                a=2*pi*j/n;D=.42+.30*nz((math.cos(a)*2,math.sin(a)*2,0),1.4,seed+8)+.22*max(0,math.sin(a*9+seed))**4;t=pi/2-(i/K)*D*pi/2;p=Vector((max(.0002,R*math.cos(t)**.62)*math.cos(a),max(.0002,R*math.cos(t)**.62)*math.sin(a),H*math.sin(t)));q=dp(p,a);q+=Vector((math.cos(a)*math.cos(t),math.sin(a)*math.cos(t),math.sin(t)))*(R*.028);v.append(q)
        o=mesh('sc',v,grid_faces(K+1,n),drip,True,r);o.modifiers.new('s','SOLIDIFY').thickness=R*.035
    return r
CX=.085
def city(parent=None,seed=3):
    """whole town in a 0.34 square footprint, z up to ~.30"""
    r=empty('city',parent=parent);ch=mat('choc',rough=.10,coat=.8,noisecol=(20,[(.3,(.030,.009,.003)),(.7,(.060,.020,.007))]),bump=(45,.25,.002));cr=mat('crst',rough=.75,noisecol=(110,[(.3,(.30,.15,.055)),(.7,(.52,.30,.13))]),bump=(320,.9,.0012));w=emis('wn',(1,.62,.24),9);rnd=random.Random(seed)
    box('gr',(.345,.345,.010),cr,(0,0,.005),bevel=.003,parent=r)
    n=60;v=[]
    for i in range(n+1):
        y=lerp(-.172,.135,i/n);cx=.010*math.sin(y*26)
        for j in range(9):x=(j/8-.5)*.030;v.append((cx+x,y,.0106+.0010*(1-(2*j/8-1)**2)))
    mesh('riv',v,grid_faces(n+1,9,wrap_k=False),ch,True,r)
    def win(x,y,z,s=.005,ry=0):box('w',(s*.75,.0015,s*1.3),w,(x,y,z),(0,0,ry),0,parent=r)
    def bld(kind,x,y,sc,rz=0):
        if kind=='b':b,_=burger(r,.1);b.scale=(.36*sc,)*3
        elif kind=='f':b=fries(r);b.scale=(.62*sc,)*3
        elif kind=='c':b=cup(r,.075*sc)
        elif kind=='d':b=donut(r,rnd.choice([(.055,.014,.005),(.62,.10,.16),(.70,.24,.03)]),.052,rnd.randint(1,9));b.scale=(.5*sc,)*3
        b.location=(x,y,.010);b.rotation_euler.z=rz;return b
    # burger towers: stacked storeys, lit windows and doors
    for x,y,s,fl in((-.062,-.108,.80,1),(.066,-.085,.95,1),(-.078,.030,1.12,3),(.080,.030,1.05,2),(.125,-.050,.55,2),(.110,.100,.55,2)):
        HB=.0;ZB=[]
        for k in range(fl):
            q=1-.14*k;b=bld('b',x,y,s*q,k*1.3);bpy.context.view_layer.update();h_=max((o.matrix_world@Vector(c)).z for o in b.children_recursive for c in o.bound_box)-min((o.matrix_world@Vector(c)).z for o in b.children_recursive for c in o.bound_box);b.location.z=.010+HB;ZB.append(HB);HB+=h_*.93
        R=.036*s
        for a in np.linspace(-2.6,-.5,6):
            for k in range(fl):win(x+R*.985*math.cos(a),y+R*.985*math.sin(a),.010+ZB[k]+.008*s,.0045*s,a+pi/2)
        a=-pi/2+(.5 if x<0 else -.5);box('dr',(.009*s,.003,.014*s),mat('dr9',ORANGE,.4),(x+R*math.cos(a),y+R*math.sin(a),.017),(0,0,a+pi/2),.001,parent=r)
    for x,y,s in((-.135,-.060,.85),(.132,-.012,.95),(-.140,.060,1.05)):bld('f',x,y,s,rnd.uniform(-.4,.4))
    for x,y,s in((.128,-.120,.95),(.138,.075,1.1)):bld('c',x,y,s,rnd.uniform(0,3))
    for x,y in((-.128,-.140),(.100,-.150)):bld('d',x,y,.8)
    o=bld('d',-.128,-.015,1.25);o.location=(-.128,-.015,.042);o.rotation_euler=(pi/2,0,.75)
    pz=pizza(r,.16,2);pz.scale=(.20,)*3;pz.location=(-.040,-.150,.012)
    # mountains and cake cliff with waterfall
    for x,y,R,H,c,d in((-.140,.120,.036,.120,(.86,.72,.52),ch),(.142,.135,.034,.140,(.82,.30,.36),None),(-.082,.158,.040,.200,(.50,.62,.30),ch),(.082,.160,.042,.215,(.88,.80,.70),ch)):cone_top(c,R,H,r,int(abs(x)*1000)+int(H*100),d).location=(x,y,.008)
    ck,z=cake(0,2*pi,.125,r,False,4);ck.location=(0,.140,.010);ck.scale=(.36,.30,1.25);top=.010+z*1.25;ry=lambda x:.1385*0+.0385*math.sqrt(max(0,1-(x/.0465)**2))
    # falling sheet
    fl=mat('fall',rough=.07,coat=.9,noisecol=(30,[(.3,(.035,.011,.004)),(.7,(.080,.028,.010))]));nt=fl.node_tree;mp=nt.nodes.new('ShaderNodeMapping');tc=nt.nodes.new('ShaderNodeTexCoord');no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1;mp.inputs['Scale'].default_value=(420,420,38);bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.0016;nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],no.inputs[0]);nt.links.new(no.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal']);v=[];K=50;J=36
    for i in range(K+1):
        t=i/K
        for j in range(J+1):
            u=j/J*2-1;xx=.0225*u;
            if t<.2:q=t/.2;y=.140-ry(xx)*q;z_=top+.0065*(1-q*q)+.001
            else:q=(t-.2)/.8;y=.140-ry(xx)-.013*math.sqrt(q);z_=lerp(top+.001,.011,q**1.35)
            v.append((.0215*u*(1+.12*(t>.2)*(t-.2)),y+.0010*nz((u*9,t*2,0),2),z_))
    mesh('fall',v,grid_faces(K+1,J+1,wrap_k=False),fl,True,r)
    sp=[(sphere('sp',1,ch,r,8,10),rnd.uniform(-.021,.021),rnd.uniform(0,9),rnd.uniform(.02,.09),rnd.uniform(.12,.28)) for _ in range(46)]
    for i in range(14):
        y=-.165+i*.022;cx=.010*math.sin(y*26)
        for s in(-1,1):
            if (i+s)%2:tube('lp',[(cx+s*.021,y,.010),(cx+s*.021,y,.026),(cx+s*.016,y,.029)],.0006,mat('lpm',(.02,.02,.02),.4,metal=.8),r,smooth=False);sphere('lb',.0019,emis('lb9',(1,.62,.26),34),r,8,10).location=(cx+s*.016,y,.0275)
    ds=mat('sg',(.85,.80,.72),.8,sss=.3,sscale=.002)
    for i in range(90):o=sphere('su',rnd.uniform(.0008,.0022),rnd.choice([ds,mat('s1',ORANGE,.35),mat('s2',(.75,.08,.12),.35)]) if i<3 else bpy.data.objects['su'].data.materials[0] and rnd.choice([bpy.data.materials['sg'],bpy.data.materials['s1'],bpy.data.materials['s2']]),r,6,8);o.location=(rnd.uniform(-.165,.165),rnd.uniform(-.165,.12),.011)
    def anim(f):
        mp.inputs['Location'].default_value=(0,0,f*2.0)
        for o,x,p,vx,vz in sp:
            t=((f+p)%9)/24*.45;o.location=(x*(1+t*3),.086-vx*t*2,.013+vz*t-2.2*t*t);o.scale=(.0012,)*3 if o.location.z>.010 else (1e-5,)*3
    return r,anim,[o for o,*_ in sp],[(mp.inputs['Location'],'default_value')]
def bike9(parent,k=.023):
    m,B=motorcycle();rider(m);m.parent=parent;m.scale=(k,)*3
    for n,e in(('drl',18),('beam',50)):B[n].node_tree.nodes['Emission'].inputs[1].default_value=e
    return m,B,k
def ride9(m,B,k,y):
    x=.010*math.sin(y*26);dx=.26*math.cos(y*26);m.location=(x,y,.0118);m.rotation_euler=(-.12*math.sin(y*26),0,pi/2-math.atan(dx));B['fw'].rotation_euler.y=B['rw'].rotation_euler.y=-y/(.31*k)
def sky9():
    w=bpy.context.scene.world.node_tree;N=w.nodes;tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');cr=N.new('ShaderNodeValToRGB');w.links.new(tc.outputs['Generated'],sx.inputs[0]);w.links.new(sx.outputs[2],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=0;e[0].color=(1,.44,.13,1);e[1].position=.8;e[1].color=(.10,.09,.16,1);q=e.new(.22);q.color=(.85,.32,.12,1);q=e.new(.45);q.color=(.34,.17,.16,1);bg=N['Background'];w.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.55
def fly(s):
    sky9();r,an,ob,da=city();m,B,k=bike9(r);area((-.55,-.35,.50),(0,.04,.05),.10,4.2,(1,.70,.42));area((.40,.55,.40),(0,0,.08),.25,4.0,(1,.42,.14));area((.25,-.55,.35),(0,0,.05),.35,1.5,(1,.82,.68));smoke_card((0,.33,.12),1.2,.5,(1,.50,.20),.22,3,3);c=camera((0,-.2,.05),(0,.1,.06),24,2.8,(0,0,.05));c.data.clip_start=.002;c.data.dof.aperture_fstop=70
    K=[(-4,(.004,-.200,.027),(0,-.05,.036)),(40,(-.008,-.112,.036),(.0,.06,.048)),(80,(.010,-.030,.055),(0,.12,.060)),(115,(.030,-.010,.115),(-.005,.13,.072)),(150,(.012,-.115,.205),(.0,.085,.075))]
    def path(f,i):
        a=[p for p in K if p[0]<=f][-1:] or [K[0]];j=K.index(a[0]);j=min(j,len(K)-2);t=(f-K[j][0])/(K[j+1][0]-K[j][0]);P_=[Vector(K[min(max(q,0),len(K)-1)][i]) for q in range(j-1,j+3)];return .5*((2*P_[1])+(P_[2]-P_[0])*t+(2*P_[0]-5*P_[1]+4*P_[2]-P_[3])*t*t+(3*P_[1]-P_[0]-3*P_[2]+P_[3])*t**3)
    def fn(f):
        an(f);ride9(m,B,k,min(-.158+.0025*f,.080));p=path(f,1);g=path(f,2);roll=.16*math.sin(f*.045);cam_set(c,p,g,roll,p.lerp(g,.75),.0004,f)
    return fn,ob+[m,B['fw'],B['rw'],c],da+[(c.data.dof,'focus_distance')]
def out(s):
    b,l,h=brand_box(.40);l.rotation_euler.x=-1.95;r,an,ob,da=city(b);r.location=(0,0,.175);bx=box('tray',(.35,.35,.155),mat('tr9',(.05,.03,.015),.7),(0,0,.0975),bevel=0,parent=b);m,B,k=bike9(r)
    wd=mat('wt9',rough=.35,coat=.3,noisecol=(6,[(.3,(.06,.024,.010)),(.7,(.15,.065,.027))]),bump=(22,.3,.004));box('tb',(5,3.4,.06),wd,(0,.6,-.03),bevel=.01);set_world((1,.6,.4),.05);gl=point((0,-.05,.50),.8,(1,.60,.26),.05,b);k1=area((-.8,-.9,1.4),(0,0,.35),.4,13,(1,.83,.64));area((1.0,.4,1.0),(0,0,.3),.35,20,(1,.45,.15));area((0,.1,.9),(0,0,.2),.25,1.6,(1,.75,.5));smoke_card((0,2.0,.8),5,3,(1,.42,.13),.10,6,2);rnd=random.Random(3)
    for i in range(9):sphere('bk',.05,emis('bk9',(1,.48,.16),15),None,12,16).location=((i-4)*.42+rnd.uniform(-.1,.1),2.6+rnd.uniform(-.3,.6),.55+rnd.uniform(-.2,.35))
    st=smoke_card((0,.05,.55),.50,.50,(1,.70,.42),.35,4,4)[0];c=camera((0,-.1,.3),(0,.1,.1),26,4,(0,0,.1));c.data.clip_start=.002
    def fn(f):
        an(f+40);ride9(m,B,k,.075-.0016*max(f,0) if f<140 else -.149);m.rotation_euler.z+=pi;st.location=(0,.05,.62+.0004*f);t=ease_out(0,96,f,2.4);u=ss(0,30,f);p=lerp((.01,-.105,.470),(-.34,-1.05,1.02),t);cam_set(c,p,lerp((0,.10,.265),(0,.03,.215),t),lerp(.05,0,t),lerp((0,.06,.21),(0,-.10,.36),ss(14,70,f)),.0015,f);c.data.lens=lerp(24,42,ss(4,96,f))
    return fn,ob+[m,B['fw'],B['rw'],st,c],da+[(c.data,'lens'),(c.data.dof,'focus_distance')]
R={'fly':(fly,150),'out':(out,150)}
if __name__=='__main__':run(R,'r09',None)
