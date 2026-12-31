import sys;from ty import *
W,H=2160,2700;S=2
SRC=lambda n:(P+f'frames/hi_{n}_2160x2700.png') if os.path.exists(P+f'frames/hi_{n}_2160x2700.png') else P+f'stills/p_{n}.png'
load=lambda n:finish(Image.open(SRC(n)).convert('RGB').resize((W,H),3))
def road():
    """one line across the triptych (left->right = post 03,02,01)"""
    t=np.linspace(0,1,700);x=t*3*W;y=H*(.948+.0085*np.sin(t*3*2*np.pi*1.0+.6));return np.stack([x,y],1)
def foot(im,k):
    q=road();q[:,0]-=k*W;im=glow_path(im,q[(q[:,0]>-60)&(q[:,0]<W+60)],7);return im
def cta(im,y,sz=64):
    words(im,W/2,y,L('للطلب: *واتساب أو *دايركت'),sz*S/1.0*.5*2/2*1.0,700,.6,'c')
def p1():
    im=load('giant');im=grad(im,.0,.36,.45,(8,14,30));im=grad(im,.78,1,.62,(10,8,7),False);im=foot(im,2)
    words(im,W-140,96,L('التل *أقرب'),270,900,.35);words(im,W-140,440,L('مما بتتخيل'),176,900,.35);cta(im,H*.884);return im
def p2():
    im=load('feast');im=grad(im,0,.3,.55,(8,6,5));im=grad(im,.84,1,.6,(8,6,5),False);im=foot(im,1);words(im,W/2,96,L('شو *عبالك اليوم؟'),214,900,.4,'c');cta(im,H*.884);return im
def p3():
    im=load('order');im=grad(im,0,.24,.6,(8,6,5));im=grad(im,.74,.97,.90,(12,10,9),False);im=foot(im,0);words(im,W/2,84,L('كل الحكاية *رسالة'),208,900,.4,'c')
    # three steps, right to left
    for i,(n,t) in enumerate((('1','ابعتلنا شو بدك'),('2','حدد موقعك'),('3','استنى طلبك'))):
        cx=W-(W/3*(i+.5));cx=[W*.815,W*.5,W*.185][i];text(im,(cx,H*.800),n,132,900,OR,'ma',.5);text(im,(cx,H*.864),t,68,700,WW,'ma',.6)
    words(im,W/2,H*.910,L('واتساب أو دايركت'),52,600,.6,'c');return im
if __name__=='__main__':
    O=[];D=sys.argv[1]
    for n,f in (('01_altall-closer',p1),('02_shu-abalak',p2),('03_one-message',p3)):
        im=f();O.append(im)
        if len(sys.argv)>2:im.resize((432,540),1).save(P+f'stills/pp_{n}.png');continue
        im.save(D+f'/POST-{n}_2160x2700.png',optimize=True);im.resize((1080,1350),1).save(D+f'/POST-{n}_1080x1350.png',optimize=True);im.resize((1080,1350),1).save(D+f'/POST-{n}_1080x1350.jpg',quality=95,subsampling=0)
    w=900;q=Image.new('RGB',(w*3+20,w*5//4),(255,255,255))
    for i,im in enumerate(O[::-1]):q.paste(im.resize((w,w*5//4),1),(i*(w+10),0))
    q.save(D+'/POSTS_triptych-preview.jpg',quality=93)
