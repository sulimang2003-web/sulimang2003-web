from kit2 import *
def plaque(path,a,b):
    im=Image.new('RGB',(900,360),(150,98,40));d=ImageDraw.Draw(im);d.rectangle((22,22,878,338),outline=(60,32,10),width=5);d.text((450,130),a,font=font(98,800),fill=(38,18,6),direction='rtl',anchor='mm');d.text((450,250),b,font=font(56,600),fill=(38,18,6),direction='rtl',anchor='mm');im.save(path)
plaque(TEX+'p1.png','برغر دبل','مقتنيات أبو أحمد، الطابق التالت');plaque(TEX+'p2.png','دونات بالشوكولا','مقتنيات أم سامر');plaque(TEX+'p3.png','بيتزا على قماش','مقتنيات شلة السهرة')
def frame(parent,W,H,loc,rz,inner=True):
    g=empty('fr',loc,parent);g.rotation_euler.z=rz;go=mat('gilt',(.62,.33,.08),.30,metal=1,noisecol=(8,[(.3,(.40,.19,.04)),(.7,(.75,.44,.13))]),bump=(38,.6,.01));dk=mat('cv',(.018,.008,.006),.8,bump=(90,.4,.002));box('cv',(W,.02,H),dk,(0,0,0),bevel=0,parent=g)
    pr=[(0,0),(.02,-.05),(.05,-.055),(.07,-.03),(.10,-.075),(.14,-.085),(.165,-.05),(.18,0)]
    for i in range(4):
        a=[(-1,-1),(1,-1),(1,1),(-1,1)][i];b=[(-1,-1),(1,-1),(1,1),(-1,1)][(i+1)%4];v=[]
        for c in(a,b):
            for o,d in pr:v.append((c[0]*(W/2+o),d,c[1]*(H/2+o)))
        n=len(pr);mesh('fb',v,[(j,j+1,n+j+1,n+j) for j in range(n-1)],go,False,g)
    for sx in(-1,1):
        for sz in(-1,1):
            for k in range(5):a=k*1.2566;o=leafmesh(go,g,.13);o.location=(sx*(W/2+.09)+.06*math.cos(a),-.09,sz*(H/2+.09)+.06*math.sin(a));o.rotation_euler=(pi/2,0,a);o.rotation_mode='XYZ'
    return g
def hall(s):
    set_world((1,.55,.3),.012)
    for y in(-4,0,4):area((0,y,5.2),(0,y,0),1.4,90,(1,.74,.48))
    for x in(-1,1):area((x*2.6,0,5.0),(x*3.3,0,2.4),.25,420,(1,.62,.30),sy=20)
    fl=mat('marb',rough=.10,coat=.3,noisecol=(.9,[(.42,(.012,.010,.010)),(.5,(.05,.04,.035)),(.53,(.012,.010,.010))]),bump=(1.1,.03,.01));mesh('f',[(-9,-14,0),(9,-14,0),(9,14,0),(-9,14,0)],[(0,1,2,3)],fl,False);inl=mat('brs',(.62,.35,.10),.28,metal=1)
    for x in(-1.6,1.6):box('in',(.03,24,.004),inl,(x,0,.002),bevel=0)
    wl=mat('wall',rough=.75,noisecol=(3,[(.3,(.10,.018,.014)),(.7,(.17,.034,.024))]),bump=(120,.25,.002));tr=mat('trim',(.10,.055,.03),.4,coat=.3)
    for x in(-1,1):
        box('w',(.2,26,6),wl,(x*3.3,0,3),bevel=0);box('sk',(.08,26,.3),tr,(x*3.17,0,.15),bevel=.02);box('dd',(.06,26,.08),tr,(x*3.18,0,1.05),bevel=.02);box('cr',(.25,26,.3),tr,(x*3.1,0,5.1),bevel=.06)
        for y in range(-6,8,3):lathe('col',[(.20,0),(.22,.08),(.17,.2),(.155,.4),(.14,4.3),(.19,4.5),(.21,4.7)],tr,48).location=(x*3.02,y+1.5,.3)
    box('bk',(7,.2,6),wl,(0,6.2,3),bevel=0);box('ce',(7,26,.2),mat('ce',(.02,.012,.010),.8),(0,0,5.4),bevel=0)
def ropes(ys=(-1.9,-.6)):
    b=mat('brass',(.75,.45,.14),.15,metal=1);v=mat('velv',(.22,.008,.010),.85,sheen=.8)
    for x in(-1,1):
        P_=[(x*.78,y) for y in(-3.4,-2.1,-.8)]
        for px,py in P_:lathe('sta',[(.001,.0),(.15,.0),(.15,.02),(.05,.045),(.018,.07),(.018,.88),(.03,.90),(.036,.93),(.001,.965)],b,40).location=(px,py,0)
        for a,c in zip(P_,P_[1:]):tube('rp',[(*a,.88),((a[0]+c[0])/2,(a[1]+c[1])/2,.66),(*c,.88)],.02,v)
def glass(ior=1.35):
    gm=bpy.data.materials.new('gl');gm.use_nodes=True;t=gm.node_tree;N=t.nodes;N.clear();g=N.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.0;tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');fr=N.new('ShaderNodeFresnel');fr.inputs[0].default_value=ior;o=N.new('ShaderNodeOutputMaterial');t.links.new(fr.outputs[0],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(g.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0])
    return gm
def vitrine(food,w=.62):
    """box hides inside marble cladding; its lid is the cap of the glass case."""
    r=empty('vit');mb=mat('ped',rough=.14,coat=.4,noisecol=(3.5,[(.42,(.018,.016,.016)),(.5,(.20,.15,.11)),(.53,(.018,.016,.016))]));br=mat('brass2',(.75,.45,.14),.2,metal=1);box('base',(.86,.86,.34),mb,(0,0,.17),bevel=.012,parent=r);b,lid,h=brand_box(w,r);b.location.z=.34;C=[]
    for i in range(4):a=i*pi/2;q=box('cl',(w+.075,.03,h+.02),mb,(math.sin(a)*(w/2+.024),-math.cos(a)*(w/2+.024),.34+h/2),(0,0,a),.004,parent=r);C.append(q)
    tb=box('table',(w*.88,w*.88,.03),mat('velv2',(.02,.006,.006),.9,sheen=.6),(0,0,h*.985),bevel=.004,parent=b);gm=glass()
    H=.62;G=empty('glass',parent=b)
    for a in range(4):q=a*pi/2;W=w*.94;x=box('g',(W,.004,H),gm,(math.sin(q)*W/2,-math.cos(q)*W/2,h+H/2),(0,0,q),0,parent=G);x.visible_shadow=False;tube('ge',[(math.sin(q+pi/4)*W*.7071,-math.cos(q+pi/4)*W*.7071,h),(math.sin(q+pi/4)*W*.7071,-math.cos(q+pi/4)*W*.7071,h+H)],.0035,br,G,smooth=False)
    lid.location.z=h+H;pl=pic(TEX+'p1.png',.36,(0,-.4325,.20),(pi/2,0,0),0,r,.35);pl.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.2
    food.parent=b;food.location=(0,0,h+.015);return r,b,lid,G,C,tb,h,H
def lasers():
    m=emis('lz',(1,.012,.006),7);o=[]
    for a,b in [((-1.0,-.62,.25),(1.0,-.62,1.5)),((-1.0,-.62,1.55),(1.0,-.62,.5)),((-1.0,-.70,.95),(1.0,-.70,1.02)),((-.72,-1,1.75),(-.72,1,.35)),((.72,-1,.4),(.72,1,1.7)),((-1.0,.6,.6),(1.0,.6,1.7))]:o.append(tube('lz',[a,b],.0022,m,smooth=False))
    return o,E(m)
E=lambda m:m.node_tree.nodes['Emission'].inputs[1]
def rig(food_x=0):
    sp=spot((0,-.55,4.9),(0,0,1.0),1500,(1,.80,.52),24,.35,.06);area((-1.5,-2.4,2.4),(0,0,1.1),.8,60,(1,.80,.58));area((1.6,1.3,2.3),(0,0,1.1),.5,60,(1,.5,.18),sy=1.6);return sp
def walls():
    for x in(-1,1):
        for y in(1.0,4.0,-2.0):
            g=frame(None,1.05,1.05,(x*3.12,y,2.25),-x*pi/2);k=int(y)%3;o=pizza(g,.155,seed=int(y)+9) if k!=1 else donut(g);o.scale=(2.9,)*3 if k!=1 else (7,)*3;o.rotation_euler=(pi/2,y,0);o.location=(0,-.03,0);spot((x*1.7,y,4.6),(x*3.1,y,2.2),220,(1,.75,.45),34,.5,.05)
    g=frame(None,1.7,1.7,(0,6.02,2.5),0);o=pizza(g,.16,seed=21);o.scale=(4.6,)*3;o.rotation_euler=(pi/2,.4,0);o.location=(0,-.03,0);spot((0,4.0,4.8),(0,6,2.5),420,(1,.75,.45),36,.5,.05)
def dolly(s):
    hall(s);ropes();walls();bg,L=burger();bg.scale=(1.95,)*3;V=vitrine(bg);lz,le=lasers();rig();c=camera((0,-6,1.4),(0,0,1.2),29,4,(0,0,1.1));sm=smoke_card((0,2.5,2.4),6,4.5,(1,.6,.3),.07,3,2)
    def fn(f):
        bg.rotation_euler.z=.4+f*.008;t=ss(-12,84,f);le.default_value=7 if f not in(6,7,10) else 1.5;cam_set(c,(lerp(-.35,0,t),lerp(-5.2,-2.3,t),lerp(1.05,1.32,t)),(0,0,lerp(1.42,1.30,t)),0,(0,0,1.15),.008,f)
    return fn,[bg,c],[(le,'default_value'),(c.data.dof,'focus_distance')]
def donuts(s):
    hall(s);r=empty('pd');mb=mat('ped2',rough=.14,coat=.4,noisecol=(3.5,[(.42,(.018,.016,.016)),(.5,(.20,.15,.11)),(.53,(.018,.016,.016))]));box('p',(.5,.5,1.0),mb,(0,0,.5),bevel=.01);q=mat('cush',(.11,.004,.006),.85,sheen=.12,bump=(200,.3,.0008));o=box('cu',(.30,.30,.07),q,(0,0,1.035),bevel=.034,seg=8);d=donut();d.scale=(1.75,)*3;d.location=(0,.01,1.135);d.rotation_euler=(.35,0,0)
    dm=lathe('dome',[(.19,0),(.19,.12)]+[(.19*math.cos(q),.14+.20*math.sin(q)) for q in np.linspace(.05,1.565,28)],glass(1.10),96,r,sharp=0);dm.location=(0,0,1.0);dm.visible_shadow=False;lathe('rm',[(.185,-.004),(.20,0),(.20,.014),(.185,.018)],mat('b3',(.75,.45,.14),.2,metal=1),80,r,closed=True).location=(0,0,1.0);pl=pic(TEX+'p2.png',.24,(0,-.2515,.86),rough=.35)
    spot((0,-.5,3.6),(0,0,1.1),420,(1,.80,.52),22,.4,.05);area((-.8,-1.0,1.7),(0,0,1.1),.35,16,(1,.82,.6));area((.8,.7,1.6),(0,0,1.1),.3,18,(1,.5,.18),sy=.9);g=frame(None,1.7,1.7,(0,6.02,2.0),0);z=pizza(g,.16);z.scale=(4.6,)*3;z.rotation_euler=(pi/2,0,0);spot((0,4,4.6),(0,6,2),420,(1,.75,.45),36,.5);c=camera((0,-1,1.2),(0,0,1.1),62,3.2,(0,-.05,1.12))
    def fn(f):a=lerp(-.55,.30,f/44);cam_set(c,(1.12*math.sin(a),-1.12*math.cos(a),1.26),(0,0,1.075),0,(.04*math.sin(a),-.06,1.13),.003,f)
    return fn,[c],[(c.data.dof,'focus_distance')]
def paint(s):
    hall(s);g=frame(None,1.7,1.7,(0,6.02,2.2),0);z=pizza(g,.16,seed=21);z.scale=(5.0,)*3;z.rotation_euler=(pi/2,.4,0);z.location=(0,-.03,0);spot((0,3.6,4.9),(0,6,2.2),800,(1,.78,.48),34,.4,.05);area((-2.4,4.2,2.6),(0,6,2.2),.5,60,(1,.6,.25),sy=2);pl=pic(TEX+'p3.png',.42,(0,6.09,1.02),rough=.35);c=camera((0,2,2),(0,6,2.2),45,5,(0,6,2.2))
    def fn(f):t=f/44;cam_set(c,(lerp(-1.5,-.5,t),lerp(1.7,1.1,t),lerp(1.55,1.75,t)),(lerp(-.05,.0,t),6,lerp(2.12,2.0,t)),0,(0,5.95,2.1),.004,f)
    return fn,[c],[(c.data.dof,'focus_distance')]
def reveal(s):
    hall(s);ropes();walls();bg,L=burger();bg.scale=(1.95,)*3;r,b,lid,G,C,tb,h,H=vitrine(bg);lz,le=lasers();sp=rig();c=camera((0,-3,1.4),(0,0,1.2),40,4,(0,0,1.1));z0=[q.location.z for q in C];A,B_,D=30,46,66;gl=point((0,0,h*.6),0,(1,.45,.1),.1,b)
    def fn(f):
        le.default_value=7*(1-ss(22,24,f))+(12 if f in(25,27) else 0)*0;dn=ss(A,A+16,f)
        for q in lz:q.scale=(1 if f<24 else 1e-4,)*3
        for q,z in zip(C,z0):q.location.z=z-(h+.05)*dn
        k=ss(B_,B_+18,f);bg.location.z=h+.015-(h-.10)*k;tb.location.z=h*.985-(h-.10)*k;g=ss(D,D+16,f)**1.5;G.location.z=-H*g*1.0;G.scale=(1,1,1);lid.location.z=h+H*(1-g);gl.data.energy=26*k*(1-ss(D+8,D+16,f));bg.rotation_euler.z=1.0+f*.008
        L_=D+16;sq=.02*math.exp(-max(f-L_,0)/4)*(f>=L_);b.scale=(1+sq,1+sq,1-sq*2);t=ss(0,28,f);u=ss(B_+4,D+24,f);cam_set(c,lerp(lerp((-.55,-1.55,.80),(-.30,-2.55,1.05),t),(.0,-3.15,.95),u),lerp(lerp((0,-.3,.46),(0,0,.95),t),(0,0,.98),u),0,lerp((0,-.43,.25),(0,-.1,.95),t),.006+sq,f)
    return fn,[bg,tb,b,lid,G,c]+C+lz,[(le,'default_value'),(gl.data,'energy'),(c.data.dof,'focus_distance')]
R={'dolly':(dolly,84),'donuts':(donuts,40),'paint':(paint,40),'reveal':(reveal,140)}
if __name__=='__main__':run(R,'r13',None)
