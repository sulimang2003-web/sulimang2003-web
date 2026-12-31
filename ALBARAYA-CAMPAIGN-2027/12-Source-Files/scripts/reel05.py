from food2 import *
from reel13 import lasers,E
def card(path,t,s,col,w=900,h=300):
    im=Image.new('RGB',(w,h),(6,7,7));d=ImageDraw.Draw(im);d.text((w/2,h*.38),t,font=font(110,800),fill=col,direction='rtl',anchor='mm');d.text((w/2,h*.76),s,font=font(46,500),fill=tuple(int(c*.7) for c in col),direction='rtl',anchor='mm');im.save(path)
card(TEX+'s0.png','البصمة','عم نتأكد…',(255,150,60));card(TEX+'s1.png','مقبولة','أهلاً بالمندوب',(90,255,150));card(TEX+'q0.png','مسح الخوذة','عم نتأكد…',(255,150,60));card(TEX+'q1.png','مسموح','البرايا',(90,255,150))
def vault():
    set_world((.4,.5,.6),.012);st=mat('stl',(.16,.165,.17),.34,metal=.95,bump=(3,.12,.01),rough_noise=(2,.22,.5,.35,.65));dk=mat('dk5',(.02,.021,.022),.45,metal=.7);fl=mat('fl5',(.03,.031,.032),.16,coat=.3,bump=(1.2,.03,.01));mesh('f',[(-6,-10,0),(6,-10,0),(6,10,0),(-6,10,0)],[(0,1,2,3)],fl,False)
    for x in(-1,1):
        box('w',(.3,20,4),dk,(x*2.3,0,2),bevel=0)
        for y in range(-8,9):
            for z in range(4):box('dep',(.10,.92,.88),st,(x*2.13,y,.5+z*.95),bevel=.018);lathe('kn',[(.001,.0),(.05,.0),(.055,.02),(.045,.045),(.001,.05)],dk,24,None,axis='x').location=(x*2.08-(.05 if x>0 else 0),y+.25,.5+z*.95)
        box('ls',(.03,20,.05),emis('ls5',(1,.42,.12),7),(x*2.05,0,3.98),bevel=0);area((x*1.9,0,3.9),(0,0,.5),.2,240,(1,.55,.25),sy=16)
    box('bk',(5,.3,4.4),dk,(0,5,2.2),bevel=0);v=empty('vd',(0,4.8,1.75));lathe('vdr',[(.001,.0),(1.05,.0),(1.10,.05),(1.3,.05),(1.42,.0),(1.5,-.1),(1.5,-.2)],st,96,v,axis='y').scale=(1,-1,1)
    for i in range(12):a=i*pi/6;lathe('bo',[(.001,.0),(.07,.0),(.075,.05),(.06,.07),(.001,.07)],st,24,v,axis='y').location=(1.2*math.cos(a),-.05,1.2*math.sin(a));bpy.data.objects[-1].scale=(1,-1,1)
    for i in range(3):a=i*pi/3;tube('sp',[(-.5*math.cos(a),-.25,-.5*math.sin(a)),(.5*math.cos(a),-.25,.5*math.sin(a))],.03,st,v,smooth=False)
    tube('rm',[(.5*math.cos(a),-.25,.5*math.sin(a)) for a in np.linspace(0,2*pi,13)[:-1]],.035,st,v,cyclic=True);box('ce',(5,20,.1),dk,(0,0,4.05),bevel=0);return v
def pedestal():
    m=mat('pd5',(.03,.031,.033),.25,metal=.8,coat=.3);lathe('pd',[(.001,.9),(.42,.9),(.44,.88),(.44,.84),(.34,.80),(.30,.10),(.40,.04),(.42,0)],m,8,None,smooth=False);g=lathe('rl',[(.425,.872),(.446,.872),(.446,.860),(.425,.860)],emis('rl',(1,.30,.05),12),64,None,closed=True);return g
def case():
    r=empty('case',(0,0,.90));b=mat('cb5',(.016,.016,.017),.38,coat=.35,bump=(700,.25,.0004));a=mat('ca5',(.55,.55,.56),.22,metal=1);W,D,H=.60,.42,.20;v=mat('vel5',(.030,.008,.006),.9,sheen=.4,bump=(300,.4,.0006))
    for x,y,sx,sy in((0,-D/2,W,.012),(0,D/2,W,.012),(-W/2,0,.012,D),(W/2,0,.012,D)):box('cs',(sx+.012,sy+.012 if sy<.1 else sy,H),b,(x,y,H/2),bevel=.005,parent=r)
    box('cf',(W,D,.012),b,(0,0,.006),bevel=.002,parent=r);box('lin',(W-.02,D-.02,.05),v,(0,0,.032),bevel=.006,parent=r);lid=empty('cl',(0,D/2,H),r);box('lt',(W+.012,D+.012,.05),b,(0,-D/2,.028),bevel=.014,seg=5,parent=lid);box('lv',(W-.03,D-.03,.012),v,(0,-D/2,.0),bevel=.004,parent=lid)
    for q in(lid,):box('rm',(W+.016,D+.016,.006),a,(0,-D/2,.004),bevel=.001,parent=q)
    decal('logo_orange.png',.20,decal_mat('logo_orange.png',emit=.35),(0,-D/2,.0545),(0,0,0),lid);dl=decal('logo_orange.png',.17,decal_mat('logo_orange.png',emit=.4),(0,-D/2,-.0075),(pi,0,0),lid);L=[]
    for x in(-.17,.17):k=box('lk',(.055,.012,.045),a,(x,-D/2-.011,H-.012),bevel=.003,parent=r);k2=box('ll',(.03,.006,.030),emis('ll%d'%(x>0),(1,.05,.02),12),(x,-D/2-.019,H-.012),bevel=.002,parent=r);L.append((k,k2))
    h=limb([(-.07,-D/2-.01,.045),(-.07,-D/2-.045,.045),(0,-D/2-.055,.045),(.07,-D/2-.045,.045),(.07,-D/2-.01,.045)],[.008,.009,.010,.009,.008],b,r);return r,lid,L
def vlt(s):
    v=vault();pedestal();r,lid,L=case();lz,le=lasers();spot((0,-.3,3.9),(0,0,.95),1300,(1,.86,.66),26,.4,.05);area((-1.2,-1.6,1.9),(0,0,1),.6,60,(1,.8,.6));c=camera((0,-5,1),(0,0,1),28,4,(0,0,1));smoke_card((0,2.0,1.7),5,3.6,(1,.5,.22),.10,5,2)
    def fn(f):t=ss(-10,84,f);v.rotation_euler.y=.3*ss(0,40,f);cam_set(c,(lerp(.55,-.10,t),lerp(-4.6,-1.75,t),lerp(.45,1.45,t)),(0,0,lerp(1.25,1.02,t)),lerp(.10,0,t),(0,0,1),.01,f)
    return fn,[v,c],[(c.data.dof,'focus_distance')]
def sweep(o,a,b,f,f0,f1):o.location.z=lerp(a,b,.5-.5*math.cos(pi*min(max((f-f0)/(f1-f0),0),1)*2))
def finger(s):
    vault();m=mat('pn5',(.02,.021,.022),.3,metal=.7,coat=.4);box('pn',(.30,.04,.42),m,(0,0,1.2),bevel=.012);box('gl',(.17,.006,.22),mat('gl5',(.01,.02,.03),.05,coat=1),(0,-.021,1.12),bevel=.003);S=[pic(TEX+f's{i}.png',.24,(0,-.0215-i*.0004,1.34),(pi/2,0,0),2.2) for i in(0,1)];gm=emis('sc5',(1,.40,.08),30);ln=box('ln',(.168,.003,.0025),gm,(0,-.026,1.2),bevel=0);pt=point((0,-.06,1.14),.7,(1,.45,.12),.03)
    # fingerprint ridges glow
    g=glove(mat('gk',(.013,.013,.014),.6,bump=(300,.4,.001)),None,(0,-.30,1.10),(0,0,0),1.0,.05);g.rotation_euler=Matrix(((0,-1,0),(0,0,-1),(1,0,0))).to_euler();wrs=empty('wr');limb([(0,-.052,1.03),(0,-.10,.90),(0,-.34,.62)],[.045,.06,.07],mat('sl5',(.012,.012,.013),.6,bump=(35,.6,.012)),wrs,wr=.006);area((-.6,-.8,1.9),(0,-.1,1.15),.3,16,(1,.82,.6));area((.7,-.3,1.3),(0,-.1,1.15),.2,9,(1,.4,.1),sy=.7);c=camera((.5,-.6,1.4),(0,0,1.2),45,3,(0,-.02,1.15));P0=Vector((0,-.050,1.085))
    def fn(f):
        k=ss(0,8,f);q=Vector((0,-.10*(1-k),-.03*(1-k)));g.location=P0+q;wrs.location=q;sweep(ln,1.02,1.22,f,9,26);ok=f>=26;S[0].scale=(1e-4 if ok else 1,)*3;S[1].scale=(1 if ok else 1e-4,)*3;E(gm).default_value=30*(.7+.3*math.sin(f*.9));pt.data.energy=.7+.9*(f>9);cam_set(c,(.46-.002*f,-.62+.002*f,1.37),(.0,-.04,1.205),0,(0,-.03,1.2),.002,f)
    return fn,[g,wrs,ln,c]+S,[(E(gm),'default_value'),(pt.data,'energy'),(c.data.dof,'focus_distance')]
def helmet(s):
    vault();r=rider(None);r.location=(0,0,.05);r.rotation_euler.z=-pi/2+.28;m=emis('sh',(1,.36,.07),34);ln=box('ln',(.42,.004,.004),m,(0,-.42,1.6),bevel=0);pl=area((0,-.75,1.62),(0,0,1.65),.40,5,(1,.42,.10),sy=.008);area((-.8,-1.1,2.1),(0,0,1.6),.4,20,(1,.85,.68));area((.9,.5,1.9),(0,0,1.6),.2,34,(1,.45,.14),sy=1);S=[pic(TEX+f'q{i}.png',.19,(-.01,-.44-i*.001,1.40),(pi/2,0,0),2.0) for i in(0,1)];c=camera((0,-1.1,1.65),(0,0,1.62),62,3.2,(0,-.14,1.65))
    def fn(f):
        sweep(ln,1.52,1.80,f,4,25);pl.location.z=ln.location.z;ok=f>=26;S[0].scale=(1e-4 if ok else 1,)*3;S[1].scale=(1 if ok else 1e-4,)*3;ln.scale=(1 if not ok else 1e-4,)*3;pl.data.energy=5*(not ok);cam_set(c,(.12-.003*f,-1.35+.004*f,1.63),(0,0,1.60),0,(0,-.16,1.62),.002,f)
    return fn,[ln,pl,c]+S,[(pl.data,'energy'),(c.data.dof,'focus_distance')]
def opening(s):
    v=vault();pedestal();r,lid,L=case();k,z=cake(-.36,.36,.105,seed=5);k.parent=r;k.rotation_euler.z=-pi/2+.75;k.location=(-.03,.045,.068);p=plate(.095,r,False);p.location=(0,0,.058);sd=box('std',(.24,.20,.012),bpy.data.materials['ca5'],(0,0,.052),bevel=.004,parent=r);go=point((0,-.12,1.14),0,(1,.62,.24),.06);sp=spot((0,-.3,3.9),(0,0,.95),520,(1,.86,.66),24,.4,.05);area((-1.0,-1.2,1.8),(0,0,1),.4,22,(1,.84,.64));area((.9,.8,1.5),(0,0,1.05),.25,22,(1,.5,.18),sy=.8);sm,mp=smoke_card((0,.10,1.28),.8,.6,(1,.62,.30),0,3,2.4);mu=[n for n in sm.data.materials[0].node_tree.nodes if n.type=='MATH' and not n.inputs[1].is_linked][0].inputs[1];c=camera((0,-1,1.2),(0,0,1),42,3.6,(0,-.1,1.0));lm=[E(q.data.materials[0]) for _,q in L]
    def fn(f):
        for i,((a,b),t) in enumerate(zip(L,(12,24))):q=ease_out(t,t+4,f);a.rotation_euler.x=b.rotation_euler.x=.9*q;a.location.z=.188+.006*q;b.location.z=.188-.004*q;lm[i].default_value=12*(1-q)
        u=.125*ss(62,100,f);k.location.z=.068+u;p.location.z=.058+u;sd.location.z=.052+u;op=ss(36,68,f);lid.rotation_euler.x=-1.62*op;go.data.energy=16*ss(38,50,f)*(1-.72*ss(60,96,f));mu.default_value=1.1*ss(40,56,f)*(1-ss(80,120,f));t=ss(26,100,f);cam_set(c,lerp((.10,-1.02,1.24),(.18,-1.22,1.46),t),lerp((.0,-.1,1.02),(0,.02,1.17),t),0,lerp((0,-.22,1.08),(0,-.06,1.16),ss(40,70,f)),.003,f)
    return fn,[lid,k,p,sd,c]+[x for q in L for x in q],[(go.data,'energy'),(mu,'default_value'),(c.data.dof,'focus_distance')]+[(q,'default_value') for q in lm]
R={'vlt':(vlt,82),'finger':(finger,36),'helmet':(helmet,38),'open':(opening,146)}
if __name__=='__main__':run(R,'r05',None)
