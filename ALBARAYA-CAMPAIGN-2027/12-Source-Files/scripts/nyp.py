import sys;from posts27 import *
def go(src,out=None):
    im=finish(Image.open(src).convert('RGB').resize((W,H),3),bloom=.22);im=grad(im,0,.27,.55,(70,14,2));im=grad(im,.84,1,.55,(60,12,0),False)
    words(im,W/2,120,[('سنة',WW),('جديدة…',WW)],196,900,.35,'c');words(im,W/2,372,[('ونفس',WW),('الجوع!',(255,214,120))],196,900,.35,'c')
    words(im,W/2,H*.905,L('للطلب: واتساب أو دايركت'),84,800,.5,'c');text(im,(W/2,H*.95),'@albaraya.delivery7',52,600,WW,'ma',.4)
    return im
if __name__=='__main__':
    if sys.argv[1]=='t':go(P+'stills/ny.png').resize((864,1080),1).save(P+'stills/nyp.png')
    else:
        D='/home/user/sulimang2003-web/ALBARAYA-CAMPAIGN-2027/03-Pinned-Posts/../15-New-Year-Post';os.makedirs(D,exist_ok=True);im=go(P+'frames/hi_ny_2160x2700.png');im.save(D+'/POST_new-year-2027_2160x2700.png');q=im.resize((1080,1350),1);q.save(D+'/POST_new-year-2027_1080x1350.png');q.save(D+'/POST_new-year-2027_1080x1350.jpg',quality=95,subsampling=0)
