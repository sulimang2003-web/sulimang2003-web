from food2 import *
import reel01
def courier(box_=True):
    import kit4;return kit4.courier4("carry",.40 if box_ else 0)
def courier_old(box_=True):
    """standing courier facing +x, holding the branded box; helmet closed. returns root, box, lid, h"""
    r=rider(None);kill=[o for o in r.children if o.name.split('.')[0] in('arm','leg','glv','bt')]
    for o in kill:bpy.data.objects.remove(o,do_unlink=True)
    for o in r.children:
        n=o.name.split('.')[0]
        if n=='tor':
            for v in o.data.vertices:v.co.x+=.37*max(0,1.47-v.co.z)
        if n=='strp':o.location.x+=.085
    jk=bpy.data.materials['jk'];gl=bpy.data.materials['gl'];b=l=None;h=0
    for s in(-1,1):
        limb([(-.01,s*.17,1.39),(.02,s*.275,1.26),(.05,s*.30,1.08),(.18,s*.275,.90),(.34,s*.245,.81)],[.075,.070,.060,.055,.045],jk,r,wr=.005,seed=s+3)
        o=sphere('gv',.052,gl,r,20,28);o.location=(.39,s*.235,.79);o.scale=(1.3,.75,.85)
        limb([(.0,s*.09,.95),(.02,s*.115,.70),(.03,s*.12,.48),(.0,s*.12,.25),(-.01,s*.12,.09)],[.105,.098,.078,.070,.066],jk,r,wr=.006,seed=s+6)
        loft('bot',[(-.10,.05,.05,.05,3),(-.05,.055,.058,.055,4),(.06,.05,.056,.050,4),(.15,.042,.055,.042,4),(.20,.036,.036,.030,3)],gl,r,28,1).location=(0,s*.12,0)
    if box_:b,l,h=brand_box(.40,r);b.location=(.46,0,.74);b.rotation_euler.z=pi/2
    return r,b,l,h
def wood_():return mat('wood',rough=.42,coat=.25,noisecol=(6,[(.3,(.07,.026,.010)),(.7,(.17,.07,.028))]),bump=(22,.3,.006))
def door_leaf(x,y,w=1.0,h=2.15,side=1):
    """hinge at (x,y); leaf spans +x; returns pivot. swings toward -y with negative rotation"""
    wd=wood_();dk=mat('br',(.55,.32,.1),.25,metal=1);pv=empty('hinge',(x,y,0));box('dr',(w,.06,h-.03),wd,(w/2,0,h/2+.012),bevel=.008,parent=pv)
    for a in range(2):
        for b in range(3):
            for s in(-1,1):box('pn',(w*.36,.03,h*.24),wd,(w*(.27+a*.46),s*.03,h*(.18+b*.30)),bevel=.014,parent=pv)
    for s in(-1,1):sphere('kn',.032,dk,pv,20,28).location=(w-.08,s*.085,1.02);lathe('kr',[(.001,0),(.04,0),(.04,.01),(.012,.014),(.012,.05)],dk,28,pv,axis='y').location=(w-.08,s*.03,1.02)
    return pv
def wall_hole(y,x0,x1,z1,a,b,c,d,m,th=.25):
    """wall in plane y spanning x0..x1, 0..z1 with hole a..b × c..d"""
    for p,q,r,s in((x0,a,0,z1),(b,x1,0,z1),(a,b,d,z1),(a,b,0,c)):
        if q-p>.001 and s-r>.001:box('wl',(q-p,th,s-r),m,((p+q)/2,y,(r+s)/2),bevel=.0)
def sobia(loc):
    """classic diesel room heater with pipe and kettle"""
    r=empty('sob',loc);en=mat('enm',(.10,.022,.010),.22,coat=.7,noisecol=(3,[(.3,(.06,.014,.007)),(.7,(.15,.035,.014))]));ir=mat('irn',(.03,.03,.03),.45,metal=.8,bump=(60,.4,.002));cr=mat('chrm',(.7,.68,.65),.15,metal=1);fi=mat('fir',(0,0,0),1,noisecol=(9,[(.3,(1,.16,.01)),(.6,(1,.50,.08)),(.8,(1,.8,.3))]));n=fi.node_tree.nodes;B=n['Principled BSDF'];fi.node_tree.links.new(B.inputs['Base Color'].links[0].from_socket,B.inputs['Emission Color']);B.inputs['Emission Strength'].default_value=9
    lathe('bd',[(.001,.14),(.20,.14),(.235,.17),(.24,.22),(.235,.60),(.225,.66),(.19,.70),(.001,.70)],en,72,r);lathe('tp',[(.001,.70),(.215,.70),(.225,.71),(.215,.725),(.001,.725)],ir,72,r)
    for z in(.24,.58):lathe('rg',[(.240,z),(.247,z+.006),(.240,z+.012)],cr,72,r,closed=True)
    for a in(.7,2.3,3.9,5.5):tube('lg',[(.17*math.cos(a),.17*math.sin(a),.16),(.22*math.cos(a),.22*math.sin(a),.0)],.016,ir,r)
    v=[]
    for i in range(12):
        for j in range(24):a=-pi/2+lerp(-.50,.50,j/23);v.append((.2425*math.cos(a),.2425*math.sin(a),lerp(.30,.52,i/11)))
    mesh('fw',v,grid_faces(12,24,wrap_k=False),fi,True,r)
    for i in range(6):a=-pi/2+lerp(-.5,.5,i/5);tube('gr',[(.25*math.cos(a),.25*math.sin(a),.29),(.25*math.cos(a),.25*math.sin(a),.53)],.006,cr,r,smooth=False)
    for z in(.29,.53):tube('gh',[(.25*math.cos(a),.25*math.sin(a),z) for a in np.linspace(-pi/2-.5,-pi/2+.5,12)],.008,cr,r)
    tube('pipe',[(0,.15,.72),(0,.15,1.5),(0,.15,2.15),(0,.25,2.3),(0,1.8,2.36)],.055,cr,r)
    k=empty('ket',(-.03,-.05,.725),r);lathe('kt',[(.001,0),(.085,0),(.095,.012),(.098,.05),(.085,.09),(.05,.115),(.045,.12),(.012,.128),(.010,.14),(.016,.15),(.001,.158)],cr,64,k);limb([(.085,0,.05),(.13,0,.08),(.155,0,.115)],[.020,.013,.009],cr,k);tube('kh',[(-.06,0,.10),(-.05,0,.18),(0,0,.20),(.05,0,.18),(.06,0,.10)],.006,ir,k)
    return r,B.inputs['Emission Strength']
def armchair(loc,rz):
    r=empty('arm',loc);r.rotation_euler.z=rz;f=mat('fab',rough=.9,sheen=.5,noisecol=(60,[(.3,(.16,.085,.040)),(.7,(.24,.135,.07))]),bump=(400,.5,.001));bl=mat('blk5',rough=.95,sheen=.6,noisecol=(25,[(.35,(.55,.10,.012)),(.65,(.80,.20,.03))]),bump=(120,.9,.004))
    box('se',(.80,.80,.22),f,(0,0,.33),bevel=.07,seg=6,parent=r);box('cu',(.62,.66,.16),f,(0,-.04,.48),bevel=.065,seg=6,parent=r);box('bk',(.80,.22,.78),f,(0,.36,.66),(-.14,0,0),.09,6,r)
    for s in(-1,1):box('ar',(.18,.80,.42),f,(s*.42,0,.45),bevel=.08,seg=6,parent=r)
    v=[]
    for i in range(50):
        for j in range(24):
            u=i/49;w=(j/23-.5)*.5;p=[(-.38,.52),(-.44,.70),(-.40,.72),(-.30,.70),(-.28,.60),(-.10,.585),(.12,.585)];q=u*(len(p)-1);k=min(int(q),len(p)-2);t=q-k;x=p[k][0]+(p[k+1][0]-p[k][0])*t;z=p[k][1]+(p[k+1][1]-p[k][1])*t;v.append((x*1.15+.010*nz((x,w,z),9),w*(1-.15*u)-.1+.02*nz((x,w,0),5,3),z+.012+.012*nz((x,w,z),11,5)))
    o=mesh('bl',v,grid_faces(50,24,wrap_k=False),bl,True,r,1);o.modifiers.new('s','SOLIDIFY').thickness=.016;return r
def rainbox(n,vol,seed,size=(.003,.0065)):
    dm=mat('dm',(1,1,1),0,trans=1,ior=1.33,emit=(1,.78,.55),es=.10);H=vol[2][1]-vol[2][0];E_=[]
    for k in range(2):
        v=(vol[0],vol[1],(vol[2][0]+k*H,vol[2][1]+k*H));e,D=reel01.rain(n,v,size,seed+k,dm);E_.append(e)
        for o in D:o.scale.z*=2.6
    def st(f,v=.33):
        z=(f*v)%H
        for e in E_:e.location.z=-z
    return E_,st
