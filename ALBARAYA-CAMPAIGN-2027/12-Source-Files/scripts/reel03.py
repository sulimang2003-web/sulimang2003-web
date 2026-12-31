import sys;from lib import *
def base(w=720,h=1280,spp=8,blur=True):
    s=reset(w,h,spp,blur); r,B=motorcycle(); fl=studio_floor(); return s,r,B
def setE(m,v): m.node_tree.nodes['Emission'].inputs[1].default_value=v
def einp(m): return m.node_tree.nodes['Emission'].inputs[1]
# S1 ignition: DRL ring flickers, then beam, straight into lens
def ign(s,r,B):
    rim1=area((-1.5,1.6,2),(.4,0,.8),.3,0,(1,.4,.1),sy=2.5); rim2=area((-1.5,-1.6,2),(.4,0,.8),.3,0,(1,.9,.8),sy=2.5); top=area((.9,0,2.6),(.5,0,.8),1.4,0,(1,.85,.7),sy=.2)
    smoke_card((-.8,0,1.0),4,3,(1,.45,.16),.10,2,2.5,(pi/2,0,pi/2)); cam=camera((2,0,.9),(.5,0,.86),70,2.8,(.55,0,.865))
    fl=[0,0,0,1,.1,.9,.2,0,.7,1]
    def fn(f):
        v=fl[f] if f<10 else 1; B_=ss(24,28,f); setE(B['drl'],16*v); setE(B['beam'],70*B_); q=.12*v+.88*ss(20,40,f); rim1.data.energy=55*q; rim2.data.energy=22*q; top.data.energy=16*q
        cam_set(cam,(1.75-.0085*f,.34-.006*f,.80+.0012*f),(.45,0,.875),0,(.55,0,.865),.004,f)
    return fn,[cam],[(l.data,'energy') for l in(rim1,rim2,top)]+[(einp(B['drl']),'default_value'),(einp(B['beam']),'default_value')]
def sweep(pos0,pos1,tgt,pw,col,sz=.15,sy=1.2): 
    l=area(pos0,tgt,sz,pw,col,sy=sy); return l,lambda t:(setattr(l,'location',lerp(pos0,pos1,t)),aim(l,tgt))
def macro(camA,camB,tA,tB,lens,fs,la,lb,lt,spin=0,foc=None,extra=None,pw=26):
    def mk(s,r,B):
        l,mv=sweep(la,lb,lt,pw,(1,.94,.86)); area((tA[0]-1.2,1.3,1.2),tA,.4,50,(1,.38,.09),sy=2); area((tA[0]+1.3,.9,.9),tA,.3,26,(1,.8,.6),sy=1.6); area((tA[0],-1.4,1.9),tA,1.2,8,(1,.9,.8),sy=.15); setE(B['drl'],10)
        cam=camera(camA,tA,lens,fs)
        def fn(f):
            t=f/32; mv(ss(-.1,1.05,t)); B['fw'].rotation_euler.y=f*spin; B['rw'].rotation_euler.y=f*spin
            if extra: extra(B,f)
            T=lerp(tA,tB,t); cam_set(cam,lerp(camA,camB,t),T,0,foc or T,.003,f)
        return fn,[cam,l,B['fw'],B['rw'],B['lid']],[]
    return mk
wheel=macro((1.12,-.88,.24),(.98,-.95,.40),(.72,-.05,.30),(.66,-.05,.33),70,4,(1.7,-1.2,.9),(-.1,-1.3,1.1),(.7,0,.31),spin=.115,foc=(.7,-.07,.31))
eng=macro((.42,-.80,.56),(.16,-.86,.46),(.12,-.08,.52),(.03,-.1,.42),70,4,(1.2,-1.1,1.1),(-.9,-1.1,.6),(.1,0,.45),foc=(.07,-.12,.46))
tank=macro((.62,-.66,1.16),(.40,-.78,1.06),(.15,-.1,.90),(.10,-.12,.89),70,3.5,(1.2,-.7,1.7),(-.7,-.9,1.5),(.12,0,.9),foc=(.13,-.165,.90),pw=18)
def lidx(B,f): B['lid'].rotation_euler.x=-.75*(1-ss(6,15,f)**2)-.05*math.sin(pi*min(max((f-15)/5,0),1))
boxs=macro((-.42,-1.12,1.34),(-.55,-1.08,1.22),(-.72,-.1,1.12),(-.74,-.12,1.11),62,4.5,(.4,-1.3,1.9),(-1.7,-1.3,1.5),(-.73,-.2,1.1),foc=(-.735,-.2,1.1),extra=lidx,pw=30)
def hero(s,r,B):
    k=area((0,-1.0,3.3),(0,0,.5),3.4,0,(1,.93,.85),sy=.3); a=area((-2.6,2.4,1.5),(-.1,0,.6),.4,0,(1,.34,.08),sy=2.6); b=area((2.6,2.2,1.6),(.2,0,.6),.4,0,(1,.94,.88),sy=2.6); fr=area((.6,-3.6,1.0),(0,0,.55),3,0,(1,.82,.66),sy=.35)
    smoke_card((-.2,2.6,.9),7,3.6,(1,.42,.14),.17,4,3); lowf,mp=smoke_card((.2,-1.25,.12),4.5,.8,(1,.6,.35),.05,7,3)
    # orange light portal behind the bike
    lathe('portal',[(1.12+.012*math.cos(q),.012*math.sin(q)) for q in np.linspace(0,2*pi,9)[:-1]],emis('por',(1,.24,.03),0),160,None,closed=True,axis='y').location=(-.78,1.5,.98); pm=bpy.data.materials['por']
    cam=camera((2,-4,1),(0,0,.6),50,5.6,(0,-.1,.6)); P0=Vector((0,0,0))
    def fn(f):
        on=ss(4,26,f); a.data.energy=130*on; b.data.energy=190*ss(14,40,f); k.data.energy=190*ss(22,60,f); fr.data.energy=26*ss(30,70,f); setE(pm,5*ss(82,96,f)*(1-.4*(82<f<96 and f%4<2))); setE(B['drl'],14); setE(B['beam'],30*ss(30,34,f)); mp.inputs['Location'].default_value.x=f*.006
        roll=ease_out(0,70,f,2); r.location.x=-1.1+1.1*roll; w=r.location.x/.31; B['fw'].rotation_euler.y=w; B['rw'].rotation_euler.y=w
        az=1.12-.62*ss(0,150,f)-.0008*f; d=lerp(4.3,5.5,ss(0,110,f)); cam_set(cam,(d*math.sin(az)+.0,-d*math.cos(az),lerp(.32,.95,ss(0,150,f))),(-.02+r.location.x*.6,0,.86),0,(r.location.x+.3,-.15,.7),.012,f)
    return fn,[cam,r,B['fw'],B['rw']],[(l.data,'energy') for l in(k,a,b,fr)]+[(einp(pm),'default_value'),(einp(B['beam']),'default_value'),(mp.inputs['Location'],'default_value'),(cam.data.dof,'focus_distance')]
R={'ign':(ign,40),'wheel':(wheel,30),'eng':(eng,30),'tank':(tank,30),'box':(boxs,30),'hero':(hero,152)}
def build(shot,**k):
    s,r,B=base(**k);return (s,)+tuple(R[shot][0](s,r,B))
if __name__=='__main__':
    shot=sys.argv[2]
    if sys.argv[1]=='still':
        s,fn,o,d=build(shot,w=360,h=640,spp=12,blur=False)
        for f in map(int,sys.argv[3:]): fn(f); render(P+f'stills/r3_{shot}_{f:03d}.png')
    else:
        s,fn,o,d=build(shot); bake(fn,0,R[shot][1],o,d); a,b=int(sys.argv[3]),int(sys.argv[4]); render(P+f'frames/r3_{shot}',range(a,b))
