"""REEL 03 additions: helmet macro, buckle click, side tracking, hero with rider"""
from kit4 import *
import reel03
def setE(m,v):m.node_tree.nodes['Emission'].inputs[1].default_value=v
def helm(s):
    H=helmet(None,(0,0,0));l=area((1,-1,.8),(0,0,0),.10,20,(1,.95,.88),sy=1.3);area((-.7,.8,.5),(0,0,0),.25,26,(1,.36,.08),sy=1.2);area((1.3,-.9,-.55),(0,0,0),1.1,7,(1,.40,.10),sy=.25).visible_glossy=False;area((.2,-1.3,.9),(0,0,.05),.8,14,(1,.80,.62),sy=.25).visible_glossy=False;q=smoke_card((2.6,-1.6,.25),6,1.9,(1,.36,.10),.55,7,1.1,(pi/2,0,1.02))[0];q.visible_glossy=True;smoke_card((2.7,-1.7,-.9),6,1.0,(1,.62,.35),.35,3,2,(pi/2,0,1.02));area((.2,.9,.7),(0,0,0),.25,8,(.6,.75,1),sy=1);smoke_card((-.9,.6,0),3,2,(1,.42,.14),.10,4,3,(pi/2,0,-1.0))
    # town lights reflected in the visor
    rnd=random.Random(2)
    for i in range(46):o=sphere('bk',.012,emis('bk',(1,.55,.22),26),None,8,10);a=rnd.uniform(-1.3,.9);o.location=(1.6*math.cos(a),1.6*math.sin(a)-.2,rnd.uniform(-.28,.10));o.visible_camera=False
    c=camera((.6,-.4,0),(0,0,0),85,3.4,(.13,-.06,.0))
    def fn(f):
        t=f/44;l.location=lerp((.9,.55,.75),(.35,-1.1,.55),ss(0,1,t));aim(l,(.05,0,.03));a=lerp(-.38,-.86,ss(-.2,1.1,t));cam_set(c,(1.02*math.cos(a),1.02*math.sin(a),lerp(-.05,.10,t)),(.035,-.0,lerp(.0,.022,t)),0,(.10,-.08,.02),.002,f)
    return fn,[c,l],[(c.data.dof,'focus_distance')]
def click(s):
    """gloved hand presses the lid shut and snaps the buckle"""
    studio_floor(.12);b,l,h=brand_box(.42);uni();M=bpy.data.materials;e=empty('hnd');glove(M['ug'],e,(0,0,0),(0,.15,pi/2),1.12,.42);limb([(0,-.04,.004),(.02,-.20,.05),(.05,-.55,.20)],[.042,.055,.07],M['uj'],e,wr=.005,k=40);limb([(.004,-.10,.02),(.008,-.125,.028)],[.0525,.0545],M['ur'],e,n=8)
    k=area((-1.0,-1.0,1.5),(0,-.2,.4),.4,16,(1,.93,.85));area((1.2,.4,1.0),(0,0,.4),.3,40,(1,.42,.12),sy=1.2);area((-.9,.9,.9),(0,0,.4),.3,26,(1,.60,.3),sy=1.2);sw=area((-1.4,-1.4,.6),(0,-.2,.3),.10,0,(1,.96,.9),sy=1.2);smoke_card((0,1.5,.5),4,2.4,(1,.42,.13),.12,4,3);gl=point((0,0,.2),10,(1,.62,.3),.08)
    c=camera((.3,-1,.7),(0,-.2,.4),55,3.6,(0,-.2,.4))
    def fn(f):
        q=ss(4,17,f)**1.5;l.rotation_euler.x=-.95*(1-q)-.05*math.sin(pi*min(max((f-17)/5,0),1));gl.data.energy=9*(1-q);A=-l.rotation_euler.x
        ed=Vector((0,.21-.42*math.cos(A),h+.035+.42*math.sin(A)));off=ss(24,38,f);press=.012*math.exp(-((f-18)/2.0)**2);e.location=ed+Vector((.015+.05*off,-.015-.45*off,.030-press+.16*off));e.rotation_euler=(-A*.7-.10*off,0,0)
        sw.location=lerp((-1.5,-1.0,.5),(1.3,-1.2,.6),ss(24,52,f));aim(sw,(0,-.2,.25));sw.data.energy=9*ss(22,28,f);t=ss(0,56,f);cam_set(c,lerp((.62,-1.45,.95),(-.10,-1.12,.42),t),lerp((.0,-.05,.45),(0,-.05,.235),t),0,(0,-.21,.30),.004+.02*math.exp(-max(f-18,0)/2)*(f>=18),f*2)
    return fn,[l,e,c,sw],[(gl.data,'energy'),(sw.data,'energy'),(c.data.dof,'focus_distance')]
def track(s):
    """low side tracking along the lit street"""
    street(seed=6);r,B=motorcycle();rider(r);r.rotation_euler.z=pi/2;setE(B['drl'],16);setE(B['beam'],45);hs=spot((.62,0,.87),(8,0,.2),1100,(1,.84,.62),46,.6,.05);hs.parent=r;area((0,18,4),(0,1,1),1.8,520,(1,.45,.14));bg=smoke_card((0,24,2.4),14,8,(1,.42,.12),.09,3,2);k=area((1.6,0,2.2),(0,0,.8),.7,42,(1,.82,.62));k2=area((1.8,-1.6,1.0),(0,0,.7),.3,30,(1,.42,.12),sy=1.2)
    c=camera((2.2,0,.7),(0,0,.8),34,3.2,(0,0,.8))
    def fn(f):
        y=.40*f-2+.0026*max(f-26,0)**2;r.location=(0,y,0);w=-y/.31;B['fw'].rotation_euler.y=-w;B['rw'].rotation_euler.y=-w;k.location=(1.6,y-.2,2.2);k2.location=(1.8,y-1.5,1.0);t=ss(0,56,f);a=lerp(1.25,.30,t);d=lerp(2.9,3.3,t);cam_set(c,(d*math.sin(a),y+lerp(.5,.2,t)+d*math.cos(a)*1.0,lerp(.42,.75,t)),(0,y+.05,lerp(.80,.86,t)),.03*math.sin(f*.2),(0.2,y,.9),.02,f*1.5)
    return fn,[r,B['fw'],B['rw'],c,k,k2],[(c.data.dof,'focus_distance')]
def hero(s):
    r,B=motorcycle();studio_floor();fn,o,d=reel03.hero(s,r,B);rider(r);area((.8,-2.6,2.3),(0,0,1.1),.8,60,(1,.90,.80));area((-1.5,-2.8,1.0),(0,0,.7),.4,40,(1,.45,.14),sy=1.6);return fn,o,d
def mac(n):
    def f(s):r,B=motorcycle();studio_floor();return reel03.R[n][0](s,r,B)
    return f
def heroc(s):
    """hero, wider framing that keeps the helmet in frame"""
    fn,o,d=hero(s);c=bpy.context.scene.camera
    def g(f):fn(f);az=1.05-.55*ss(0,150,f);q=lerp(4.0,4.9,ss(0,110,f));cam_set(c,(q*math.sin(az),-q*math.cos(az),lerp(.35,.95,ss(0,150,f))),(-.08,0,1.02),0,(.2,-.15,.9),.012,f)
    return g,o,d
R={'helm':(helm,46),'click':(click,58),'track':(track,58),'hero':(heroc,150),'ign':(mac('ign'),40),'wheel':(mac('wheel'),30),'tank':(mac('tank'),30),'eng':(mac('eng'),30)}
