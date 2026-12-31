"""python3 covers2.py NN scale spp : clean poster plate for each phase-2 reel (headline added in poster.py)"""
import sys,importlib;from lib import *
CV={'11':('land',158,.82,.13),'02':('door',94,.74,.20),'13':('reveal',134,.78,.19),'04':('giant',50,.72,.19),'05':('open',128,.78,.19),'07':('duel',56,.80,.12),'08':('ride',18,.80,.15),'09':('fly',140,.80,.17),'10':('open',112,.80,.13),'12':('fridge',60,.80,.19),'14':('table',56,.74,.20),'15':('zoom',122,.76,.20)}
if __name__=='__main__':
    n,sc,spp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);M=importlib.import_module('reel'+n);sh,f,k,y=CV[n];s=reset(int(1080*sc),int(1920*sc),spp,False,exposure=.1);fn,o,d=M.R[sh][0](s);fn(f);c=bpy.context.scene.camera.data;c.lens*=k;c.shift_y=y;s.cycles.adaptive_threshold=.02;s.cycles.denoising_prefilter='ACCURATE';s.cycles.denoising_quality='HIGH';render(P+(f'stills/c_{n}.png' if sc<1 else f'frames/hi_cover{n}.png'))
