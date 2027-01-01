"""New Year post: 20/27 with a donut zero. python3 ny.py scale spp"""
import sys;from st import *
def ny():
    cyc(ORG);area((-2.4,-2.2,2.7),(0,0,.9),.9,112,(1,.97,.95));area((2.3,-.4,1.7),(0,0,.9),1.0,26,(1,.80,.62));area((.6,1.3,2.9),(0,0,.9),.7,45,(1,.90,.80));F=bpy.data.fonts.load(P+'assets/Alex900.ttf');W=mat('num',(.88,.83,.75),.22,coat=.8)
    def dig(t,x,z,h=.86,rz=0):
        c=bpy.data.curves.new(t,'FONT');c.body=t;c.font=F;c.extrude=.13;c.bevel_depth=.022;c.bevel_resolution=6;c.resolution_u=24;o=bpy.data.objects.new(t,c);bpy.context.collection.objects.link(o);bpy.context.view_layer.update()
        v=[q for q in o.bound_box];x0,x1=min(q[0] for q in v),max(q[0] for q in v);y0,y1=min(q[1] for q in v),max(q[1] for q in v);k=h/(y1-y0)
        for s in c.splines:pass
        c.offset_x=-(x0+x1)/2;c.offset_y=-y0;o.scale=(k,)*3;c.extrude=.15/k;c.bevel_depth=.022/k;o.rotation_euler=(pi/2,0,rz);o.location=(x,0,z);o.data.materials.append(W);return o
    dig('2',-.40,.008,.84,.06);dig('7',.40,.008,.84,-.06);dig('2',-.40,.87,.84,.06)
    d=donut(seed=3);bpy.context.view_layer.update();e=empty('z',(.41,-.02,.87+.43));d.parent=e;d.scale=(5.3,)*3;d.location=(0,0,0);e.rotation_euler=(pi/2-.10,.0,-.10)
    b,l,h=brand_box(.30);b.location=(.80,-.55,0);b.rotation_euler.z=-.42
    rnd=random.Random(7);C=[mat('c%d'%i,c,.3,coat=.5) for i,c in enumerate([(.88,.83,.75),(.92,.45,.07),(.75,.05,.02)])]
    for i in range(120):
        x=rnd.uniform(-1.35,1.35);fl=i<55;y=rnd.uniform(-1.2,.35) if fl else rnd.uniform(-.5,.7);z=.012 if fl else rnd.uniform(.2,1.72)
        if not fl and abs(x)<.86 and y<.25:y=rnd.uniform(.35,.8)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.0115,segments=20,ring_count=12);o=bpy.context.object;o.scale=(1,1,3.4);o.location=(x,y,z);o.rotation_euler=(pi/2 if fl else rnd.uniform(0,3),0 if fl else rnd.uniform(0,3),rnd.uniform(0,6.3));o.data.materials.append(rnd.choice(C));bpy.ops.object.shade_smooth()
    return camera((0,-6.4,1.35),(.02,0,1.06),76,None)
if __name__=='__main__':
    sc,spp=float(sys.argv[1]),int(sys.argv[2]);s=reset(int(2160*sc),int(2700*sc),spp,False,exposure=.1);ny();s.cycles.denoising_prefilter='ACCURATE';s.cycles.adaptive_threshold=.06 if sc<1 else .02;render(P+('stills/ny.png' if sc<1 else 'frames/hi_ny_2160x2700.png'))
