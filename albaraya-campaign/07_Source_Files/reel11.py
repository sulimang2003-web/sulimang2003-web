from kit2 import *
chat(TEX+'c0.png',[('me','جوعان'),]);chat(TEX+'c1.png',[('me','جوعان'),('br','وين الموقع؟')]);chat(TEX+'c2.png',[('me','جوعان'),('br','وين الموقع؟'),('me','القمر')]);chat(TEX+'c3.png',[('me','جوعان'),('br','وين الموقع؟'),('me','القمر'),('br','عالطريق')])
def base():
    E=moonset((2.3,26,11.2));a,hd=astronaut();rk=mat('seatr',rough=.95,noisecol=(4,[(.3,(.12,.115,.11)),(.7,(.27,.26,.25))]),bump=(9,.8,.05));o=sphere('seat',.36,rk,None,40,60)
    for v in o.data.vertices:v.co*=1+.16*nz(v.co,3,5)+.05*nz(v.co,9,6)
    o.scale=(1.15,1,.88);o.location=(0,-.12,.08);a.location=(0,0,.02)
    p,S=phone([TEX+f'c{i}.png' for i in range(4)],a);p.location=(0,.49,.905);p.rotation_euler=(.55,0,pi);p.scale=(1.5,)*3
    pl=point((0,.40,.93),1.6,(1,.8,.6),.05,a);return a,hd,p,S,pl,E
def lander():
    r=empty('lander');b,lid,h=brand_box(.95,r);b.location=(0,0,.50);go=mat('foil',(.75,.40,.10),.22,metal=1,bump=(26,.9,.02));M=mat('lg',(.5,.5,.52),.3,metal=1);D=mat('ld',(.02,.02,.02),.4,metal=.5)
    box('skirt',(1.02,1.02,.16),go,(0,0,.45),bevel=.03,seg=4,parent=r);lathe('noz',[(.10,.40),(.12,.34),(.20,.18),(.235,.10),(.225,.10),(.19,.18),(.09,.36)],D,48,r)
    for x in(-1,1):
        for y in(-1,1):
            f=Vector((x*.86,y*.86,.05));tube('l',[(x*.48,y*.48,.52),f],.022,M,r,smooth=False);tube('l2',[(x*.5,y*.15,.40),f*.98],.012,M,r,smooth=False);tube('l3',[(x*.15,y*.5,.40),f*.98],.012,M,r,smooth=False);lathe('pad',[(.001,.0),(.13,.0),(.15,.02),(.13,.045),(.03,.07),(.001,.07)],go,40,r).location=(x*.86,y*.86,.0)
    tube('an',[(.38,.38,1.5),(.38,.38,1.95)],.008,M,r,smooth=False);bl=sphere('bl',.022,emis('bl',ORANGE,30),r,10,14);bl.location=(.38,.38,1.97)
    fm=emis('flame',(1,.36,.07),14);fl=lathe('fl',[(.001,-1.0),(.05,-.72),(.11,-.35),(.15,0),(.001,0)],fm,32,r);fl.location=(0,0,.14);L=point((0,0,-.1),0,(1,.42,.12),.15,r);inn=point((0,0,.35),0,(1,.5,.16),.12,b);return r,b,lid,fl,L,inn,fm
def sit(s):
    a,hd,p,S,pl,E=base();E.location.x=bpy.data.objects['clo'].location.x=-5.6;area((2.2,-1.8,1.9),(0,0,.8),1.3,16,(1,.62,.36));c=camera((1.2,-3.6,1.0),(.25,1,1.35),34,5.6,(0,0,.9))
    def fn(f):
        for i,q in enumerate(S):q.scale=(1 if i==0 else 1e-4,)*3
        hd.rotation_euler=(lerp(.30,-.32,ss(0,34,f))+.62*ss(56,82,f),0,.10*math.sin(f*.05));cam_set(c,(1.75-.004*f,-4.0+.010*f,.95+.0012*f),(.12,.3,1.42-.0010*f),0,(0,0,.9),.006,f)
    return fn,[hd,c]+S,[(c.data.dof,'focus_distance')]
def ph(s):
    a,hd,p,S,pl,E=base();area((-1.4,-.4,2.0),(0,.4,.9),.8,14,(1,.7,.45));c=camera((.2,-.3,1.3),(0,.5,.9),50,2.8,(0,.49,.91));hd.location.z+=0
    def fn(f):
        k=0 if f<12 else 1 if f<25 else 2 if f<38 else 3
        for i,q in enumerate(S):q.scale=(1 if i==k else 1e-4,)*3
        hd.rotation_euler=(.42,0,-.25);cam_set(c,(.30-.0016*f,.02+.0008*f,1.34-.0006*f),(.005,.50,.915),0,(0,.49,.92),.004,f)
    return fn,[hd,c]+S,[(c.data.dof,'focus_distance')]
def land(s):
    a,hd,p,S,pl,E=base();a.location=(-.95,-.3,.02);[setattr(o,'location',(-.95,-.42,.08)) for o in bpy.data.objects if o.name=='seat'];r,b,lid,fl,L,inn,fm=lander();b.rotation_euler.z=0;r.rotation_euler.z=-.35
    bg,_=burger(r);dn=donut(r);area((2.4,-1.6,2.2),(.5,1.5,.8),1.4,30,(1,.66,.4));dm=mat('dust',(.30,.28,.26),.9);rnd=random.Random(4);D=[(inst(sphere('du',.012,dm,None,6,8) if i==0 else bpy.data.objects['du'],(0,0,-9)),rnd.uniform(0,6.28),rnd.uniform(.7,3.6),rnd.uniform(.05,.75),rnd.uniform(.5,1.8),rnd.uniform(48,68)) for i in range(420)]
    cards=[smoke_card((q*1.0+.75,2.0-abs(q)*.5,.35),2.6,1.3,(.9,.55,.3),0,q+4,2.2) for q in(-1,0,1)];mul=[[n for n in q.data.materials[0].node_tree.nodes if n.type=='MATH' and not n.inputs[1].is_linked][0].inputs[1] for q,_ in cards];X,Y=.75,2.2;c=camera((0,-3.6,1),(0,2,1.2),36,5.6,(.75,2.2,.8));K=62
    def fn(f):
        q=max(1-f/K,0);z=9.5*q**1.9;r.location=(X+2.2*q**1.5,Y+7*q**1.6,z);r.rotation_euler=(.10*math.sin(f*.11)*q,.16*q*math.cos(f*.09),-.35);th=(1-ss(K-2,K+4,f));fl.scale=(max(th*(1+.10*math.sin(f*2.7)),1e-4),)*2+(max(th*(1+.2*math.sin(f*3.9)),1e-4),)
        L.data.energy=(120+900*ss(K-32,K-6,f))*th;op=ease_out(K+12,K+26,f,3);lid.rotation_euler.x=-1.9*op;inn.data.energy=130*op
        for i,m in enumerate(mul):m.default_value=.42*ss(K-16,K,f)*(1-ss(K+4,K+34,f))
        for o,an,v,vz,sc,t0 in D:
            t=(f-t0)/24;o.location=(X+math.cos(an)*(.3+v*t),Y+math.sin(an)*(.3+v*t),max(.0,.02+vz*t-.55*t*t)) if t>0 else (0,0,-9);o.scale=(sc,)*3
        g=ease_out(K+16,K+58,f,3);wx=.10*math.sin(f*.06);bg.location=(-.30*g*1.1+wx*.2,-.9*g,1.0+.95*g);bg.scale=(2.7*max(min(g*3,1),1e-4),)*3;bg.rotation_euler=(.35*g,-.18,f*.012);dn.location=(.42*g,-.35*g,.95+1.25*g);dn.scale=(2.7*max(min(g*3,1),1e-4),)*3;dn.rotation_euler=(1.1,.2,f*.02)
        hd.rotation_euler=(-.42*ss(0,8,f)+.42*ss(26,K,f),0,-.55);pp=r.location;sh=.05*math.exp(-abs(f-K)/6)
        t=ss(K-34,K+16,f);cam_set(c,(lerp(-.15,.05,t),lerp(-5.9,-5.1,t),lerp(.9,1.1,t)),lerp((-.02,2,1.95),(.04,2,1.25),t),0,(X,Y,.9),.01+sh,f*(1+3*(sh>.01)))
    return fn,[r,lid,fl,bg,dn,hd,c]+[d[0] for d in D],[(L.data,'energy'),(inn.data,'energy'),(c.data.dof,'focus_distance')]+[(m,'default_value') for m in mul]
R={'sit':(sit,84),'ph':(ph,54),'land':(land,166)}
if __name__=='__main__':run(R,'r11',None)
