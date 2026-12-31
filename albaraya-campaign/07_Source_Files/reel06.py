import sys;from lib import *
# one-take magic box. args: mode(still|anim) shot frames...
def scene(shot,w=720,h=1280,spp=8,blur=True):
    s=reset(w,h,spp,blur); studio_floor(rough=.1,col=(.008,.007,.0065))
    key=area((-1.6,-2.0,2.3),(0,0,.5),1.2,120,(1,.9,.78)); area((1.9,1.6,1.7),(0,0,.5),.5,95,(1,.4,.1),sy=2.2); area((-1.9,1.5,1.2),(0,0,.5),.4,55,(1,.82,.62),sy=2.2)
    area((0,-2.6,.3),(0,0,.4),2.4,9,(1,.75,.5),sy=.3)
    return s
def hero(s):
    smoke_card((0,2.2,1.0),5,4,(1,.38,.1),.16,3); 
    b,lid,h=brand_box(.42); glow=point((0,0,.16),0,(1,.42,.09),.1); sp=spot((0,0,.12),(0,0,3),0,(1,.5,.15),75,.8,.1)
    sh,mp=smoke_card((0,.05,1.05),1.1,1.5,(1,.42,.1),0,9,2.2); mul=[n for n in sh.data.materials[0].node_tree.nodes if n.type=='MATH' and not n.inputs[1].is_linked][0].inputs[1]
    rnd=random.Random(5); it=[]
    def add(o,ang,rad,z,sc,t0,tilt,spin): 
        sc*=1.22; o.scale=(sc,)*3; it.append((o,ang,rad*.92,z,sc,t0,tilt,spin))
    bg,_=burger(); add(bg,-1.75,.36,.80,1.75,30,(.28,-.12),.35)
    pz=pizza(); add(pz,1.2,.52,1.22,1.55,33,(1.15,.25),.7)
    d1=donut(); add(d1,2.75,.52,1.30,1.7,36,(1.2,-.3),1.1)
    d2=donut(glaze=(.75,.2,.03),seed=4); add(d2,-.45,.50,.62,1.45,40,(.9,.5),1.2)
    cp=cup(); add(cp,-2.75,.50,.72,1.75,38,(.12,.2),.5)
    fr=fries(); add(fr,.3,.44,1.02,1.55,42,(.3,.2),.8)
    bm=mat('basil2',rough=.35,coat=.3,sss=.25,ssr=(.3,1,.1),sscale=.01,noisecol=(5,[(.3,(.025,.12,.012)),(.7,(.09,.27,.03))]))
    ch=mat('cherry',(.62,.02,.008),.08,coat=.7,sss=.3,ssr=(1,.15,.05),sscale=.02); cb=mat('bean',(.05,.017,.006),.35,coat=.4,bump=(40,.3,.003))
    for i in range(46):
        k=i%4
        o=leafmesh(bm,None,1) if k==0 else sphere('t',.02,ch,None,16,24) if k==1 else sphere('b',.011,cb,None,12,16)
        if k>1:o.data=o.data.copy(); o.data.transform(Matrix.Diagonal((1.35,1,.75,1)))
        add(o,rnd.uniform(0,6.28),rnd.uniform(.25,.85),rnd.uniform(.5,1.75),rnd.uniform(.045,.07) if k==0 else rnd.uniform(.8,1.4),rnd.uniform(28,44),(rnd.uniform(-1,1),rnd.uniform(-1,1)),rnd.uniform(-3,3))
    cam=camera((0,-3.4,.7),(0,0,.4),50,4,(0,-.2,.4))
    END=208
    def fn(f):
        az=-.32+.62*ss(24,215,f)-.3*ss(END-20,END+26,f); op=ease_out(24,38,f,3)*(1-ss(END+8,END+22,f)); wob=math.sin(f*3.1)*(1 if f<24 else 0)
        th=[abs(math.sin(pi*min(max((f-a)/7,0),1))) for a in (2,11)]; hop=.05*th[0]+.085*th[1]
        cl=max(0,1-abs(f-(END+23))/4) if f>END+20 else 0
        b.location=(0,0,hop); b.rotation_euler=(.03*wob*(hop>0),.05*wob*(hop>.002),.42); b.scale=(1+.03*cl,1+.03*cl,1-.07*cl)
        lid.rotation_euler.x=-(op*1.95+(.12*th[0]+.22*th[1])+.05*math.sin(f*.9)*math.exp(-max(f-38,0)/12)*(f>34)*(f<120))
        glow.data.energy=(3+26*th[1]+10*th[0])*(f<24)+(60*op); sp.data.energy=420*op*(1-.45*ss(40,90,f)); mul.default_value=.55*op; mp.inputs['Location'].default_value.y=9*2-f*.012
        for o,a,r,z,sc,t0,(tx,ty),sn in it:
            g=ease_out(t0,t0+30,f,4); back=ss(END-26+(t0-28)*.5,END+(t0-28)*.6,f)**1.6; g*=1-back; an=a+.0062*(f-t0)+(1-ease_out(t0,t0+30,f,4))*1.4+back*2.4
            zz=.18+(z-.18)*g+.018*math.sin(f*.06+a*3); o.location=(r*g*math.cos(an),r*g*math.sin(an)*.9,zz); k=max(sc*min(1,g*2.6),1e-4) if (f>=t0-2) else 1e-4; o.scale=(k,)*3
            o.rotation_euler=(tx,ty,sn*(f-t0)*.022+back*4) if o not in (pz,d1,d2) else (tx+.12*math.sin(f*.05+a),ty+.25*math.sin(f*.035+a),az*.6+.35*math.sin(f*.028+a)+back*3)
        t=ss(20,75,f); u=ss(END-20,END+26,f); az=-.32+.62*ss(24,215,f)-.3*u; d=lerp(lerp(2.35,3.2,t),2.45,u); zc=lerp(lerp(.62,.95,t),.6,u); tz=lerp(lerp(.27,.8,t),.3,u)
        pun=.03*math.exp(-max(f-25,0)/5)*(f>=25)
        cam_set(cam,(d*math.sin(az),-d*math.cos(az),zc),(pun*math.sin(f*5),0,tz+pun*math.cos(f*4)),0,(0,-.25,tz),.03,f)
    return fn,[b,lid,cam]+[i[0] for i in it],[(glow.data,'energy'),(sp.data,'energy'),(mul,'default_value'),(mp.inputs['Location'],'default_value'),(cam.data.dof,'focus_distance')]
def macro(s):
    smoke_card((0,1.2,.35),3,2.5,(1,.38,.1),.18,5)
    bg,L=burger(); cam=camera((0,-.62,.16),(0,0,.09),70,3.2,(0,-.09,.08)); names=['bot','let','tom','pat','pat2','oni','top']; z0={n:L[n].location.z for n in names}
    rnd=random.Random(2); dm=mat('drop',(1,1,1),0,trans=1,ior=1.33); dr=[(sphere('d',rnd.uniform(.0012,.0032),dm,None,10,14),Vector((rnd.uniform(-1,1),rnd.uniform(-1,.6),rnd.uniform(.4,1.3)))) for _ in range(60)]
    def fn(f):
        for i,n in enumerate(names):
            t=6+i*4.2; q=min(max(1-(f-t)/9,0),1); land=max(f-t-9,0); L[n].location.z=z0[n]+.42*q*q+.17*q; L[n].rotation_euler=(.5*q*(-1)**i,.3*q,1.4*q)
            sq=.12*math.exp(-land/4)*math.sin(land*.9)*(land>0) if n!='top' else .2*math.exp(-land/5)*math.cos(land*.8)*(land>0); L[n].scale=(1+sq*.4,1+sq*.4,1-sq)
        tl=f-(6+6*4.2+9)
        for o,v in dr:
            p=Vector((0,0,.05))+v*.085*(1.2+ .16*max(tl,0)) - Vector((0,0,.00035*max(tl,0)**2)); o.location=p if tl>0 else (0,0,-1)
        a=-.45+f*.011; cam_set(cam,((1.0-.0022*f)*math.sin(a),-(1.0-.0022*f)*math.cos(a),.2-.0006*f),(0,0,.095+.05*(1-ss(4,36,f))),0,(.03*math.sin(a),-.1*math.cos(a),.085),.004,f)
    return fn,[cam]+list(L.values())+[o for o,_ in dr],[(cam.data.dof,'focus_distance')]
R={'hero':(hero,0,276),'macro':(macro,0,64)}
def build(shot,**k):
    s=scene(shot,**k);fn,o,d=R[shot][0](s);return s,fn,o,d
if __name__=='__main__':
    shot=sys.argv[2]
    if sys.argv[1]=='still':
        s,fn,o,d=build(shot,w=360,h=640,spp=16,blur=False)
        for f in map(int,sys.argv[3:]): fn(f); render(P+f'stills/r6_{shot}_{f:03d}.png')
    else:
        s,fn,o,d=build(shot); bake(fn,R[shot][1],R[shot][2],o,d); a,b=int(sys.argv[3]),int(sys.argv[4]); render(P+f'frames/r6_{shot}',range(a,b))
