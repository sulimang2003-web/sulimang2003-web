"""pinned posts + hero plates. python3 p1.py NAME scale spp [w h]"""
from kit4 import *
import a1
def giant(portrait=1350):
    E=(.0,-.10);bx=(.165,-.075);T,OC=a1.night(EX=[(E[0],E[1],.040),(E[0]-.02,E[1]-.03,.03),(E[0]+.02,E[1]+.03,.03)]+[(bx[0]+d,bx[1]-d*.35,.034) for d in(-.11,-.05,.0,.05,.11)])
    for i,p in enumerate(a1.SRC+[(-.25,-.30),(.25,-.34),(-.02,-.42),(.06,.10)]):
        q=route(OC,E,p)
        if q:o=glowline(q,.0008 if i<4 else .0006);o.data.bevel_factor_end=1
    k=.186;r,b,l,h=courier4('stand',.42,True);r.scale=(k,)*3;r.rotation_euler.z=pi/2-.42;r.location=(E[0],E[1],hz4(*E)-.002)
    m,B=motorcycle();m.scale=(k,)*3;x,y=bx;m.location=(x,y,hz4(x,y)-.001);m.rotation_euler.z=-.35
    for q,e in(('drl',16),('beam',30)):B[q].node_tree.nodes['Emission'].inputs[1].default_value=e
    for o in list(bpy.data.objects):pass
    area((-.42,-.45,.55),(0,-.10,.22),.12,3.0,(1,.86,.70));area((.55,.30,.55),(0,-.08,.2),.10,5.0,(1,.42,.12),sy=.5);area((-.6,.35,.5),(0,-.08,.2),.10,3.0,(.55,.72,1),sy=.5)
    smoke_card((0,.75,.34),2.2,.55,(1,.40,.14),.16,4,2)
    c=camera((.028,-.90,.245),(.088,-.02,.232),46,None);c.data.clip_start=.004;return c
def feast():
    import reel06,food2
    s=bpy.context.scene;studio_floor(rough=.1,col=(.008,.007,.0065));area((-1.6,-2.0,2.3),(0,0,.5),1.2,95,(1,.9,.78));area((1.9,1.6,1.7),(0,0,.5),.5,95,(1,.4,.1),sy=2.2);area((-1.9,1.5,1.2),(0,0,.5),.4,55,(1,.82,.62),sy=2.2);area((0,-2.6,.3),(0,0,.4),2.4,9,(1,.75,.5),sy=.3)
    fn,o,d=reel06.hero(s);fn(92);C=[q for q in bpy.data.objects if q.parent is None]
    g=[q for q in C if q.name.split('.')[0]=='burger' or q.name.startswith('burger')]
    w=food2.wrapped();w.scale=(.40,)*3;w.location=(.47,-.22,.66);w.rotation_euler=(.18,.42,.2)
    dn=sorted([q for q in o if q.name.startswith('donut')],key=lambda q:q.location.z)
    dn[0].location=(-.50,-.05,.50)
    bpy.data.objects.remove([q for q in o if q.type=='CAMERA'][0],do_unlink=True)
    for x,y,z,r in((-.62,.55,1.35,1.4),(.68,.7,1.52,1.6)):smoke_card((x,y,z),.6,.6,(1,.7,.45),.12,int(z*9),5)
    return camera((-.25,-3.25,1.03),(0,0,.885),46,5.6,(0,-.25,.6))
def pin(parent=None,s=.1,m=None):
    e=empty('pin',parent=parent);m=m or mat('org3',(.90,.125,.008),.22,coat=.9);w=mat('wh3',(.88,.86,.82),.3,coat=.5);pr=[(.0005,0)]+[(s*.50*math.sin(a)*(1),0) for a in ()]
    P_=[(.001,-.95*s)]+[(s*.5*q**.72,-.95*s+q*.80*s) for q in np.linspace(.03,.86,18)]+[(s*.5*math.cos(a),.0+s*.5*math.sin(a)) for a in np.linspace(-.32,1.5,22)];o=lathe('pn',P_,m,96,e);o.scale=(1,.62,1);q=lathe('pd',[(.001,0),(s*.21,0),(s*.225,s*.02),(s*.21,s*.04),(.001,s*.04)],w,64,e,axis='y');q.location=(0,-s*.325,0);return e
def bubble(parent=None,s=.1):
    e=empty('bub',parent=parent);m=bpy.data.materials.get('org3') or mat('org3',(.90,.125,.008),.22,coat=.9);w=mat('wh3',(.88,.86,.82),.3,coat=.5);box('bb',(s*1.5,s*.42,s*1.05),m,(0,0,0),bevel=s*.20,seg=8,parent=e);limb([(s*.35,0,-s*.40),(s*.45,0,-s*.60),(s*.62,0,-s*.80)],[s*.17,s*.12,s*.015],m,e,n=30)
    for i in(-1,0,1):sphere('dt',s*.115,w,e,24,32).location=(i*s*.38,-s*.21,0)
    return e
def order():
    chat(TEX+'po.png',[('me','مرحبا، بدي أطلب'),('br','أهلين! شو عبالك؟'),('me','برغر وبطاطا وكولا'),('br','ابعتلنا موقعك'),('me','بعتّ الموقع'),('br','تمام، استنى طلبك')])
    set_world((.10,.12,.2),.04);studio_floor(.12);p,S=phone([TEX+'po.png'],w=.36);p.location=(0,0,.42);p.rotation_euler=(.0,0,pi+.24)
    lathe('pl',[(.001,0),(.42,0),(.43,.008),(.43,.05),(.42,.058),(.001,.058)],mat('plm',(.014,.013,.012),.25,coat=.6),160).location=(0,0,0);p.location.z=.43
    lathe('rg',[(.50+.005*math.cos(q),.005*math.sin(q)) for q in np.linspace(0,2*pi,9)[:-1]],emis('por',(1,.15,.006),5),200,None,closed=True,axis='y').location=(0,.42,.49)
    b=bubble(None,.125);b.location=(.35,-.10,.74);b.rotation_euler=(.06,.10,-.35);q=pin(None,.19);q.location=(-.35,-.12,.52);q.rotation_euler=(.05,-.12,.3);g,l,h=brand_box(.20);g.location=(.315,-.20,.058);g.rotation_euler.z=-.42
    area((-1.1,-.9,1.4),(0,0,.4),.6,20,(1,.92,.84));area((1.2,.5,1.1),(0,0,.4),.4,34,(1,.45,.14),sy=1.2);area((-1.2,.7,.9),(0,0,.4),.4,24,(1,.55,.25),sy=1.2);area((0,-1.6,.5),(0,0,.4),1,5,(1,.86,.7),sy=.2);smoke_card((0,1.4,.5),4,2.4,(1,.40,.13),.14,4,2.6)
    c=camera((0,-2.5,.62),(0,0,.42),60,9,(0,-.1,.4));return c
PS={'feast':feast,'giant':giant,'order':order}
if __name__=='__main__':
    n,sc,spp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);W,H=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>4 else (1080,1350);s=reset(int(W*sc),int(H*sc),spp,False,exposure=.1);PS[n]();s.cycles.adaptive_threshold=.02 if sc>=1 else .06;s.cycles.denoising_prefilter='ACCURATE';s.cycles.denoising_quality='HIGH';render(P+(f'stills/p_{n}.png' if sc<1 else f'frames/hi_{n}_{W}x{H}.png'))
