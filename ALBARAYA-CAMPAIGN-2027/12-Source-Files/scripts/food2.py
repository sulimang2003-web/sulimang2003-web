from kit2 import *
def sector(name,R,z0,z1,a0,a1,m,parent,r0=0,n=64,amp=.0,f=30,seed=0,nz_=10,bev=.0):
    """closed cake sector: cut faces included"""
    v=[];k=nz_;full=abs(a1-a0)>6.28;W=n+1
    for i in range(k+1):
        z=lerp(z0,z1,i/k);q=min(i,k-i)/k;e=bev*max(0,1-q*k/1.5)
        for j in range(W):
            a=lerp(a0,a1,j/n);d=amp*nz((math.cos(a),math.sin(a),z*8),f*.05+3,seed)+amp*.6*nz((R*math.cos(a),R*math.sin(a),z),f*4,seed+1);v.append(((R-e+d)*math.cos(a),(R-e+d)*math.sin(a),z))
    F=grid_faces(k+1,W,wrap_k=False);N=len(v);M=14
    if not full:
        for a in(a0,a1):
            b=len(v)
            for i in range(k+1):
                for j in range(M+1):
                    r=(R-bev*(i in(0,k)))*j/M;p=Vector((r*math.cos(a),r*math.sin(a),lerp(z0,z1,i/k)));nn=Vector((-math.sin(a),math.cos(a),0));p+=nn*amp*1.2*nz(p,f*5,seed+5)*(0<j<M);v.append(p)
            F+=grid_faces(k+1,M+1,wrap_k=False)
    for z in(z0,z1):
        b=len(v);v.append((0,0,z));i=0 if z==z0 else k
        for j in range(W):v.append(v[i*W+j])
        F+=[(b,b+1+j,b+2+j) for j in range(n)]
    # cut-face grids were appended after the wall; rebase their indices
    G=[];c=0
    wall=len(grid_faces(k+1,W,wrap_k=False));G=F[:wall];base=N;rest=F[wall:];g1=len(grid_faces(k+1,M+1,wrap_k=False))
    if not full:
        G+=[tuple(x+base for x in q) for q in rest[:g1]];base+=(k+1)*(M+1);G+=[tuple(x+base for x in q) for q in rest[g1:2*g1]];rest=rest[2*g1:]
    G+=rest;o=mesh(name,v,G,m,True,parent);auto_smooth(o,38);return o
def cake(a0=0,a1=2*pi,R=.12,parent=None,deco=True,seed=1):
    r=empty('cake',parent=parent);sp=mat('spg',rough=.9,sss=.15,sscale=.006,ssr=(1,.4,.2),noisecol=(90,[(.3,(.030,.010,.004)),(.7,(.105,.040,.014))]),bump=(260,1,.0025));cr=mat('crm',(.80,.62,.42),.35,sss=.5,sscale=.01,ssr=(1,.8,.6),bump=(60,.3,.001));gn=mat('gan',rough=.07,coat=.9,coat_rough=.03,noisecol=(4,[(.3,(.018,.005,.002)),(.7,(.032,.010,.004))]),bump=(12,.12,.004))
    z=.004;H=[('s',.024),('c',.007),('s',.024),('g',.004),('s',.024),('c',.006)];e=.0 if a1-a0>6 else .0015/R
    for i,(t,h) in enumerate(H):sector('l%d'%i,R*(.975 if t=='s' else .985),z,z+h,a0+e,a1-e,{'s':sp,'c':cr,'g':gn}[t],r,amp=.0016 if t=='s' else .0008,f=22,seed=seed+i,nz_=8);z+=h
    # poured ganache: top disc + outer curtain with drips
    n=160;v=[];K=22;full=a1-a0>6
    prof=[]
    for j in range(n+1):
        a=lerp(a0,a1,j/n);dr=.020+.030*max(0,nz((math.cos(a)*5,math.sin(a)*5,0),1.5,seed+9)*1.6+.15)+.022*max(0,math.sin(a*17+3*nz((math.cos(a),math.sin(a),0),1,seed)))**5;prof.append((a,min(dr,z*.92)))
    v0=[]
    for i in range(K+1):
        for a,dr in prof:
            u=i/K
            if u<.35:q=u/.35;rr=(R*1.012-.007)*q;zz=z+.0065+.0010*nz((rr*math.cos(a),rr*math.sin(a),0),30,seed)
            elif u<.55:q=(u-.35)/.2*pi/2;rr=R*1.012-.007+.007*math.sin(q);zz=z-.0005+.007*math.cos(q)
            else:q=(u-.55)/.45;rr=R*1.012+.0022*math.sin(q*pi*.95)*q-.003*(q>.96);zz=z-.0005-dr*q
            v.append((rr*math.cos(a),rr*math.sin(a),zz));z1=zz if u<.55 else z-.0005-(.003+.12*dr)*(u-.55)/.45;v0.append((rr*math.cos(a),rr*math.sin(a),z1))
    o=mesh('pour',v,grid_faces(K+1,n+1,wrap_k=False),gn,True,r);o.shape_key_add(name='b');sk=o.shape_key_add(name='dry');[setattr(sk.data[i],'co',q) for i,q in enumerate(v0)];sk.value=0;r['pour']=o.name;o.modifiers.new('s','SOLIDIFY').thickness=.0025
    if deco:
        gl=mat('gold',(.85,.52,.14),.22,metal=1,bump=(120,.8,.004));ch=mat('chy',(.38,.006,.006),.06,coat=1,sss=.2,ssr=(1,.1,.05),sscale=.01);st=mat('stm',(.09,.13,.03),.5);rnd=random.Random(seed);N=8 if full else 1
        for i in range(N):
            a=a0+(a1-a0)*(i+.5)/N;p=Vector((R*.72*math.cos(a),R*.72*math.sin(a),z+.007))
            for t in range(5):
                q=(4-t)/4;lathe('sw',[(.001,0),(.013*(q*.8+.2),0),(.0155*(q*.8+.2),.004),(.012*(q*.8+.2),.008),(.001,.009)],cr,40,r,disp=lambda p_,b:Vector((p_.x*(1+.12*math.cos(7*b+t)),p_.y*(1+.12*math.cos(7*b+t)),p_.z)),sharp=0).location=p+Vector((0,0,t*.0042))
            c=sphere('chr',.0125,ch,r,24,32);c.location=p+Vector((0,0,.030));tube('st',[p+Vector((0,0,.040)),p+Vector((.004,.002,.056)),p+Vector((.013,.004,.069))],.0008,st,r)
            for k in range(3):b=box('gf',(.006,.005,.0002),gl,p+Vector((rnd.uniform(-.02,.02),rnd.uniform(-.02,.02),.004)),(rnd.uniform(-.6,.6),rnd.uniform(-.6,.6),rnd.uniform(0,6)),0,parent=r)
    return r,z
def fork(parent=None,L=.19):
    """tines toward +x, tip at origin"""
    f=empty('fork',parent=parent);m=mat('ag',(.78,.77,.75),.10,metal=1,bump=(500,.05,.0002))
    for y in(-.0084,-.0028,.0028,.0084):limb([(0,y,0),(-.016,y,-.0012),(-.034,y,-.003),(-.048,y*.92,-.003)],[.0004,.0013,.0016,.0018],m,f,n=30,k=12,flat=.8)
    v=[];S=[(-.046,.0106,.0009),(-.054,.0112,.0011),(-.064,.0100,.0012),(-.074,.0060,.0015),(-.088,.0030,.0019),(-.11,.0026,.0020),(-.14,.0034,.0018),(-.17,.0055,.0016),(-.19,.0070,.0014),(-.199,.0052,.0012),(-.202,.001,.0008)];K=24
    for x,w,t in S:
        zc=-.003-.010*math.sin(min(max((-x-.046)/.05,0),1)*pi)+.012*ss(.09,.2,-x)
        for j in range(K):a=2*pi*j/K;v.append((x,w*math.cos(a),zc+t*math.sin(a)))
    mesh('hn',v,grid_faces(len(S),K),m,True,f,2);return f
def plate(R=.13,parent=None,dark=True):
    return lathe('plt',[(.001,.0),(R*.5,.0),(R*.55,.003),(R*.62,.0035),(R*.98,.016),(R,.0185),(R*.985,.0205),(R*.62,.008),(R*.56,.0065),(.001,.0062)],mat('por',(.012,.012,.013) if dark else (.75,.73,.70),.12,coat=.8),128,parent,sharp=0)
def wrapped(parent=None):
    """shawarma wrap, unit height ~1, radius ~.16; standing on z=0"""
    r=empty('shw',parent=parent);br=mat('sbr',rough=.62,sss=.15,sscale=.02,noisecol=(9,[(.32,(.13,.045,.012)),(.45,(.52,.27,.10)),(.6,(.74,.50,.25)),(.78,(.80,.60,.35))]),bump=(70,.9,.006));pp=mat('ppr',(.74,.70,.64),.55,sheen=.1,bump=(9,.35,.02));mt=mat('meat',rough=.34,coat=.35,noisecol=(26,[(.3,(.075,.022,.008)),(.55,(.23,.080,.026)),(.75,(.42,.19,.07))]),bump=(60,.8,.008));pk=mat('pick',rough=.2,coat=.5,sss=.2,ssr=(.5,1,.2),sscale=.02,noisecol=(20,[(.3,(.10,.16,.02)),(.7,(.26,.32,.06))]));ga=mat('garl',(.86,.82,.70),.25,coat=.4,sss=.4,sscale=.02);fr=mat('fry',(.72,.42,.09),.4,sss=.2,sscale=.01,bump=(40,.4,.004));tm=mat('tmt',(.55,.03,.012),.15,coat=.6,sss=.2,sscale=.02)
    def dis(p,a):
        z=p.z;q=1+.045*nz((math.cos(a),math.sin(a),z*2),1.6,2)+.018*nz((math.cos(a)*2,math.sin(a)*2,z*5),2.4,3)+.035*max(0,1-abs(((a/(2*pi)+z*.35)%1)-.5)*14);return Vector((p.x*q,p.y*q*.94,z+(.02*math.sin(a*2+1)+.012*math.sin(a*5))*(z>.9)))
    lathe('bread',[(.10,.02),(.145,.06)]+[(.150+.012*z,z) for z in np.linspace(.12,.98,40)]+[(.156,1.0),(.146,1.0),(.140,.96),(.135,.86),(.001,.86)],br,160,r,disp=dis,sharp=0)
    def dp(p,a):
        z=p.z;q=1+.03*nz((math.cos(a)*1.5,math.sin(a)*1.5,z*3),2,7)+.022*abs(nz((math.cos(a)*2,math.sin(a)*2,z*7),2.5,8));return Vector((p.x*q,p.y*q*.95,z+(.03*math.sin(a*3)+.02*nz((math.cos(a),math.sin(a),0),3,4))*(z>.6)))
    lathe('paper',[(.001,.0),(.09,.0),(.145,.03)]+[(.163+.012*z,z) for z in np.linspace(.08,.62,40)]+[(.170,.66),(.168,.665),(.160,.60)],pp,160,r,disp=dp,sharp=0)
    for i,(im,w,z0,a0) in enumerate([('logo_orange.png',.17,.33,-pi/2),('logo_orange.png',.17,.33,pi*.17),('logo_orange.png',.17,.33,pi*.83)]):
        q=Image.open(P+'assets/'+im);h=w*q.height/q.width;v=[];uv=[];n=24
        for a in range(n+1):
            for b in range(n+1):
                x=(a/n-.5)*w;zz=z0+(b/n-.5)*h;an=a0+x/.172;p=dp(Vector(((.167+.012*zz+.0035)*math.cos(an),(.167+.012*zz+.0035)*math.sin(an),zz)),an);v.append(p);uv.append((a/n,b/n))
        F=grid_faces(n+1,n+1,wrap_k=False);o=mesh('lg',v,F,decal_mat(im,emit=.05),True,r);u=o.data.uv_layers.new(name='UVMap')
        for l in o.data.loops:u.data[l.index].uv=uv[l.vertex_index]
    rnd=random.Random(5)
    for i in range(150):
        a=rnd.uniform(0,6.28);q=.135*math.sqrt(rnd.random());z=.98+.08*(1-(q/.135)**2)+rnd.uniform(0,.05);s=(rnd.uniform(.035,.075),rnd.uniform(.018,.032),rnd.uniform(.006,.012));o=sphere('m',1,mt,r,10,14)
        for vv in o.data.vertices:
            c=vv.co;c*=1+.30*nz(c,1.4,i);vv.co=(c.x*s[0]*.6,c.y*s[1]*.7+.012*math.sin(c.x*2.5),c.z*s[2]+.010*math.sin(c.x*3+i))
        o.location=(q*math.cos(a),q*math.sin(a),z);o.rotation_euler=(rnd.uniform(-.9,.9),rnd.uniform(-.9,.9),rnd.uniform(0,6))
    for i in range(9):a=i*.7+.3;q=rnd.uniform(.04,.11);o=lathe('pk',[(.001,.004),(.022,.004),(.026,.0),(.022,-.004),(.001,-.004)],pk,24,r);o.location=(q*math.cos(a),q*math.sin(a),1.09+rnd.uniform(-.02,.02));o.rotation_euler=(rnd.uniform(-1.2,1.2),rnd.uniform(-1.2,1.2),0)
    for i in range(12):a=i*.55;q=rnd.uniform(.03,.12);box('fr',(.014,.014,.13),fr,(q*math.cos(a),q*math.sin(a),1.09),(rnd.uniform(-.6,.6),rnd.uniform(-.6,.6),rnd.uniform(0,3)),.003,parent=r)
    for i in range(7):a=i*.9+1;q=rnd.uniform(.05,.12);o=sphere('gc',.026,ga,r,16,20);o.scale=(1.3,.9,.55);o.location=(q*math.cos(a),q*math.sin(a),1.09+rnd.uniform(0,.03))
    for i in range(6):a=i*1.1+.4;q=rnd.uniform(.05,.12);o=lathe('to',[(.001,.005),(.024,.005),(.029,0),(.024,-.005),(.001,-.005)],tm,24,r);o.location=(q*math.cos(a),q*math.sin(a),1.03);o.rotation_euler=(rnd.uniform(-1,1),rnd.uniform(-1,1),0)
    return r
