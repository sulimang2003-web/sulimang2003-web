"""Phase-2 kit: swept limbs, astronaut, phone, picture planes, UFO, runner."""
import sys;from lib import *;from street import *
from PIL import Image,ImageDraw,ImageFont
TEX=P+'tex/';os.makedirs(TEX,exist_ok=True)
def run(R,tag,setup):
    shot=sys.argv[2];still=sys.argv[1]=='still'
    s=reset(360 if still else 720,640 if still else 1280,20 if still else 8,not still,exposure=.1);fn,o,d=R[shot][0](s);n=R[shot][1]
    if still:
        for f in map(int,sys.argv[3:]):fn(f);render(P+f'stills/{tag}_{shot}_{f:03d}.png')
    else:
        a,b=int(sys.argv[3]),int(sys.argv[4]);bake(fn,0,n+1,o,d);render(P+f'frames/{tag}_{shot}',range(a,b))
def font(sz,wt=600):f=ImageFont.truetype(P+'assets/Alexandria.ttf',sz);f.set_variation_by_axes([wt]);return f
def pic_mat(img,emit=0,rough=.4):
    m=bpy.data.materials.new('pic');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];n=t.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(img,check_existing=True);t.links.new(n.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough
    if emit:t.links.new(n.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit;t.links.remove(b.inputs['Base Color'].links[0]);b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Specular IOR Level'].default_value=.12
    return m
def pic(img,w,loc,rot=(pi/2,0,0),emit=0,parent=None,rough=.4):
    i=Image.open(img);h=w*i.height/i.width;o=mesh('pic',[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)],pic_mat(img,emit,rough),False,parent,0,[(0,0),(1,0),(1,1),(0,1)]);o.location=loc;o.rotation_euler=rot;return o
def limb(pts,rad,m,parent=None,ridge=0,rn=0,wr=0,k=28,n=90,flat=1,seed=0,name='limb'):
    """swept tube along a spline; ridge/rn = convolute joints; wr = cloth folds"""
    pts=[Vector(p) for p in pts];N=len(pts)-1
    def cr(P,t):
        i=min(int(t*N),N-1);u=t*N-i;a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,N)];return .5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
    C=[cr(pts,i/(n-1)) for i in range(n)];up=None;v=[]
    for i,c in enumerate(C):
        T=(C[min(i+1,n-1)]-C[max(i-1,0)]).normalized()
        if up is None:up=T.orthogonal().normalized()
        up=(up-T*up.dot(T)).normalized();s=T.cross(up);t=i/(n-1);r=cr(rad,t);r*=1+ridge*math.sin(t*rn*2*pi)
        cap=min(1,math.sqrt(max(1-(1-min(t,1-t)/.03)**2,0))) if min(t,1-t)<.03 else 1
        for j in range(k):
            a=2*pi*j/k;q=c+(up*math.cos(a)+s*math.sin(a)*flat)*r*max(cap,.02)
            if wr:q=q+(q-c).normalized()*wr*(nz((q.x,q.y,q.z*1.0),14,seed)+.6*nz((q.x,q.y,q.z*2.2),30,seed+1))
            v.append(q)
    return mesh(name,v,grid_faces(n,k),m,True,parent)
def glove(m,parent,loc,rot=(0,0,0),s=1,curl=.6,mir=1):
    """hand: palm along +x, back of hand +z"""
    g=empty('glv',loc,parent);g.rotation_euler=rot;g.scale=(s,s*mir,s);limb([(-.05,0,0),(0,0,0),(.05,0,.002),(.085,0,0)],[.032,.036,.042,.036],m,g,flat=.62,wr=.002,n=30)
    for i,(y,L) in enumerate([(-.033,.062),(-.011,.075),(.011,.072),(.032,.056)]):
        p=[Vector((.07,y,0))];a=0
        for q in(.42,.33,.25):a+=curl*(1.0+.12*i)*.75;p.append(p[-1]+Vector((math.cos(a),0,-math.sin(a)))*L*q*1.35)
        limb(p,[.0135,.013,.012,.010],m,g,n=26,k=16,wr=.0008)
    limb([(-.01,-.03,-.005),(.02,-.062,-.018),(.05,-.068,-.034),(.07,-.058,-.048)],[.016,.016,.014,.011],m,g,n=26,k=16,wr=.0008);return g
def astronaut(phone=True):
    """seated on z=0 origin (hip z .42), facing +y"""
    r=empty('astro');W=mat('suit',rough=.85,sheen=.3,noisecol=(9,[(.3,(.50,.48,.45)),(.7,(.70,.68,.64))]),bump=(420,.35,.0008));G=mat('grey',(.10,.10,.105),.55,bump=(160,.4,.002));O=mat('or',ORANGE,.5);M=mat('alu',(.6,.6,.62),.25,metal=1);D=mat('dk',(.02,.02,.022),.4)
    limb([(0,-.02,.38),(0,-.03,.55),(0,-.02,.75),(0,0,.95),(0,.01,1.04)],[.20,.205,.225,.21,.13],W,r,wr=.016,flat=.82,k=48,n=120)
    for s in(-1,1):
        limb([(s*.10,.02,.44),(s*.15,.26,.52),(s*.17,.50,.50),(s*.175,.58,.30),(s*.18,.56,.12)],[.135,.13,.115,.105,.10],W,r,ridge=.012,rn=9,wr=.013,seed=s+3,n=130);
        limb([(s*.18,.50,.08),(s*.18,.58,.075),(s*.18,.70,.055),(s*.185,.78,.045)],[.09,.085,.075,.055],G,r,wr=.002,n=40); lathe('rg',[(.108,-.012),(.114,-.012),(.114,.012),(.108,.012)],O,40,r,closed=True).location=(s*.18,.565,.18)
        limb([(s*.20,.0,.93),(s*.33,.02,.80),(s*.33,.16,.68),(s*.20,.36,.78),(s*.13,.43,.83)],[.105,.095,.088,.078,.066],W,r,ridge=.014,rn=10,wr=.011,seed=s+7,n=130)
        glove(G,r,(s*.115,.45,.845),(0,-.5,pi/2+s*.35),1.05,.85,-s)
    lathe('nk',[(.13,0),(.155,.0),(.16,.02),(.155,.04),(.13,.04)],M,64,r,closed=True).location=(0,0,1.0)
    hd=empty('head',(0,.01,1.17),r);h=sphere('he',.165,mat('shell',(.72,.71,.68),.25,coat=.8),hd,40,56);h.scale=(1,1.06,1.02);v=[];n,m=20,36
    for i in range(n):
        for j in range(m):
            e=lerp(-.62,.62,i/(n-1));a=lerp(-1.15,1.15,j/(m-1));v.append((.171*math.cos(e)*math.sin(a),.171*1.08*math.cos(e)*math.cos(a),.171*1.03*math.sin(e)))
    o=mesh('vis',v,grid_faces(n,m,wrap_k=False),mat('visor',(.95,.55,.16),.04,metal=1,coat=1),True,hd);o.modifiers.new('s','SOLIDIFY').thickness=.006
    for s in(-1,1):box('lamp',(.035,.07,.04),D,(s*.178,.04,.08),bevel=.01,parent=hd);
    box('pack',(.42,.20,.58),mat('pk',(.62,.61,.58),.5,bump=(90,.3,.002)),(0,-.30,.80),bevel=.045,seg=6,parent=r);box('pk2',(.30,.05,.20),G,(0,-.405,.93),bevel=.02,parent=r);box('pk3',(.36,.012,.018),O,(0,-.405,.74),bevel=.004,parent=r)
    for s in(-1,1):limb([(s*.13,-.38,.60),(s*.22,-.34,.52),(s*.24,-.12,.60),(s*.15,.14,.70)],[.016]*4,G,r,ridge=.12,rn=26,n=160,k=14);box('st',(.05,.012,.42),D,(s*.13,.185,.78),(.10,0,0),bevel=.005,parent=r)
    return r,hd
def phone(imgs,parent=None,w=.075):
    p=empty('phone',parent=parent);h=w*2.05;box('ph',(w,.0085,h),mat('phb',(.015,.015,.017),.2,metal=.6,coat=.6),bevel=.0042,seg=4,parent=p);S=[pic(q,w*.93,(0,.0048+.0002*i,0),(pi/2,0,pi),1.25,p) for i,q in enumerate(imgs)]
    return p,S
def chat(path,msgs,head='البرايا دليفري',fs=66,br=(242,100,25),av=True):
    """msgs: (side 'me'|'br', text)"""
    W,H=720,1530;im=Image.new('RGB',(W,H),(18,17,16));d=ImageDraw.Draw(im);d.rectangle((0,0,W,190),fill=(33,30,28));k=Image.open(P+'assets/mark_white.png');k=k.resize((int(62*k.width/k.height),62));d.ellipse((W-150,60,W-40,170),fill=(242,100,25) if av else (92,96,104));av and im.paste(k,(W-95-k.width//2,84),k)
    d.text((W-175,96),head,font=font(42,700),fill='white',direction='rtl',anchor='rm');d.text((W-175,146),'متصل الآن',font=font(27,400),fill=(190,180,170),direction='rtl',anchor='rm');y=250
    for s,t in msgs:
        f=font(fs,600);w=int(f.getlength(t,direction='rtl'))+80
        x=W-40-w if s=='me' else 40;d.rounded_rectangle((x,y,x+w,y+int(fs*2.2)),40,fill=br if s=='br' else (62,57,53));d.text((x+w/2,y+fs*1.08),t,font=f,fill='white',direction='rtl',anchor='mm');y+=int(fs*2.75)
    im.save(path)
def moonset(earth=(-3.9,26,9.5),box=False):
    import posts,inspect
    q=inspect.getsource(posts.moon).split('\n')
    q=[l for l in q if 'brand_box' not in l and not l.strip().startswith('camera(')]
    s='\n'.join(q).replace('+[(1.5,1.9,.75),(-1.5,.4,.45)]','').replace('def moon','def _m').replace('area((1.8','0 and area((1.8').replace('(-3.9,26,9.5)',repr(tuple(earth)));g=dict(posts.__dict__);exec(s,g);g['_m']();return bpy.data.objects['ea']
