"""story plates (1080x1920)"""
from kit4 import *
import p1
ORG=(.80,.135,.012);CRM=(.78,.68,.56)
def cyc(c,std=True):
    if std:s=bpy.context.scene;s.view_settings.view_transform='Standard';s.view_settings.exposure=0
    v=[];n=40
    for x in(-12,12):
        for i in range(n):t=i/(n-1);a=min(max((t-.3)/.4,0),1)*pi/2;R=1.6;y=-9+ (min(t/.3,1))*11 +R*math.sin(a);z=R*(1-math.cos(a))+max(0,(t-.7)/.3)*9;v.append((x,y,z))
    mesh('cyc',v,[(i,i+1,n+i+1,n+i) for i in range(n-1)],mat('cyc',c,.55),True);set_world((1,.93,.86),.20)
def lights(k=1,t=(0,0,.4)):
    area((-1.7,-1.8,2.6),t,1.0,118*k,(1,.94,.88));area((1.9,-.6,1.6),t,1.2,26*k,(1,.88,.78));area((.6,1.5,2.4),t,.7,40*k,(1,.92,.82))
def one(c,o=()):return (lambda f:None),[c]+list(o),[]
def bagp(s):cyc(ORG);lights(.9);b,l,h=brand_box(.46);b.rotation_euler.z=.48;return one(camera((0,-3.1,1.05),(0,0,.36),50,None))
def bagopen(s):cyc(ORG);lights(.9);b,l,h=brand_box(.46);b.rotation_euler.z=.48;l.rotation_euler.x=-1.85;g,_=burger(None,.1);g.scale=(1.55,)*3;g.location=(-.03,0,h-.05);f=fries(None);f.location=(.14,.12,h+.10);f.scale=(1.3,)*3;return one(camera((0,-3.1,1.15),(0,0,.46),48,None))
def bfast(s):
    cyc(CRM);lights(.62,(0,0,.1));lathe('bd',[(.001,0),(.25,0),(.256,.008),(.25,.020),(.001,.020)],wood_(),128).location=(-.02,.10,0)
    pt=mat('ptm',rough=.8,sss=.1,sscale=.01,noisecol=(16,[(.35,(.80,.60,.36)),(.55,(.72,.48,.24)),(.68,(.34,.16,.055))]),bump=(60,.5,.003))
    for i in range(5):o=lathe('pt',[(.001,.0),(.13,.001),(.142,.005),(.137,.009),(.10,.0135),(.001,.012)],pt,96,None,disp=lambda p,a,i=i:Vector((p.x,p.y,p.z*(1+.35*nz((p.x*20,p.y*20,i),1))+.008*nz((p.x*9,p.y*9,i*3),1))),sharp=0);o.location=(-.02+.01*math.sin(i*2),.10+.01*math.cos(i*3),.022+i*.0135);o.rotation_euler.z=i*1.3
    wb=mat('bwl',(.86,.83,.78),.15,coat=.7);lb=mat('lab',(.88,.85,.78),.4,sss=.3,sscale=.02);oil=mat('oil',(.62,.42,.03),.05,trans=.6,ior=1.45,coat=1);ol=mat('olv',rough=.2,coat=.7,noisecol=(8,[(.3,(.10,.13,.02)),(.7,(.22,.25,.05))]));tm=mat('tmt',(.62,.03,.012),.10,coat=.9,sss=.2,sscale=.02)
    def bowl(x,y,s):o=lathe('bw',[(.001,0),(.035,0),(.04,.004),(.072,.034),(.080,.050),(.077,.052),(.066,.036),(.036,.010),(.001,.008)],wb,96,None);o.location=(x,y,0);o.scale=(s,)*3
    bowl(-.21,-.13,1);o=lathe('lb',[(.001,.032),(.018,.030),(.028,.038),(.045,.036),(.060,.040),(.072,.034),(.070,.028),(.001,.028)],lb,96,None);o.location=(-.21,-.13,.002);o=lathe('ol',[(.001,.034),(.024,.0345),(.030,.036),(.001,.032)],oil,48,None);o.location=(-.21,-.13,.0025)
    bowl(.02,-.19,.92);rnd=random.Random(3)
    for i in range(20):a=rnd.uniform(0,6.28);q=.05*math.sqrt(rnd.random());o=sphere('o',.0125,ol,None,16,20);o.scale=(1.25,1,1);o.rotation_euler=(0,0,a);o.location=(.02+q*math.cos(a),-.19+q*math.sin(a),.036+.010*(i%3)*(q<.03))
    for i,(x,y) in enumerate([(.21,-.20),(.245,-.165),(.17,-.235),(.255,-.215)]):sphere('t',.021,tm,None,28,36).location=(x,y,.021)
    gls=mat('tgl',(1,1,1),.0,trans=1,ior=1.45);tea=mat('tea',(.62,.13,.012),.02,trans=.7,ior=1.33)
    for x,y in((.24,.02),(.32,.13)):
        g=empty('tg',(x,y,0));g.scale=(1.35,)*3;lathe('tg',[(.001,.0),(.026,.0),(.029,.03),(.024,.05),(.032,.085),(.030,.085),(.022,.05),(.027,.03),(.024,.004),(.001,.004)],gls,64,g).location.z=.009;lathe('ti',[(.001,.005),(.0238,.005),(.0262,.03),(.0215,.05),(.027,.070),(.001,.070)],tea,64,g).location.z=.009;lathe('ts',[(.001,.0),(.03,.0),(.055,.009),(.053,.011),(.03,.004),(.001,.003)],wb,64,g)
    bm=mat('mint',rough=.4,sss=.2,ssr=(.3,1,.1),sscale=.01,noisecol=(5,[(.3,(.03,.14,.012)),(.7,(.09,.27,.03))]))
    for i in range(8):o=leafmesh(bm,None,.045);o.location=(-.05+.018*math.cos(i*2.4),-.02-.012*(i%3),.100+.004*i);o.rotation_euler=(.3*math.sin(i),.3,i*.9)
    return one(camera((.03,-1.35,1.12),(.05,.0,.02),45,None))
def topd(s):
    """a ring of food seen from above, centre free for a sticker"""
    set_world((.16,.15,.15),.25);box('tb',(3,4,.05),mat('tpd',rough=.45,coat=.2,noisecol=(4,[(.3,(.030,.014,.008)),(.7,(.075,.034,.017))]),bump=(16,.4,.006)),(0,0,-.025),bevel=0);area((-1.1,1.0,1.7),(0,0,0),.7,34,(1,.88,.74));area((1.2,.8,1.2),(0,0,0),.4,18,(1,.5,.2));area((0,-1.4,1.6),(0,0,0),1.0,10,(1,.92,.84));W=wood_()
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.visible_glossy=False
    lathe('bd',[(.001,0),(.19,0),(.195,.006),(.19,.014),(.001,.014)],W,96).location=(-.13,.42,0);p=pizza(None,.16);p.location=(-.13,.42,.018);p.scale=(1.1,)*3
    g,_=burger(None,.1);g.location=(.21,.30,0);g.rotation_euler=(-.35,.12,.5);import food2;w=food2.wrapped();w.scale=(.27,)*3;w.rotation_euler=(-pi/2+.0,0,-.5);w.location=(-.27,-.40,.05)
    for i,(x,y) in enumerate([(.17,-.40),(.255,-.31),(.06,-.47)]):d=donut(None,[(.055,.014,.005),(.70,.13,.012),(.62,.42,.24)][i],seed=i+3);d.location=(x,y,.026);d.rotation_euler.z=i
    f=fries(None);f.location=(.31,.13,.03);f=fries(None,9);f.location=(.30,.17,.02);cp=cup(None,.17);cp.location=(-.28,-.16,0);bw=lathe('bw',[(.001,0),(.03,0),(.05,.03),(.048,.031),(.028,.006),(.001,.005)],mat('por',(.8,.77,.72),.12,coat=.8),64);bw.location=(-.29,.16,0);lathe('kt',[(.001,.024),(.043,.0235),(.044,.022),(.001,.015)],mat('ktc',(.45,.02,.008),.15,coat=.7),48).location=(-.29,.16,0)
    bm=mat('mint',rough=.4,sss=.2,ssr=(.3,1,.1),sscale=.01,noisecol=(5,[(.3,(.03,.14,.012)),(.7,(.09,.27,.03))]));rnd=random.Random(9)
    for i in range(16):a=rnd.uniform(0,6.28);o=leafmesh(bm,None,rnd.uniform(.02,.035));o.location=(rnd.uniform(.22,.33)*math.cos(a),rnd.uniform(.3,.6)*math.sin(a),.006);o.rotation_euler=(rnd.uniform(-.2,.2),rnd.uniform(-.2,.2),a)
    return one(camera((0,-.06,2.35),(0,0,0),62,None))
def shaw(s):
    cyc(ORG);lights(.75,(0,0,.3));import food2;w=food2.wrapped();w.scale=(.52,)*3;w.location=(-.06,0,.0);w.rotation_euler=(.0,.16,.0);w2=food2.wrapped();w2.scale=(.52,)*3;w2.rotation_euler=(-1.30,0,.95);w2.location=(.21,-.20,.082);f=fries(None);f.scale=(1.5,)*3;f.location=(.24,.02,.07);return one(camera((0,-2.3,.80),(.0,0,.27),42,None))
def lunch(s):
    cyc(CRM);lights(.62,(0,0,.1));import food2;b,_=burger(None,.1);b.scale=(1.6,)*3;b.location=(-.12,0,0);b.rotation_euler.z=.4;f=fries(None);f.location=(.18,-.08,.06);f.scale=(1.5,)*3;f=fries(None,8);f.location=(.22,-.03,.10);f.scale=(1.5,)*3;c=cup(None,.27);c.location=(.20,.22,0);return one(camera((0,-2.2,.72),(.02,0,.20),52,None))
def pizz(s):
    set_world((.12,.11,.12),.06);studio_floor(.14);lathe('bd',[(.001,0),(.20,0),(.205,.006),(.20,.016),(.001,.016)],wood_(),96);p=pizza(None,.16);p.location=(0,0,.022);p.scale=(1.1,)*3;p.rotation_euler.z=.4;area((-.7,.5,1.0),(0,0,0),.5,30,(1,.86,.68));area((.8,.5,.7),(0,0,0),.3,24,(1,.45,.14));area((0,-1.1,.9),(0,0,0),.8,9,(1,.9,.8));smoke_card((0,.12,.25),.5,.5,(1,.8,.62),.3,4,5);return one(camera((0,-.95,.72),(0,0,.015),52,None))
def ringp(s):
    set_world((.10,.12,.2),.05);studio_floor(.12);lathe('rg',[(.52+.007*math.cos(q),.007*math.sin(q)) for q in np.linspace(0,2*pi,9)[:-1]],emis('por',(1,.15,.006),5),220,None,closed=True,axis='y').location=(0,.42,.86);b,l,h=brand_box(.34);b.rotation_euler.z=.42;area((-1.3,-1.2,1.5),(0,0,.3),.6,26,(1,.92,.84));area((1.3,.5,1.0),(0,0,.4),.4,34,(1,.45,.14),sy=1.2);smoke_card((0,1.6,.9),5,3,(1,.40,.13),.14,4,2.4);return one(camera((0,-3.6,.85),(0,0,.72),50,None))
def steps(s):
    cyc(CRM);lights(.75,(0,0,.6));w=mat('stp',(.80,.70,.58),.5);chat(TEX+'s1.png',[('me','بدي أطلب')],fs=88)
    for i,(z,y) in enumerate([(1.02,.42),(.56,.0),(.10,-.42)]):box('sp',(1.05,.42,z*2),w,(0,y,0),bevel=.02,seg=4)
    p,S=phone([TEX+'s1.png'],w=.17);p.location=(-.27,.40,1.21);p.rotation_euler=(0,0,pi+.25);q=p1.pin(None,.20);q.location=(-.27,.0,.76);q.rotation_euler=(.0,.0,.3);b,l,h=brand_box(.26);b.location=(-.27,-.42,.10);b.rotation_euler.z=.35;return one(camera((0,-4.6,1.9),(0,-.05,.74),52,None))
def sign(s):
    """mystery shop: blank bulb sign over a shuttered door"""
    from PIL import Image,ImageDraw;im=Image.new('RGB',(1200,520),(24,20,18));d=ImageDraw.Draw(im);d.text((600,250),'؟ ؟ ؟',font=font(300,800),fill=(255,122,30),anchor='mm');im.save(TEX+'sg.png');set_world((.10,.14,.26),.06)
    st=mat('sgw',rough=.85,noisecol=(2.2,[(.3,(.16,.125,.09)),(.7,(.30,.24,.17))]),bump=(9,.6,.02));box('wl',(8,.2,6),st,(0,.1,2),bevel=0);al=mat('shut',(.13,.12,.11),.42,metal=.7)
    for i in range(26):box('sh',(1.9,.05,.075),al,(0,-.02,.05+i*.082),(.35,0,0),.008)
    for x in(-1.02,1.02):box('dj',(.13,.16,2.3),st,(x,-.03,1.1),bevel=.01)
    box('sb',(2.3,.18,1.02),mat('sbx',(.02,.018,.017),.35,metal=.5),(0,-.10,2.85),bevel=.02);o=pic(TEX+'sg.png',2.06,(0,-.195,2.85),(pi/2,0,0),2.2);bl=emis('blb',(1,.56,.22),9)
    for i in range(18):
        for z in(2.385,3.315):sphere('b',.026,bl,None,12,16).location=(-1.105+i*.13,-.205,z)
    for z in range(7):
        for x in(-1.105,1.105):sphere('b',.026,bl,None,12,16).location=(x,-.205,2.385+z*.155)
    r=mesh('gd',[(-5,-6,0),(5,-6,0),(5,0,0),(-5,0,0)],[(0,1,2,3)],mat('road',(.012,.012,.013),.3,bump=(55,.35,.006),rough_noise=(.8,.03,.42,.42,.6)),False);area((0,-1.0,3.0),(0,0,1.4),1.6,40,(1,.55,.22),sy=.5);area((-2.5,-2.5,3.5),(0,0,1.5),.6,46,(.6,.75,1));b,l,h=brand_box(.46);b.location=(.45,-.85,0);b.rotation_euler.z=-.4;return one(camera((-.35,-7.0,1.35),(0,0,2.15),44,None))
def coffee(s):
    set_world((.14,.12,.12),.08);box('tb',(4,3,.06),wood_(),(0,.3,-.03),bevel=.01);c=cup(None,.20);c.location=(-.05,0,0);c.rotation_euler.z=.0;d=donut(None,(.055,.014,.005),seed=3);d.location=(.17,-.06,.026);d2=donut(None,(.70,.13,.012),seed=5);d2.location=(.20,.03,.066);d2.rotation_euler=(.5,.2,0);cb=mat('bean',(.06,.022,.008),.35,coat=.4);rnd=random.Random(4)
    for i in range(34):o=sphere('b',.009,cb,None,12,16);o.scale=(1.35,1,.7);o.location=(rnd.gauss(-.16,.07),rnd.gauss(-.14,.05),.006);o.rotation_euler.z=rnd.uniform(0,6)
    area((-.7,.8,.7),(0,0,.1),.4,26,(1,.72,.42));area((.6,-.7,.8),(0,0,.1),.6,9,(1,.9,.8));area((.7,.6,.4),(0,0,.1),.25,12,(1,.42,.12))
    for i in range(12):sphere('bk',.05,emis('bk',(1,.5,.18),9),None,12,16).location=(rnd.uniform(-1.4,1.4),rnd.uniform(2,2.8),rnd.uniform(.1,1.3))
    sm=[smoke_card((-.05,.04+.02*i,.42),.60,.66,(1,.88,.74),.17,i+3,4) for i in range(2)];k=camera((.05,-1.05,.34),(.03,0,.13),52,3.2,(0,-.06,.1))
    def fn(f):
        for i,(o,mp) in enumerate(sm):mp.inputs['Location'].default_value=(i*3,-f*.018*(1+.3*i),f*.004)
        a=lerp(-.22,.18,f/120);cam_set(k,(.03+1.05*math.sin(a),-1.05*math.cos(a),.34),(.03,0,.15),0,(-.02,-.07,.1),.001,f)
    return fn,[k],[(m.inputs['Location'],'default_value') for _,m in sm]+[(k.data.dof,'focus_distance')]
def dawn(s):
    """sunrise over the miniature town"""
    import a1;T,OC=a1.night();set_world((1,.42,.16),.75);bpy.data.materials['hls'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.55,.17,.07,1);bpy.data.materials['hls'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.35
    for o in list(bpy.data.objects):
        if o.type=='LIGHT':o.data.energy*=.25
    sn=bpy.data.lights.new('sun','SUN');sn.energy=9;sn.color=(1,.62,.34);sn.angle=.03;so=bpy.data.objects.new('sun',sn);bpy.context.collection.objects.link(so);so.location=(-1.6,.6,.7);aim(so,(0,0,0));sm=smoke_card((0,.62,.16),2.4,.5,(1,.70,.46),.35,4,2);c=camera((0,-.6,.3),(0,0,.1),34,None);c.data.clip_start=.004;c.data.dof.use_dof=True;c.data.dof.aperture_fstop=60
    def fn(f):a=f/120;sm[1].inputs['Location'].default_value=(f*.002,0,0);so.location=(-1.6,.7,lerp(.30,.80,a));aim(so,(0,0,0));cam_set(c,(lerp(.12,-.06,a),-.56,lerp(.19,.24,a)),(0,.15,lerp(.11,.12,a)),0,(0,.05,.1),.002,f)
    return fn,[c,so],[(sm[1].inputs['Location'],'default_value'),(c.data.dof,'focus_distance')]
def cycle(s):
    """stop-the-screen game: a new dish on the plate every 3 frames. dishes scaled in/out"""
    cyc(ORG);lights(.8,(0,0,.2));lathe('pl',[(.001,0),(.30,0),(.31,.01),(.30,.045),(.001,.045)],mat('wpl',(.84,.80,.74),.3,coat=.4),128);import food2;D=[]
    def ad(o,sc,z=.047,r=(0,0,0),x=0):e=empty('d',(x,0,z));o.parent=e;o.scale=(sc,)*3;o.location=(0,0,0);o.rotation_euler=r;D.append(e)
    ad(burger(None,.1)[0],1.9);ad(pizza(None,.16),1.35,.24,(.95,0,.2));ad(food2.wrapped(),.40,.047,(0,.12,0));ad(donut(),2.6,.20,(1.25,0,.2));k,_=cake(-.9,2*pi-1.6,.125,seed=3);ad(k,1.6,.047,(0,0,-1.4));ad(cup(None,.17),2.0,.047);k=camera((0,-2.7,.85),(0,0,.24),50,None)
    def fn(f):
        i=int(f//3)%6
        for j,e in enumerate(D):e.scale=(1 if j==i else 1e-4,)*3
    return fn,D+[k],[]
def vorder(s):c=p1.order();c.location=(0,-3.2,.78);cam_set(c,(0,-3.45,.80),(0,0,.76),0,(0,-.1,.4),0,0);return one(c)
def vgiant(s):c=p1.giant();cam_set(c,(.028,-1.06,.27),(.045,-.02,.262),0,(0,-.1,.2),0,0);return one(c)
def msg(s):
    set_world((.10,.12,.2),.05);studio_floor(.12);chat(TEX+'mg.png',[],fs=66);p,S=phone([TEX+'mg.png'],w=.46);p.location=(0,0,.50);p.rotation_euler=(-.10,0,pi);area((-1.2,-1.0,1.5),(0,0,.5),.6,20,(1,.92,.84));area((1.2,.5,1.1),(0,0,.5),.4,34,(1,.45,.14),sy=1.2);area((-1.2,.7,.9),(0,0,.5),.4,24,(1,.55,.25),sy=1.2);smoke_card((0,1.4,.7),4,2.8,(1,.40,.13),.16,4,2.6);return one(camera((0,-2.7,.62),(0,0,.52),68,None))
def boom(s):
    import reel06;studio_floor(rough=.1,col=(.008,.007,.0065));area((-1.6,-2.0,2.3),(0,0,.5),1.2,95,(1,.9,.78));area((1.9,1.6,1.7),(0,0,.5),.5,95,(1,.4,.1),sy=2.2);area((-1.9,1.5,1.2),(0,0,.5),.4,55,(1,.82,.62),sy=2.2);area((0,-2.6,.3),(0,0,.4),2.4,9,(1,.75,.5),sy=.3);return reel06.hero(s)
def bmac(s):
    import reel06;studio_floor(rough=.1,col=(.008,.007,.0065));area((-1.6,-2.0,2.3),(0,0,.1),1.2,95,(1,.9,.78));area((1.9,1.6,1.7),(0,0,.1),.5,95,(1,.4,.1),sy=2.2);area((-1.9,1.5,1.2),(0,0,.1),.4,55,(1,.82,.62),sy=2.2);return reel06.macro(s)
def mkfin(s):c=p1.feast();c.data.lens=40;return one(c)
def mkclay(s):
    q=mkfin(s);m=mat('clay',(.42,.41,.40),.7);bpy.context.view_layer.material_override=m
    for o in bpy.data.objects:
        if o.name.startswith('smk'):o.hide_render=True
    set_world((.8,.85,1),.35);return q
R={k:(v,0) for k,v in dict(bagp=bagp,bagopen=bagopen,bfast=bfast,topd=topd,shaw=shaw,lunch=lunch,pizz=pizz,ringp=ringp,steps=steps,sign=sign,vorder=vorder,vgiant=vgiant,msg=msg).items()};R.update(coffee=(coffee,120),dawn=(dawn,120),cycle=(cycle,54),boom=(boom,276),bmac=(bmac,64),mkfin=(mkfin,0),mkclay=(mkclay,0))
