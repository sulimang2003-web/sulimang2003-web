from kit4 import *
def props(s):
    set_world((.2,.2,.25),.15);box('g',(8,8,.1),mat('g',(.03,.028,.026),.35),(0,0,-.05),bevel=0);area((-2,-2.5,3),(0,0,1),1.2,140,(1,.9,.8));area((2.5,1.5,2.4),(0,0,1),.8,160,(1,.55,.25));area((0,-4,1.5),(0,0,1),2,40)
    a,b,l,h=courier4('walk',.42,True);a.rotation_euler.z=pi/2+.35;a.location=(-.75,0,0);k,L=bundle();k.location=(.75,0,0);k.rotation_euler.z=-pi/2;c=camera((0,-6,1.3),(0,0,.95),70)
    q=bread();q.location=(0,-1.5,0)
    def fn(f):
        if f>5:k.location=(9,0,0);a.location=(0,0,0);a.rotation_euler.z=-pi/2-.4 if f>8 else pi/2+.35;q.location=(.0,-1.5,-3);cam_set(c,(0,-4.2,1.4),(0,0,1.0))
    return fn,[],[]
R={'props':(props,1)}
