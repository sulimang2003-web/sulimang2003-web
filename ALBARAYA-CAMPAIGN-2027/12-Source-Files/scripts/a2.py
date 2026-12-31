"""REEL 02: POV from under the blanket"""
from kit4 import *
import reel08
def rm(names,cond=lambda o:True):
    for o in [o for o in bpy.data.objects if o.name.split('.')[0] in names and cond(o)]:
        for c in list(o.children_recursive):bpy.data.objects.remove(c,do_unlink=True)
        bpy.data.objects.remove(o,do_unlink=True)
def knit(n,c,sc=1):
    m=mat(n,rough=.95,sheen=.5,noisecol=(50*sc,[(.3,tuple(x*.55 for x in c)),(.7,c)]),bump=(60,.3,.004));t=m.node_tree;N=t.nodes;L=t.links;tc=[q for q in N if q.type=='TEX_COORD'][0];w=N.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=95*sc;w.inputs['Distortion'].default_value=2.2;w.inputs['Detail Scale'].default_value=2;mp=N.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,.7);L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],w.inputs[0]);b2=N.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.5;b2.inputs['Distance'].default_value=.006/sc;b1=[q for q in N if q.type=='BUMP' and q!=b2][0];L.new(w.outputs[0],b2.inputs['Height']);L.new(b1.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],N['Principled BSDF'].inputs['Normal']);return m
def room(s):
    fn0,o0,d0=reel08.home(s);rm(('tt','tl','tg','ti','ts','arm'));rm(('smk',),lambda o:abs(o.location.z-.70)<.02);sb=bpy.data.objects['sob'];sb.location=(-.62,3.55,0)
    for l in bpy.data.objects:
        if l.type=='LIGHT' and abs(l.location.y-3.0)<.02 and abs(l.location.x+1.05)<.02:l.location=(-.62,3.0,.5)
    bk=knit('blk',(.30,.060,.010));sk=knit('sock',(.62,.56,.47),2.2);tr=knit('sock2',(.70,.13,.012),2.2);X=.30;v=[];n,m=90,80
    Z=lambda x,y:.47+.13*math.exp(-((x-X-.12)/.085)**2)+.13*math.exp(-((x-X+.12)/.085)**2)-.42*ss(.24,.50,abs(x-X))-.05*ss(1.7,2.3,y)+.016*nz((x,y,0),6)+.008*nz((x,y,2),14)
    for i in range(n):
        for j in range(m):x=X+lerp(-.55,.55,j/(m-1));y=lerp(.75,2.26+.03*nz((x*5,0,0),1),i/(n-1));v.append((x,y,max(Z(x,y),.03)))
    o=mesh('blk',v,grid_faces(n,m,wrap_k=False),bk,True,None,1);o.modifiers.new('s','SOLIDIFY').thickness=.018
    box('puf',(.62,.55,.34),mat('pfm',(.10,.055,.028),.7,sheen=.3,bump=(200,.5,.002)),(X,2.40,.20),bevel=.08,seg=6);F=[]
    for q in(-1,1):
        e=empty('ft',(X+q*.115,2.20,.46));limb([(0,-.12,0),(0,.05,.0),(0,.16,.035),(q*.012,.215,.13),(q*.02,.225,.215)],[.050,.052,.058,.050,.034],sk,e,k=36,n=80,wr=.004,seed=q+4);limb([(q*.010,.205,.165),(q*.018,.222,.215),(q*.021,.226,.236)],[.0455,.0395,.020],tr,e,k=36,n=40,wr=.002);F.append((e,q))
    c=bpy.context.scene.camera;c.data.lens=30;return fn0,o0+[c],d0,F,c,X
def couch(s):
    fn0,o0,d0,F,c,X=room(s);area((X-.5,1.2,2.0),(X,2.2,.5),.6,9,(1,.72,.45))
    def fn(f):
        fn0(60);fn1(f);g=math.exp(-((f-20)/7)**2)
        for e,q in F:e.rotation_euler=(-.05*math.sin(f*.21+q)*(1-g),0,q*(-.12+.10*math.sin(f*.21+q*.8)))
        cam_set(c,(X+.02,.90,1.10+.006*math.sin(f*.11)),(lerp(.02,.10,f/70),3.0,.74),0,(X,2.4,.6),.004+.05*g,f*(1+3*g))
    fe=[(i,p) for i,p in d0 if p=='default_value'][0][0];fp=[i for i,p in d0 if p=='energy'][0]
    def fn1(f):fe.default_value=9+2.4*nz((f*.35,0,0),1);fp.energy=30*(1+.3*nz((f*.35,0,0),1,2))
    return fn,o0+[e for e,_ in F],d0
def far(s):
    """the door runs away: hard zoom out while cold light leaks in"""
    fn0,o0,d0,F,c,X=room(s);cold=area((.11,4.80,.05),(.11,3.6,.4),1.0,0,(.40,.62,1),sy=.06);E_,st=rainbox(140,((-.5,.75),(4.2,4.85),(.0,2.2)),9,(.0012,.003))
    def fn(f):
        fn0(60);st(f,.02);t=ease_out(6,40,f,3);c.data.lens=lerp(74,15,t);cold.data.energy=26*ss(0,20,f);k=max(0,math.exp(-((f-3)/3)**2));bpy.data.objects['hinge'].rotation_euler.z=-.02*abs(math.sin(f*1.4))*k
        for e,q in F:e.rotation_euler=(.10*t,0,q*-.12+.04*math.sin(f*1.9)*ss(28,38,f))
        cam_set(c,(X+.02,.86,1.10),(.10,4.9,lerp(1.05,.95,t)),0,(.1,4.9,1),.004,f)
    return fn,o0+[e for e,_ in F]+[bpy.data.objects['hinge']]+E_,d0+[(c.data,'lens'),(cold.data,'energy')]
def under(s):
    """inside the blanket: phone glow, knit mitten, message goes out"""
    M=[('me','جوعان')];chat(TEX+'u0.png',[],fs=74);chat(TEX+'u1.png',[('me','جوعان'),],fs=74);chat(TEX+'u2.png',[('me','جوعان'),('me','ومالي خلق أطلع')],fs=74);chat(TEX+'u3.png',[('me','جوعان'),('me','ومالي خلق أطلع'),('br','خليك محلّك')],fs=74)
    set_world((.1,.1,.2),.01);bk=knit('blk',(.44,.13,.030));v=[];n,m=70,90
    for i in range(n):
        for j in range(m):a=pi*j/(m-1);y=lerp(-.9,.75,i/(n-1));R=.46*(1-.55*ss(.2,.75,y));q=1+.09*nz((math.cos(a)*2,math.sin(a)*2,y*3),1.3)+.03*nz((math.cos(a)*4,math.sin(a)*4,y*9),1.5,4);v.append((R*q*math.cos(a)*1.1,y,-.17+R*q*math.sin(a)*1.15))
    o=mesh('tent',v,grid_faces(n,m,wrap_k=False),bk,True,None,1);box('mt',(3,3,.1),knit('sh',(.32,.28,.24)),(0,0,-.27),bevel=.02)
    p,S=phone([TEX+f'u{i}.png' for i in range(4)],None,.085);p.rotation_euler=(-.30,0,pi);p.location=(0,.05,.035);gm=knit('gk',(.60,.54,.46),5);sl=knit('slv',(.085,.10,.14),2);g=empty('hnd',(.0,.075,-.055));glove(gm,g,(0,.012,-.02),(0,-pi/2-.1,pi/2),.80,.9,1);limb([(0,.01,-.06),(.02,-.05,-.14),(.06,-.2,-.2)],[.035,.045,.06],sl,g,wr=.004)
    # face light of the screen on the tent
    gl=area((0,-.02,.05),(0,-.6,.12),.09,1.6,(1,.80,.62),sy=.17);gl2=area((0,.12,.06),(0,.5,.25),.1,1.0,(1,.6,.35));area((.0,.72,.05),(0,0,.0),.10,1.5,(1,.42,.12))
    c=camera((0,-.30,.12),(0,.05,.035),50,3.0,(0,.04,.035));c.data.clip_start=.01
    def fn(f):
        i=0 if f<8 else 1 if f<22 else 2 if f<40 else 3
        for j,q in enumerate(S):q.location.y=.0048+.0002*j if j<=i else -.0002
        gl.data.energy=1.5+.25*i;k=sum(math.exp(-max(f-t,0)/3)*(f>=t) for t in(8,22,40));p.location.z=.035+.0025*k;z=ss(46,60,f)**2;cam_set(c,lerp((.015-.03*f/60,-.285,.125),(-.012,.018,.052),z),lerp((0,.05,.040),(-.012,.052,.041),z),0,lerp((0,.045,.04),(-.012,.05,.042),z),.0025*(1-z),f)
    return fn,[p,c]+S,[(gl.data,'energy'),(c.data.dof,'focus_distance')]
def arrive(s):
    """match cut: orange fabric -> pull back to the courier at the door"""
    fn0,o0,d0=reel08.home(s);rm(('tt','tl','tg','ti','ts','arm'));c=bpy.context.scene.camera;c.data.clip_start=.004;lid=[o for o in o0 if o.type=='EMPTY' and o.parent and o.parent.parent and o.parent.parent.name.startswith('cour')][0];l=area((-.7,4.4,2.0),(.11,5.3,1.1),.5,12,(1,.75,.5));bur=[o for o in bpy.data.objects if o.name.startswith('burger') and o.parent and o.parent.name.startswith('box')][0];bz=bur.location.z
    def fn(f):
        fn0(196+min(f*.4,24));lid.rotation_euler.x=-1.9*ease_out(26,44,f,3);bur.location.z=bz-.11*(1-ease_out(31,46,f,2));t=ease_out(3,40,f,2.6);cam_set(c,lerp((.115,4.60,.96),(.02,2.35,1.36),t),lerp((.115,5.1,.96),(.11,5.3,1.12),t),0,(.11,5.05,1.0),.004,f)
    return fn,o0+[c,bur],d0
def meal():
    """burger, fries, cup on a wooden board by the heater"""
    set_world((.10,.12,.2),.03);wd=wood_();box('tb',(4,3,.06),wd,(0,.3,-.03),bevel=.01);bd=box('bd',(.52,.32,.022),mat('bdm',rough=.5,noisecol=(9,[(.3,(.20,.095,.04)),(.7,(.36,.19,.085))]),bump=(30,.3,.002)),(0,0,.011),bevel=.008,seg=4);b,_=burger(None,.1);b.location=(-.09,-.02,.022);b.rotation_euler.z=.5;f=fries(None);f.location=(.13,-.02,.058);f2=fries(None,7);f2.location=(.16,.05,.05);cp=cup(None,.17);cp.location=(.10,.16,.022);cp.rotation_euler.z=.2
    bg,l,h=brand_box(.40);bg.location=(-.30,.72,0);bg.rotation_euler.z=.30;l.rotation_euler.x=-1.9
    sb,fe=sobia((.55,1.55,-.35));area((-.6,.5,.7),(0,0,.08),.35,24,(1,.82,.58));area((.62,.42,.40),(0,0,.08),.25,18,(1,.42,.12),sy=.6);area((0,-.8,.6),(0,0,.06),.5,8,(1,.86,.7),sy=.12)
    sm=[smoke_card((-.09,.03+.03*i,.27),.34,.42,(1,.82,.66),.26,i+3,5) for i in range(2)]
    for i in range(12):sphere('bk',.04,emis('bk',(1,.46,.15),12),None,12,16).location=((i-6)*.32+.1*math.sin(i*5),2.6,.35+.22*math.sin(i*2.7))
    return sm,fe
def feast(s):
    """three angles in one shot: f<30 macro slide, 30-60 orbit, 60+ wide"""
    sm,fe=meal();c=camera((0,-.6,.2),(0,0,.08),60,3.2,(0,0,.08))
    def fn(f):
        for k,(o,mp) in enumerate(sm):mp.inputs['Location'].default_value=(k*3.1,-f*.022*(1+k*.3),k+f*.004)
        fe.default_value=9+2*nz((f*.35,0,0),1);z=burgerh=.105
        if f<30:t=f/30;cam_set(c,(lerp(-.30,-.16,t),-.27,.105),(lerp(-.12,-.06,t),0,.082),.0,(-.10,-.12,.085),.002,f)
        elif f<60:t=(f-30)/30;a=lerp(.9,.3,t);cam_set(c,(.02+.50*math.sin(a),-.50*math.cos(a),lerp(.34,.24,t)),(-.075,0,.085),0,(-.09,-.10,.09),.002,f)
        else:t=(f-60)/40;cam_set(c,(lerp(.05,-.05,t),lerp(-1.02,-1.14,t),.36),(-.02,.1,.12),0,(-.08,-.1,.1),.002,f)
    return fn,[c],[(m.inputs['Location'],'default_value') for _,m in sm]+[(fe,'default_value'),(c.data.dof,'focus_distance')]
def lap(s):
    fn0,o0,d0,F,c,X=room(s);area((X-.5,1.2,2.0),(X,2.0,.5),.6,13,(1,.72,.45));t=empty('try',(X,1.62,.615));box('bd',(.50,.34,.018),mat('bdm',rough=.5,noisecol=(9,[(.3,(.20,.095,.04)),(.7,(.36,.19,.085))]),bump=(30,.3,.002)),(0,0,0),bevel=.008,parent=t);b,_=burger(t,.1);b.location=(-.10,0,.010);b.rotation_euler.z=.4;f1=fries(t);f1.location=(.12,-.02,.045);cp=cup(t,.16);cp.location=(.13,.10,.01);smk=smoke_card((X-.10,1.66,.86),.34,.42,(1,.82,.66),.22,5,5);g,l,h=brand_box(.40);g.location=(.98,3.15,0);g.rotation_euler.z=-.45
    fe=[(i,p) for i,p in d0 if p=='default_value'][0][0];fp=[i for i,p in d0 if p=='energy'][0]
    def fn(f):
        fn0(60);fe.default_value=9+2.4*nz((f*.35,0,0),1);fp.energy=30*(1+.3*nz((f*.35,0,0),1,2));smk[1].inputs['Location'].default_value=(0,-f*.02,f*.004)
        for e,q in F:e.rotation_euler=(-.05*math.sin(f*.21+q),0,q*(-.12+.16*math.sin(f*.42)))
        a=ease_out(0,50,f,2);cam_set(c,(X+.02,lerp(.98,.86,a),lerp(1.02,1.12,a)),(lerp(.25,.16,a),3.0,lerp(.55,.72,a)),0,lerp((X,1.6,.65),(X,2.0,.6),a),.003,f)
    return fn,o0+[e for e,_ in F],d0+[(smk[1].inputs['Location'],'default_value')]
R={'couch':(couch,66),'far':(far,54),'under':(under,62),'arrive':(arrive,48),'feast':(feast,100),'lap':(lap,80)}
