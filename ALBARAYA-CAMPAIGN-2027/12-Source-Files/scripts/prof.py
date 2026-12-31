import sys;sys.argv=['x','a5','bread'];from lib import *;import importlib,time
s=reset(720,1280,9,True,exposure=.1);M=importlib.import_module('a5');fn,o,d=M.R['bread'][0](s);bake(fn,20,26,o,d)
import subprocess
for lab,f in [('base',lambda:0),('noden',lambda:setattr(s.cycles,'use_denoising',False)),('nosmoke',lambda:[setattr(q,'hide_render',True) for q in bpy.data.objects if q.name.startswith('smk')]),('noblur',lambda:setattr(s.render,'use_motion_blur',False))]:
    f();s.frame_set(22);t=time.time();s.render.filepath='/tmp/x.png';bpy.ops.render.render(write_still=True);t1=time.time();s.frame_set(23);bpy.ops.render.render(write_still=True);print('PROF',lab,round(t1-t,1),round(time.time()-t1,1),flush=True)
