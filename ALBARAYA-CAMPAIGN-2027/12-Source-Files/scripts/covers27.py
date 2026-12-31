import sys;from stories27 import *
def c1():im=G(plate('a1','drone',128));im=grad(im,.12,.62,.72,(8,14,30));HL(im,370,['التل كلها','*بين *إيديك'],170);return im
def c2():im=G(plate('a2','couch',30));im=grad(im,.05,.5,.55);HL(im,370,['جوعان'],250);HL(im,690,['*ومالك خلق؟'],150);return im
def c3():im=G(plate('a3','hero',118));im=grad(im,.05,.42,.35);HL(im,250,['شو قصة','*هالدراجة؟'],128,WW,.45,1.2);return im
def c4():im=G(plate('a4','pour',62));im=grad(im,.05,.5,.45);HL(im,360,['لا تتفرّج','وإنت *جوعان'],152);return im
def c5():
    im=G(plate('a5','layers',66));x=np.asarray(im).astype(np.float32)[...,::-1]/255;x=C.cold(x,.8);im=Image.fromarray((np.clip(x,0,1)[...,::-1]*255).astype(np.uint8));im=grad(im,.05,.5,.4,(14,20,30));HL(im,290,['لو اختفت *البرايا؟'],108);return im
N={1:'التل-بين-إيديك'}
if __name__=='__main__':
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for i,f in enumerate((c1,c2,c3,c4,c5),1):
        im=f();im.save(f'{o}/COVER-{i:02d}.png',optimize=True);im.save(f'{o}/COVER-{i:02d}.jpg',quality=95,subsampling=0)
