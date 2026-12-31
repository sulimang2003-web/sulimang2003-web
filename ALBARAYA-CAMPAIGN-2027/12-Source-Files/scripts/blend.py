import sys,importlib,os;from lib import *
m,sh,f,o=sys.argv[1:5];s=reset(1080,1920,64,False,exposure=.1);M=importlib.import_module(m);fn,ob,d=M.R[sh][0](s);fn(float(f))
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(o),compress=True)
