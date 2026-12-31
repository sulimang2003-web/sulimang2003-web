from kit3 import *
def road_x(y):return .042*math.sin(y*21+.6)*ss(-.165,-.10,y)
def hz(x,y):
    q=ss(-.10,.17,y);b=.006+.062*q+.050*math.exp(-((x+.055)**2+(y-.125)**2)/.0060)+.034*math.exp(-((x-.095)**2+(y-.140)**2)/.0040);d=abs(x-road_x(y));return b+.006*nz((x,y,0),22)*q-(.0)*max(0,1-d/.02)
def town(parent):
    r=empty('town',parent=parent);so=mat('soil',rough=.95,noisecol=(70,[(.3,(.20,.13,.075)),(.7,(.36,.26,.16))]),bump=(300,.8,.001));LS=[mat('ls%d'%i,rough=.85,noisecol=(60,[(.3,tuple(c*.65 for c in q)),(.7,q)]),bump=(420,.5,.0004)) for i,q in enumerate([(.62,.50,.36),(.52,.42,.31),(.70,.60,.46),(.46,.37,.28)])];rd=mat('rd14',(.028,.027,.027),.55,bump=(300,.4,.0003));gn=mat('cyp',rough=.8,noisecol=(200,[(.3,(.012,.035,.010)),(.7,(.035,.075,.022))]),bump=(500,.9,.001));rnd=random.Random(11)
    n=110;v=[(lerp(-.172,.172,i/n),lerp(-.172,.172,j/n),hz(lerp(-.172,.172,i/n),lerp(-.172,.172,j/n))) for i in range(n+1) for j in range(n+1)];mesh('ter',v,grid_faces(n+1,n+1,wrap_k=False),so,True,r)
    v=[];m=140
    for i in range(m+1):
        y=lerp(-.174,.150,i/m);x=road_x(y);dx=(road_x(y+.002)-road_x(y-.002))/.004;nn=Vector((1,-dx,0)).normalized()
        for k in range(7):p=Vector((x,y,0))+nn*((k/6-.5)*.0135);v.append((p.x,p.y,max(hz(p.x,p.y),hz(x,y))+.0008))
    mesh('rd',v,grid_faces(m+1,7,wrap_k=False),rd,True,r)
    W=[];BX={i:[[],[]] for i in range(4)}
    def cube(D,c,s,a):
        V,F=D;b=len(V);ca,sa=math.cos(a),math.sin(a)
        for z in(-1,1):
            for x,y in((-1,-1),(1,-1),(1,1),(-1,1)):q=(x*s[0]/2,y*s[1]/2);V.append((c[0]+q[0]*ca-q[1]*sa,c[1]+q[0]*sa+q[1]*ca,c[2]+z*s[2]/2))
        F+=[(b+3,b+2,b+1,b),(b+4,b+5,b+6,b+7)]+[(b+i,b+(i+1)%4,b+4+(i+1)%4,b+4+i) for i in range(4)]
    DK=[[],[]];WT=[[],[]];WN=[[[],[]] for _ in range(3)];OC=[]
    def house(x,y,w,d,h,a):
        z=min(hz(x+i*w/2,y+j*d/2) for i in(-1,1) for j in(-1,1));top=max(hz(x+i*w/2,y+j*d/2) for i in(-1,1) for j in(-1,1))+h;i=rnd.randrange(4);cube(BX[i],(x,y,(z+top)/2-.002),(w,d,top-z+.004),a);cube(BX[i],(x,y,top+.0006),(w*1.06,d*1.06,.0012),a);ca,sa=math.cos(a),math.sin(a);L=lambda u,v_,zz:(x+u*ca-v_*sa,y+u*sa+v_*ca,zz)
        fl=max(1,int(h/.0062))
        for f in range(fl):
            for side,(ax,wd_,dp) in enumerate(((0,w,d),(1,d,w))):
                for sg in((-1,) if side==0 else(-1,1)):
                    k=max(2,int(wd_/.0052))
                    for q in range(k):
                        u=(q+.5)/k*wd_-wd_/2;zz=top-.0042-f*.0062;D=rnd.choice(WN) if rnd.random()<.55 else DK
                        c=L(u,sg*dp/2,zz) if side==0 else L(sg*dp/2,u,zz);cube(D,c,(.0019,.0005,.0028) if side==0 else (.0005,.0019,.0028),a)
        if rnd.random()<.6:c=L(rnd.uniform(-.3,.3)*w,rnd.uniform(-.3,.3)*d,top+.0032);cube(WT,c,(.0032,.0032,.0040),a)
        if rnd.random()<.35:c=L(0,-d*.05,top+.0035);cube(BX[i],c,(w*.55,d*.5,.006),a)
    P0=(-.055,.118);t=0
    while len(OC)<175 and t<9000:
        t+=1;x,y=rnd.uniform(-.160,.160),rnd.uniform(-.158,.162);w,d=rnd.uniform(.013,.021),rnd.uniform(.012,.018);R=max(w,d)*.62
        if abs(x-road_x(y))<.0075+R*.92 or math.hypot(x-P0[0],y-P0[1])<.030 or any(math.hypot(x-a,y-b)<(R+c)*.88 for a,b,c in OC):continue
        OC.append((x,y,R));house(x,y,w,d,rnd.uniform(.009,.024),rnd.uniform(-.25,.25))
    for i,D in BX.items():
        o=mesh('hs',D[0],D[1],LS[i],False,r);b=o.modifiers.new('b','BEVEL');b.width=.00025;b.segments=1
    mesh('dk',*DK,mat('dw',(.02,.022,.026),.15,coat=.5),False,r);mesh('wt',*WT,mat('tank',(.55,.10,.02),.5),False,r)
    for i,(c,s_) in enumerate((((1,.55,.2),7),((1,.68,.36),5),((1,.42,.12),8))):mesh('wn',*WN[i],emis('wn14%d'%i,c,s_),False,r)
    # mosque
    q=empty('msq',(P0[0],P0[1],hz(*P0)-.002),r);st=LS[2];dm=mat('dome',(.10,.22,.17),.35,coat=.4,bump=(90,.2,.001));gd=mat('gld',(.85,.52,.14),.25,metal=1);box('mb',(.036,.030,.017),st,(0,0,.0085),bevel=.0005,parent=q);lathe('mdr',[(.012,.017),(.012,.0225),(.0125,.0225)],st,32,q);lathe('md',[(max(1e-4,.0128*math.cos(a)),.0225+.0125*math.sin(a)) for a in np.linspace(0,pi/2,18)],dm,48,q);tube('fn',[(0,0,.035),(0,0,.040)],.0005,gd,q,smooth=False)
    for sx in(1,):
        mn=empty('mn',(sx*.022,-.010,0),q);lathe('mi',[(.0040,0),(.0036,.034),(.0036,.036),(.0060,.0375),(.0060,.0400),(.0033,.0400),(.0030,.056),(.0030,.0565),(.0048,.0575),(.0048,.0592),(.0026,.0592),(.0024,.0665),(.0031,.0668),(.0001,.0765)],st,20,mn);tube('fn',[(0,0,.0765),(0,0,.0805)],.0004,gd,mn,smooth=False);lathe('ml',[(.0061,.0381),(.0064,.0381),(.0064,.0389),(.0061,.0389)],emis('ml',(.25,1,.45),9),20,mn,closed=True)
    for x in(-.012,0,.012):box('mw',(.005,.0006,.009),emis('wn140',(1,.55,.2),7),(x,-.0152,.0085),bevel=0,parent=q)
    cp=lathe('cy',[(.0002,.0),(.0022,.002),(.0027,.006),(.0021,.012),(.0002,.0185)],gn,12,None);cp.location=(0,0,-50)
    k=0
    while k<70:
        x,y=rnd.uniform(-.165,.165),rnd.uniform(-.16,.165)
        if abs(x-road_x(y))<.011 or any(math.hypot(x-a,y-b)<c*.85 for a,b,c in OC) or math.hypot(x-P0[0],y-P0[1])<.026:continue
        s_=rnd.uniform(.7,1.25);inst(cp,(x,y,hz(x,y)-.0005),(0,0,rnd.uniform(0,6)),s_,r);k+=1
    le=emis('le14',(1,.60,.24),30);lp=sphere('lb',.0009,le,None,6,8);lp.location=(0,0,-50);pm=mat('pm14',(.03,.03,.03),.5)
    for i in range(24):
        y=-.165+i*.0133;x=road_x(y)+(.0088 if i%2 else -.0088);z=hz(x,y);tube('pl',[(x,y,z),(x,y,z+.0118)],.0003,pm,r,smooth=False);inst(lp,(x,y,z+.0125),(0,0,0),1,r)
    return r
RIM=.0
def table14(night=False):
    set_world((1,.62,.42),.05);wd=mat('wt14',rough=.32,coat=.35,noisecol=(6,[(.3,(.05,.020,.009)),(.7,(.13,.055,.023))]),bump=(22,.3,.004));box('tb',(3.6,2.82,.06),wd,(0,-.01,-.03),bevel=.012);b,l,h=brand_box(.40);T=town(b);T.location=(0,0,h-.012);box('und',(.345,.345,.02),bpy.data.materials['soil'],(0,0,h-.014),bevel=0,parent=b)
    area((-.9,-.7,1.3),(0,0,.35),.35,15,(1,.80,.58));area((.95,.55,.85),(0,0,.36),.25,26,(1,.45,.15));area((0,1.0,1.2),(0,0,.3),.5,8,(1,.60,.32));smoke_card((0,1.9,.8),5,3,(1,.42,.13),.12,6,2);rnd=random.Random(3)
    for i in range(9):sphere('bk',.05,emis('bk14',(1,.48,.16),14),None,12,16).location=((i-4)*.42+rnd.uniform(-.1,.1),2.6+rnd.uniform(-.3,.6),.55+rnd.uniform(-.2,.35))
    # orange ribbon road from the rim down to the table
    F0=-.40/2-.004;P_=[Vector(q) for q in((0,F0+.03,h+.0045),(0,F0-.01,h+.004),(0,F0-.05,h-.020),(.0,F0-.12,h*.60),(.0,F0-.20,h*.22),(.0,F0-.29,.012),(.0,F0-.38,.0025),(.0,F0-.8,.0025),(.0,F0-1.2,.0025))];CV=[]
    for i in range(len(P_)-1):
        a,b_,c,d=P_[max(i-1,0)],P_[i],P_[i+1],P_[min(i+2,len(P_)-1)]
        for k in range(14):t=k/14;CV.append(.5*((2*b_)+(c-a)*t+(2*a-5*b_+4*c-d)*t*t+(3*b_-a-3*c+d)*t**3))
    og=mat('rib',ORANGE,.42,coat=.25);wl=mat('ribl',(.85,.82,.78),.5);SEG=[]
    for i in range(len(CV)-1):
        a,c=CV[i],CV[i+1];d=c-a;e=empty('sg',a);e.rotation_mode='QUATERNION';e.rotation_quaternion=d.to_track_quat('-Y','Z');L=d.length;box('rb',(.034,L*1.08,.0016),og,(0,-L/2,0),bevel=0,parent=e)
        if i%4<2:box('rl',(.0014,L,.0004),wl,(0,-L/2,.0010),bevel=0,parent=e)
        SEG.append(e)
    b['town']=T.name;return b,l,h,CV,SEG
def path(CV,h):
    """polyline of the ride: road inside town then ribbon"""
    A=[Vector((road_x(y),y,h-.012+hz(road_x(y),y)+.0012)) for y in np.linspace(.115,-.168,90)];return A+[Vector((0,-.176,h+.0035))]+[p+Vector((0,0,.0016)) for p in CV[6:]]
def along(PT,s):
    for a,b in zip(PT[:-1],PT[1:]):
        L=(b-a).length
        if s<=L:return a+(b-a)*(s/L),(b-a).normalized()
        s-=L
    return PT[-1],(PT[-1]-PT[-2]).normalized()
def bike14(k):
    m,B=motorcycle();rider(m);m.scale=(k,)*3
    for n,e in(('drl',16),('beam',50)):B[n].node_tree.nodes['Emission'].inputs[1].default_value=e
    return m,B
def put(m,B,k,PT,s):
    p,d=along(PT,s);p2,d2=along(PT,s+.012);d=(d+d2).normalized();m.location=p;m.rotation_mode='QUATERNION';x=d;y=Vector((0,0,1)).cross(x).normalized();z=x.cross(y);m.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion();B['fw'].rotation_euler.y=B['rw'].rotation_euler.y=s/(.31*k)
def tbl(s):
    b,l,h,CV,SEG=table14();PT=path(CV,h);k=.0125;m,B=bike14(k);gm=mat('gk',(.013,.013,.014),.6,bump=(300,.4,.001));sl=mat('sl5',(.012,.012,.013),.6,bump=(35,.6,.012));G=[]
    for sx in(-1,1):
        e=empty('hnd',(sx*.245,0,.17));glove(gm,e,(0,-.05,0),(0,pi/2 if sx>0 else -pi/2,pi/2 if sx<0 else pi/2),1.15,.30);limb([(0,-.09,0),(sx*.03,-.24,.03),(sx*.10,-.55,.14)],[.042,.055,.068],sl,e,wr=.006);G.append((e,sx))
    gl=point((0,0,h+.16),0,(1,.62,.28),.05,b);c=camera((0,-1,.6),(0,0,.3),42,4,(0,-.15,.36));c.data.clip_start=.004
    TW=bpy.data.objects[b['town']]
    def fn(f):
        q=ease_out(-6,12,f,3);z=.16*(1-q);bz=.004*math.exp(-max(f-12,0)/2.5)*abs(math.cos((f-12)*1.2))*(f>=12);b.location=(0,-.25*(1-q)*0,z+bz)
        for e,sx in G:o=ss(18,34,f);e.location=(sx*(.245+.30*o),-.40*o,.17+z+.02*o)
        l.rotation_euler.x=-1.95*ease_out(26,52,f,3);gl.data.energy=1.7*ss(26,46,f);n=len(SEG);u=ss(62,96,f)*n
        for i,e in enumerate(SEG):e.scale=(min(max(u-i,0),1)**.5*1+1e-5,)*3
        put(m,B,k,PT,.0042*max(f-52,0)+.004);TW.location.z=h-.012-.17*(1-ease_out(30,58,f,2.6));m.scale=(k if f>58 else 1e-5,)*3;t=ss(28,88,f);t2=ss(92,148,f);p=lerp(lerp((-.30,-1.25,.78),(-.10,-.42,.565),t),(-.17,-.66,.33),t2);bk=m.location.copy();g=lerp((0,0,.30),lerp((0,.03,h+.02),bk,ss(72,96,f)*.85),t);cam_set(c,p,g,0,lerp((0,-.18,.38),bk,ss(56,80,f)),.002+.01*math.exp(-abs(f-12)/2),f);c.data.lens=lerp(40,56,t)
    return fn,[b,l,TW,m,B['fw'],B['rw'],c]+[g[0] for g in G]+SEG,[(gl.data,'energy'),(c.data,'lens'),(c.data.dof,'focus_distance')]
def runs(s):
    b,l,h,CV,SEG=table14();l.rotation_euler.x=-1.95;PT=path(CV,h);k=.0125;m,B=bike14(k);point((0,0,h+.16),1.7,(1,.62,.28),.05,b);LN=sum((q-p).length for p,q in zip(PT[:-1],PT[1:]));s0=LN-.66;c=camera((0,-1.5,.03),(0,0,.1),40,14,(0,-1,.02));c.data.clip_start=.002
    def fn(f):
        s_=s0+.0140*f;E=LN-.06
        if s_<E:put(m,B,k,PT,s_)
        else:
            t=(s_-E)/.23;put(m,B,k,PT,E);m.location=PT[-1]+Vector((0,-.36*t,.105*t-.06*t*t));m.rotation_quaternion=m.rotation_quaternion@Matrix.Rotation(-.35*t,3,'Y').to_quaternion()
        bk=m.location;cam_set(c,(lerp(.055,.030,ss(0,44,f)),-1.50,lerp(.030,.050,ss(20,50,f))),bk+Vector((0,.02,.012)),0,bk+Vector((0,-.01,.008)),.0008,f)
    return fn,[m,B['fw'],B['rw'],c],[(c.data.dof,'focus_distance')]
def house(s):
    set_world((.10,.14,.26),.06);dm=mat('dm',(1,1,1),0,trans=1,ior=1.33);fn0,ob,da=reel01.door(s,dm);bg_,e,e2,e3,pv,cam=ob[:6];dv=ob[6:];X=60;r,B=motorcycle();rd_=rider(r);S=lambda m,v:setattr(m.node_tree.nodes['Emission'].inputs[1],'default_value',v);S(B['drl'],16);S(B['beam'],55);hs=spot((.62,0,.87),(8,0,.2),700,(1,.86,.66),46,.6,.05);hs.parent=r;hs.rotation_mode='QUATERNION';area((X-1.6,-4.0,2.4),(X,-1,.8),.8,60,(1,.80,.58));area((X+3.5,-1.5,2.2),(X,-1,.9),.6,130,(1,.48,.16));smk=smoke_card((X,-1.15,.22),2.2,.7,(1,.70,.45),0,3,3)[0];mu=[n for n in smk.data.materials[0].node_tree.nodes if n.type=='MATH' and not n.inputs[1].is_linked][0].inputs[1];LD=11;kn=point((X,-.9,.4),0,(1,.6,.3),.1)
    def fn(f):
        fn0(60)
        for x in(e,e2,e3):x.location=(0,0,-60)
        for o in dv:o.location.z-=50
        bg_.location=(X,0,-50);t=min(f/LD,1);xx=lerp(-3.4,-1.35,t) if f<LD else lerp(-1.35,.12,ease_out(LD,LD+30,f,2.6));z=1.25*(1-t)**1.0*(1+.9*t) if f<LD else 0;d=f-LD;sq=.055*math.exp(-max(d,0)/4)*math.cos(d*.75)*(d>=0);yw=.42*ss(LD+4,LD+24,f);r.location=(X+xx,-1.25,z-sq*.6);r.rotation_euler=(-.10*math.sin(pi*min(max(d/26,0),1)),lerp(-.30,.0,t)+sq*.8,-yw);w=-(xx)/.31;B['fw'].rotation_euler.y=-w;B['rw'].rotation_euler.y=-w-.6*max(0,1-abs(d-8)/12);mu.default_value=.85*ss(LD-1,LD+3,f)*(1-ss(LD+6,LD+34,f));smk.location=(X+xx-.2,-1.05,.24+.004*max(d,0));pv.rotation_euler.z=1.45*ss(46,76,f);B['lid'].rotation_euler.x=-1.0*0
        g=ss(0,64,f);cam_set(cam,(X+lerp(-.2,.30,g),lerp(-5.2,-6.1,g),lerp(.45,.98,g)),(X+lerp(-1.35,.02,ss(2,42,f)),-.8,lerp(1.05,1.14,g)),0,(X+xx+.1,-1.35,.9),.006+.06*math.exp(-max(d,0)/4)*(d>=0),f*2)
    ob2=[x for x in ob];return fn,ob2+[r,B['fw'],B['rw'],smk],[(mu,'default_value')]+da
R={'table':(tbl,150),'run':(runs,58),'house':(house,108)}
if __name__=='__main__':run(R,'r14',None)
