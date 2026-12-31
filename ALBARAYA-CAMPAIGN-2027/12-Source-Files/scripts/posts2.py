import sys;from kit3 import *
import reel04,reel08,reel12,reel14
def dup(r,loc,rz=0):
    n=bpy.data.objects.new('dup',None);link(n);n.location=loc;n.rotation_euler.z=rz
    def rec(a,p):
        for c in a.children:q=c.copy();link(q);q.parent=p;q.matrix_parent_inverse=c.matrix_parent_inverse.copy();rec(c,q)
    rec(r,n);return n
def p01():   # box over the town at dusk
    reel04.sky();bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.45;reel04.sun((-.6,.55,-.35),1.5);T=reel14.town(None)
    for i,(x,y,r) in enumerate(((-.335,.02,pi/2),(.335,.0,-pi/2),(0,.33,0),(-.33,.35,pi),(.33,.34,.0),(-.66,.36,0),(.66,.36,pi/2),(0,.66,pi),(-.33,.68,0),(.33,.68,pi/2),(.66,.70,0),(-.66,.70,pi),(0,1.0,0),(.34,1.02,0),(-.34,1.02,pi/2),(-.7,1.05,0),(.7,1.05,0))):dup(T,(x,y,-.004*i%.01+.02*(y>.5)),r)
    box('gnd',(5,5,.002),bpy.data.materials['soil'],(0,1.5,.018),bevel=0);smoke_card((0,1.35,.12),4,.5,(1,.42,.16),.5,3,3);smoke_card((0,.75,.09),3,.22,(1,.5,.25),.25,5,5);b,l,h=brand_box(.135,None,.0);l.rotation_euler.x=-.55;b.location=(.0,-.02,.235);b.rotation_euler=(.10,-.10,-.38);gl=point((0,0,.09),.55,(1,.50,.14),.015,b);spot((0,-.02,.235),(0,.02,0),5,(1,.55,.2),44,.8,.02);area((-.35,-.55,.55),(0,0,.28),.18,2.6,(1,.80,.60));area((.45,.25,.35),(0,0,.28),.15,3.4,(1,.42,.12))
    camera((.0,-.72,.335),(0,.05,.262),43,60,(0,-.1,.28))
def p02():   # colossal burger wedged in the street
    street(seed=4);reel04.sky();reel04.sun((-.55,-.62,-.42),3.2);b,_=burger(None,.1);b.scale=(47,)*3;b.location=(0,19,.6);b.rotation_euler=(.0,.05,.4);car((-2.25,7.6,0),-pi/2+.04);car((2.35,10.5,0),pi/2-.05,(.10,.02,.015));r,B=motorcycle();rider(r);r.location=(.05,1.6,0);r.rotation_euler.z=pi/2+.12;area((-1.8,-2.4,2.8),(0,1.6,.9),1,70,(1,.82,.62));area((0,8.5,1.5),(0,15,3),2,500,(1,.6,.3));camera((.35,-2.9,1.15),(0,10,3.95),25,11,(0,2,1))
def p03():   # the bike as a jewel
    studio_floor(rough=.10,col=(.006,.005,.005),wet=True);r,B=motorcycle();r.rotation_euler.z=-.62
    for n,e in(('drl',18),('beam',20)):B[n].node_tree.nodes['Emission'].inputs[1].default_value=e
    area((0,.35,2.9),(0,0,.6),2.2,120,(1,.88,.74),sy=.16);area((-2.4,.9,1.2),(0,0,.7),.12,110,(1,.42,.10),sy=2.4);area((2.4,1.2,1.4),(0,0,.7),.12,130,(1,.42,.10),sy=2.4);area((.8,-3.0,1.7),(0,0,.6),1.4,26,(1,.85,.7),sy=.35)
    t=lathe('hal',[(1.52+.012*math.cos(q),.012*math.sin(q)) for q in np.linspace(0,2*pi,13)[:-1]],emis('hal',(1,.27,.03),12),160,None,closed=True,axis='y');t.location=(0,1.5,1.28);smoke_card((0,1.9,.9),5,2.4,(1,.40,.10),.28,4,2);camera((0,-5.4,.85),(0,0,.98),46,9,(0,-.5,.7))
def p04():   # a town rising from a coffee cup
    wd=mat('wt9',rough=.35,coat=.3,noisecol=(6,[(.3,(.05,.020,.009)),(.7,(.13,.055,.023))]),bump=(22,.3,.004));box('tb',(5,3.4,.06),wd,(0,.6,-.03),bevel=.01);ce=mat('cer',(.012,.012,.013),.16,coat=.9);R=.135
    lathe('cup',[(.001,.022),(.055,.022),(.060,.010),(.070,.010),(.074,.024),(.112,.070),(.134,.130),(.141,.190),(.1375,.192),(.130,.132),(.108,.075),(.001,.034)],ce,128,None,sharp=0);tube('hdl',[(.128,0,.155),(.185,0,.165),(.205,0,.120),(.175,0,.078),(.112,0,.075)],.0125,ce);lathe('sau',[(.001,.0),(.08,.0),(.10,.004),(.20,.022),(.205,.026),(.20,.028),(.10,.011),(.001,.008)],ce,128,None,sharp=0);lathe('rg',[(.1412,.186),(.1424,.186),(.1424,.1885),(.1412,.1885)],mat('au',(.85,.42,.10),.2,metal=1),128,None,closed=True)
    cf=mat('cof',rough=.12,coat=.6,noisecol=(26,[(.35,(.045,.014,.005)),(.55,(.13,.048,.016)),(.7,(.30,.14,.055))]),bump=(60,.15,.001));lathe('cof',[(.001,.176),(.1365,.176)],cf,96,None);T=reel14.town(None);T.scale=(.56,.56,.80);T.location=(0,.004,.172)
    kill=[o for o in T.children if o.name.startswith('ter')]
    # trim to a disc: remove mesh islands outside the cup
    import bmesh
    for o in list(T.children_recursive):
        if o.type!='MESH':continue
        p=o.matrix_local.translation if o.parent==T else None
        if o.name.split('.')[0] in('hs','dk','wt','wn','ter','rd'):
            bm=bmesh.new();bm.from_mesh(o.data)
            if o.name.startswith('hs') or o.name.startswith('w') or o.name.startswith('dk'):
                bm.faces.ensure_lookup_table();n=len(bm.verts)//8;bm.verts.ensure_lookup_table();D=[]
                for i in range(n):
                    c=sum((bm.verts[i*8+k].co for k in range(8)),Vector())/8
                    if math.hypot(c.x,c.y)>.150:D+=[bm.verts[i*8+k] for k in range(8)]
                bmesh.ops.delete(bm,geom=D,context='VERTS')
            else:bmesh.ops.delete(bm,geom=[v for v in bm.verts if math.hypot(v.co.x,v.co.y)>.172],context='VERTS')
            bm.to_mesh(o.data);bm.free()
        elif p and math.hypot(p.x,p.y)>.155:o.hide_render=True
        elif o.parent==T and o.name.startswith('pl') and math.hypot(*(sum((Vector(c) for c in o.bound_box),Vector())/8).xy)>.155:o.hide_render=True
    for i,(x,y,z,w,a) in enumerate(((0,.12,.36,.50,.55),(-.03,-.075,.215,.26,.30))):smoke_card((x,y,z),w,w*.9,(1,.72,.46),a,i+3,5)
    point((0,0,.40),1.3,(1,.62,.28),.04);area((-.8,-.7,1.0),(0,0,.2),.35,13,(1,.80,.58));area((.8,.6,.7),(0,0,.2),.22,20,(1,.42,.12));smoke_card((0,1.8,.7),5,3,(1,.42,.13),.12,6,2);rnd=random.Random(3)
    for i in range(9):sphere('bk',.05,emis('bk9',(1,.48,.16),13),None,12,16).location=((i-4)*.40+rnd.uniform(-.1,.1),2.6+rnd.uniform(-.3,.6),.22+rnd.uniform(-.2,.15))
    camera((-.10,-1.08,.52),(.0,0,.225),56,9,(0,-.06,.24))
def p06():   # say when: chocolate pouring into the box
    studio_floor(rough=.12,col=(.010,.008,.007),wet=False);b,l,h=brand_box(.42);l.rotation_euler.x=-1.95;b.rotation_euler.z=-.0;ch=mat('chp',rough=.06,coat=1,noisecol=(6,[(.3,(.030,.009,.003)),(.7,(.075,.026,.009))]));v=[];K=150;J=72
    for i in range(K+1):
        t=i/K;z=lerp(1.75,h-.06,t);W=lerp(.150,.062,ss(0,.75,t))+.10*ss(.93,1,t)**2
        for j in range(J):
            a=2*pi*j/J;f=.17*nz((math.cos(a)*1.4,math.sin(a)*1.4,t*2.2),1.6,2)+.055*math.sin(a*7+t*5)*(1-ss(.5,.95,t))+.05*nz((math.cos(a)*3,math.sin(a)*3,t*2),2,5);tw=t*1.6;R=W*(1+f);x=R*math.cos(a+tw);y=R*.42*math.sin(a+tw);v.append((x+.030*math.sin(t*4.2),y,z))
    mesh('st',v,grid_faces(K+1,J),ch,True,None,1);n=90;v=[]
    for i in range(n+1):
        for j in range(n+1):
            x,y=(i/n-.5)*.375,(j/n-.5)*.375;r=math.hypot(x-.02,y);v.append((x,y,h-.045+.014*math.sin(r*105-1)*math.exp(-r*11)+.055*math.exp(-(r/.075)**2)+.004*nz((x,y,0),12)))
    mesh('su',v,grid_faces(n+1,n+1,wrap_k=False),ch,True)
    v=[];n=150;K=26   # overflow curtain on the front edge
    for i in range(K+1):
        for j in range(n+1):
            x=(j/n-.5)*.40;D=.035+.13*max(0,nz((x*9,1.3,0),1.5,4)*1.7+.12)+.04*max(0,math.sin(x*95+2*nz((x*8,0,0),1)))**4;t=i/K
            if t<.3:q=t/.3;y=-.180-.044*q;z=h-.040+.052*math.sin(q*pi*.62)
            else:q=(t-.3)/.7;y=-.224-.004*math.sin(q*pi)*1.6;z=h+.0045-D*q-.0
            v.append((x*(1-.0*t),y,z))
    o=mesh('ov',v,grid_faces(K+1,n+1,wrap_k=False),ch,True);o.modifiers.new('s','SOLIDIFY').thickness=.007;rnd=random.Random(7)
    for i in range(46):
        a=rnd.uniform(0,6.28);r=rnd.uniform(.08,.36);d=rnd.uniform(.003,.013);q=sphere('dr',d,ch,None,14,20);q.location=(r*math.cos(a),r*.5*math.sin(a)-.06,h+.02+rnd.uniform(0,.34)*(1-r*1.2));q.scale=(1,1,rnd.uniform(1,1.7))
    area((-1.2,-.5,1.5),(0,0,.7),.14,64,(1,.82,.62),sy=1.8);area((1.2,.1,1.3),(0,0,.7),.14,85,(1,.42,.10),sy=1.8);area((0,-2.4,1.6),(0,0,.4),1.4,12,(1,.86,.70),sy=.4);area((0,1.3,1.2),(0,0,.8),.8,22,(1,.45,.14));smoke_card((0,1.5,.8),3.2,2.2,(1,.38,.09),.16,5,2);camera((0,-3.0,.86),(0,0,.62),70,9,(0,-.2,.40))
def p07():   # the whole town in a delivery bag
    wd=mat('wt9',rough=.35,coat=.3,noisecol=(6,[(.3,(.05,.020,.009)),(.7,(.13,.055,.023))]),bump=(22,.3,.004));box('tb',(5,3.4,.06),wd,(0,.6,-.03),bevel=.01);b=bag(None,.34);b.scale=(1.42,2.3,1.0);T=reel14.town(None);T.scale=(1.0,.92,1.35);T.location=(0,0,.322)
    for o in b.children:
        if o.name.startswith('hd'):o.hide_render=True
        if o.name.startswith('lb'):o.location.y=-.0772
        if o.name.startswith(('decal','logo','dc','lg')) or (len(o.data.vertices)==4 if o.type=='MESH' else False):o.location.y=-.0786
    point((0,0,.60),1.4,(1,.62,.28),.05);area((-.9,-.8,1.2),(0,0,.32),.35,17,(1,.80,.58));area((.95,.55,.85),(0,0,.36),.25,26,(1,.45,.15));smoke_card((0,1.9,.8),5,3,(1,.42,.13),.12,6,2);smoke_card((0,.17,.55),.7,.35,(1,.66,.40),.35,4,5);rnd=random.Random(3)
    for i in range(9):sphere('bk',.05,emis('bk14',(1,.48,.16),13),None,12,16).location=((i-4)*.42+rnd.uniform(-.1,.1),2.6+rnd.uniform(-.3,.6),.12+rnd.uniform(-.2,.18))
    camera((.10,-1.62,.70),(0,0,.33),56,9,(0,-.12,.38))
def p08():   # step out of the restaurant into the living room
    set_world((.10,.14,.26),.03);wl=mat('wl8',rough=.8,noisecol=(1.3,[(.35,(.10,.075,.055)),(.7,(.17,.125,.09))]),bump=(12,.25,.006));fl=mat('wf',rough=.22,coat=.3,noisecol=(3,[(.3,(.06,.028,.013)),(.7,(.13,.062,.03))]),bump=(18,.15,.002));box('fl',(8,8,.04),fl,(0,0,-.02),bevel=0);box('rug',(3.0,2.2,.02),mat('rg8',rough=.95,sheen=.3,noisecol=(8,[(.35,(.16,.022,.010)),(.5,(.42,.085,.014)),(.65,(.20,.10,.05))]),bump=(180,.7,.004)),(0,-.9,.012),bevel=.004)
    R=1.12;C=Vector((0,.9,1.16));n=96;v=[];F=[]
    for j in range(n):
        a=2*pi*j/n;v+=[(C.x+R*math.cos(a),C.y,C.z+R*math.sin(a))];q=max(abs(math.cos(a))/4,abs(math.sin(a))/2.9);v+=[(C.x+math.cos(a)/q,C.y,C.z+math.sin(a)/q)]
    for j in range(n):k=(j+1)%n;F.append((2*j,2*k,2*k+1,2*j+1))
    mesh('wall',v,F,wl,False)
    # restaurant kitchen beyond
    ti=mat('tile',(.55,.50,.44),.2,coat=.5);gr=mat('grt',(.12,.10,.08),.9);box('bk',(6,.1,4),gr,(0,4.6,1.6),bevel=0)
    for i in range(26):
        for j in range(12):box('t',(.19,.02,.09),ti,(-2.5+i*.2+(j%2)*.1,4.54,.95+j*.1),bevel=.004)
    st=mat('ste',(.6,.6,.62),.22,metal=1,bump=(300,.05,.0004));box('cn',(5,.8,.06),st,(0,4.0,.92),bevel=.01);box('cb',(5,.7,.86),mat('cb8',(.03,.03,.032),.4,metal=.6),(0,4.05,.45),bevel=.01);box('hd',(3.4,.8,.5),st,(0,4.1,2.35),bevel=.03)
    for x in(-1.0,-.3,.4,1.1):b,_=burger(None,.13);b.location=(x,3.8,.95)
    for x in(-1.35,-.65,.05,.75,1.45):lathe('pd',[(.01,.0),(.05,-.02),(.15,-.16),(.145,-.16),(.045,-.025),(.01,-.01)],mat('pdm',ORANGE,.35,coat=.5),40,None).location=(x,3.3,2.02);sphere('pb',.05,emis('pb',(1,.66,.34),30),None,12,16).location=(x,3.3,1.87);point((x,3.3,1.80),26,(1,.66,.36),.05)
    box('f2',(5,3.6,.03),mat('fk',(.20,.17,.14),.25,coat=.3),(0,2.9,-.01),bevel=0)
    ringm=emis('rm8',(1,.26,.03),13);rnd=random.Random(4)
    for k in range(7):tube('r',[(C.x+(R+.012*k+.035*nz((math.cos(a)*2,math.sin(a)*2,k*3),1.5,k))*math.cos(a),C.y-.04-.02*k*0+.03*nz((math.cos(a)*2,math.sin(a)*2,k),2,k+5),C.z+(R+.012*k+.035*nz((math.cos(a)*2,math.sin(a)*2,k*3),1.5,k))*math.sin(a)) for a in np.linspace(0,2*pi,90)[:-1]],.005+.004*(k%3),ringm,cyclic=True)
    sk=emis('sk8',(1,.45,.10),40);b0=sphere('sk',1,sk,None,6,8);b0.location=(0,0,-50)
    for i in range(210):a=rnd.uniform(0,6.28);q=R+abs(rnd.gauss(0,.13));e=rnd.uniform(.002,.006);inst(b0,(C.x+q*math.cos(a),C.y-.05-abs(rnd.gauss(0,.25)),C.z+q*math.sin(a)),(0,-a,0),1).scale=(e*.7,e*.7,e*rnd.uniform(1,5))
    for i in range(14):a=2*pi*i/14;point((C.x+R*.98*math.cos(a),C.y-.14,C.z+R*.98*math.sin(a)),7,(1,.30,.05),.05)
    cr,b,l,h=courier();cr.location=(0,.72,.02);cr.rotation_euler.z=-pi/2;area((-1.5,-2.6,2.6),(0,.5,1.1),.9,60,(1,.80,.58));armchair((-1.55,-.55,0),.75);armchair((1.62,-.35,0),-.8);camera((0,-4.6,1.35),(0,.6,1.22),40,6,(0,.3,1.1))
def p10():   # winter: rain outside, supper by the stove
    fn,o,d=reel08.home(None);fn(95);c=bpy.context.scene.camera;c.data.animation_data_clear();b,l,h=brand_box(.40);b.location=(.14,3.05,.02);b.rotation_euler.z=-.30;l.rotation_euler.x=-1.75;bg,_=burger(b,.085);bg.location=(-.08,0,h-.075);fr=fries(b);fr.location=(.10,0,h-.15);point((0,0,h+.05),2.4,(1,.62,.3),.04,b);smoke_card((.14,3.10,.75),.45,.55,(1,.72,.45),.5,4,4);area((-.6,1.6,1.5),(.1,3.0,.3),.4,16,(1,.80,.58))
    # window with rain behind
    for q in bpy.data.objects:
        if q.name.split('.')[0] in('pf','pc','dr','pn','kn','kr','dj'):q.hide_render=True
    box('fillw',(1.3,.165,2.4),bpy.data.materials['pl8'],(.11,5.0,1.2),bevel=0)
    gm=mat('nite',(.004,.006,.012),.7);box('wn',(1.0,.03,1.25),gm,(-.05,4.86,1.72),bevel=0);wd=bpy.data.materials['wood']
    for x in(-.55,-.05,.45):box('wf',(.055,.07,1.30),wd,(x,4.85,1.72),bevel=.008)
    for z in(1.08,1.72,2.36):box('wf',(1.05,.07,.055),wd,(-.05,4.85,z),bevel=.008)
    dm=bpy.data.materials['dm'];b0=sphere('wd2',1,mat('wd2',(1,1,1),.0,trans=1,ior=1.33,emit=(1,.62,.35),es=.6),None,12,16);b0.location=(0,0,-50);rnd=random.Random(3)
    for i in range(330):e=rnd.uniform(.0025,.0085);inst(b0,(rnd.uniform(-.52,.42),4.838,rnd.uniform(1.12,2.33)),(0,0,0),1).scale=(e,e*.5,e*rnd.uniform(1,3.2))
    for i in range(11):sphere('ob',rnd.uniform(.02,.045),emis('ob',(1,.42,.12),5),None,10,14).location=(rnd.uniform(-.5,.4),4.846,rnd.uniform(1.15,1.9));bpy.data.objects[-1].scale=(1,.01,1)
    c.location=(.02,.72,1.18);aim(c,(-.24,3.6,1.08));c.data.lens=36;c.data.dof.aperture_fstop=5;c.data.dof.focus_distance=2.3
def glow(R,stops,st,loc):
    """additive-looking radial corona card"""
    m=bpy.data.materials.new('cor');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;N.clear();o=N.new('ShaderNodeOutputMaterial');tc=N.new('ShaderNodeTexCoord');ln=N.new('ShaderNodeVectorMath');ln.operation='LENGTH';L.new(tc.outputs['Object'],ln.inputs[0]);d=N.new('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=R;L.new(ln.outputs['Value'],d.inputs[0]);nm=N.new('ShaderNodeVectorMath');nm.operation='NORMALIZE';L.new(tc.outputs['Object'],nm.inputs[0]);no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=5;no.inputs['Detail'].default_value=6;L.new(nm.outputs[0],no.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.3;mr.inputs[2].default_value=.7;mr.inputs[3].default_value=1.16;mr.inputs[4].default_value=.86;L.new(no.outputs[0],mr.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(d.outputs[0],mu.inputs[0]);L.new(mr.outputs[0],mu.inputs[1]);cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=stops[0][0];e[0].color=(*stops[0][1],1);e[1].position=1;e[1].color=(0,0,0,1)
    for p,c in stops[1:]:q=e.new(p);q.color=(*c,1)
    L.new(mu.outputs[0],cr.inputs[0]);em=N.new('ShaderNodeEmission');em.inputs[1].default_value=st;L.new(cr.outputs[0],em.inputs[0]);tr=N.new('ShaderNodeBsdfTransparent');ad=N.new('ShaderNodeAddShader');L.new(em.outputs[0],ad.inputs[0]);L.new(tr.outputs[0],ad.inputs[1]);L.new(ad.outputs[0],o.inputs[0]);n=96;ob=mesh('cor',[(R*math.cos(2*pi*j/n),R*math.sin(2*pi*j/n),0) for j in range(n)],[tuple(range(n))],m,False);ob.location=loc;ob.rotation_euler.x=pi/2;return ob
def p12():   # donut eclipse
    import posts;posts.stars(700,80,5);set_world((.10,.12,.24),.02);C=Vector((0,26,9.6));D=donut(None,(.030,.008,.003),.052,3);D.scale=(62,)*3;D.location=C;D.rotation_euler=(pi/2-.10,0,.0);Rd=.052*62
    glow(9.5,[(0,(1,.70,.36)),(.33,(1,.62,.26)),(.40,(1,.30,.05)),(.52,(.30,.05,.006)),(.72,(.055,.008,.001))],5,(C.x,29.5,C.z));area((0,32,9.6),(0,26,9.6),9,14000,(1,.50,.18));area((-7,12,16),tuple(C),3,1500,(1,.62,.36));area((5,33,7),(0,8,1),3,5200,(1,.50,.18))
    n=170;v=[];H=lambda x,y:.75*math.exp(-(x*x)/40-((y-7)**2)/10)+.35*nz((x,y,0),.10,3)*min(1,abs(x)/3)+.05*nz((x,y,0),.9,4)*min(1,abs(x)/2)+.012*nz((x,y,0),4,5)-.3
    for i in range(n+1):
        for j in range(n+1):x=(i/n-.5)*34;y=-1+j/n*30;v.append((x,y,H(x,y)))
    mesh('hl',v,grid_faces(n+1,n+1,wrap_k=False),mat('hil',rough=.75,noisecol=(3,[(.3,(.018,.014,.012)),(.7,(.05,.038,.03))]),bump=(14,.9,.05)),True)
    r,B=motorcycle();rider(r);r.location=(.1,7,(H(-.55,7)+H(.75,7))/2-.012);r.rotation_euler=(0,math.atan((H(-.55,7)-H(.75,7))/1.3),0)
    for q,e in(('drl',16),('beam',20)):B[q].node_tree.nodes['Emission'].inputs[1].default_value=e
    area((-3,3,3),(0,7,1.4),1.2,36,(.75,.75,1));camera((0,-1.2,1.35),(0,14,5.0),38,None)
PS={k:v for k,v in globals().items() if k[0]=='p' and k[1:].isdigit()}
if __name__=='__main__':
    n,sc,spp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);s=reset(int(1080*sc),int(1350*sc),spp,False,exposure=.1);PS[n]();s.cycles.adaptive_threshold=.02;s.cycles.denoising_prefilter='ACCURATE';s.cycles.denoising_quality='HIGH';render(P+(f'stills/p_{n}.png' if sc<1 else f'frames/hi_{n}.png'))
