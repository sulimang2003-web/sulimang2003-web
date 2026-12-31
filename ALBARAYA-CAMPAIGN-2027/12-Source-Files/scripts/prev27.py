"""interactive preview. python3 prev27.py local|web
local: ALBARAYA-CAMPAIGN-2027/11-Instagram-Preview/index.html, media linked to the real delivery files
web:   $S/web27/  self-contained folder with compressed media (for the private artifact)"""
import sys,os,json,glob,subprocess,shutil;from plan import *;from PIL import Image
P=os.path.dirname(os.path.abspath(__file__))+'/';D='/home/user/sulimang2003-web/ALBARAYA-CAMPAIGN-2027/';web=sys.argv[1]=='web'
OUT=P+'../web27/' if web else D+'11-Instagram-Preview/';os.makedirs(OUT+'media',exist_ok=True);os.makedirs(OUT+'fonts',exist_ok=True)
from fontTools import subset
o=subset.Options();o.flavor='woff2';o.layout_features=['*'];f=subset.load_font(P+'assets/Alexandria.ttf',o);s=subset.Subsetter(o);s.populate(unicodes=list(range(32,0x250))+list(range(0x600,0x700))+list(range(0x2010,0x2040))+list(range(0xFB50,0xFE00))+list(range(0xFE70,0xFF00)));s.subset(f);subset.save_font(f,OUT+'fonts/alexandria.woff2',o)
Fl=dict(P01='03-Pinned-Posts/POST-01_altall-closer_1080x1350.png',P02='03-Pinned-Posts/POST-02_shu-abalak_1080x1350.png',P03='03-Pinned-Posts/POST-03_one-message_1080x1350.png')
for i in range(1,6):Fl[f'R{i:02d}']=os.path.relpath((sorted(glob.glob(D+f'04-Reels/REEL-{i:02d}_*.mp4'))+[D+f'04-Reels/REEL-{i:02d}.mp4'])[0],D)
for i in range(1,29):
    k='mp4' if STORIES[i-1]['kind']=='فيديو' else 'png';Fl[f'S{i:03d}']=f'06-Stories/{"Video" if k=="mp4" else "Images"}/S{i:02d}_D{(i-1)//4+1}.{k}'
jobs=[]
def thumb(src,name,w):
    d=OUT+'media/'+name
    if os.path.exists(src) and (not os.path.exists(d) or os.path.getmtime(d)<os.path.getmtime(src)):g=Image.open(src).convert('RGB');g.thumbnail((w,w*3),1);g.save(d,quality=84)
    return 'media/'+name
def med(k):
    f=Fl[k];src=D+f;v=f.endswith('mp4')
    th=thumb(D+f'05-Reel-Covers/COVER-{k[1:]}.png',k+'_t.jpg',540) if k[0]=='R' else thumb(P+f'out/stories/thumb_{os.path.basename(f)[:-4]}.jpg',k+'_t.jpg',540) if v else thumb(src,k+'_t.jpg',540)
    if not web:return dict(src='../'+f,th=th,v=v,name=os.path.basename(f),ok=os.path.exists(src))
    n='media/'+k+('.mp4' if v else '.jpg')
    if v:
        if os.path.exists(src) and (not os.path.exists(OUT+n) or os.path.getmtime(OUT+n)<os.path.getmtime(src)):subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf','scale=720:-2','-crf','25','-preset','medium','-c:a','aac','-b:a','128k','-movflags','+faststart',OUT+n],check=True)
    else:thumb(src,k+'.jpg',1080)
    return dict(src=n,th=th,v=v,name=os.path.basename(n),ok=os.path.exists(OUT+n))
I_=[]
for x in ALL:
    e={k:x.get(k,'') for k in('id','day','time','type','kind','title','goal','hook','screen','scenario','caption','cta','tags','first','story','metric','sticker','how')};e['date']=f"{dname(x['day'])} {dt(x['day']).day}/{dt(x['day']).month}"
    if x['id'] in Fl:e['m']=med(x['id'])
    I_.append(e)
HLN=[('about','عنّا'),('services','خدماتنا'),('order','اطلب'),('restaurants','مطاعم'),('sweets','حلويات'),('reviews','آراءكم'),('offers','عروض'),('faq','أسئلة')]
HLs=[dict(n=n,i=thumb(D+f'07-Highlights/HL-{i:02d}_{k}.png',f'hl{i}.jpg',360)) for i,(k,n) in enumerate(HLN,1)]
im=Image.open(P+'assets/mark_white_hd.png' if os.path.exists(P+'assets/mark_white_hd.png') else P+'assets/logo_white_hd.png').convert('RGBA');im.thumbnail((250,250),1);a=Image.new('RGB',(400,400),(242,100,25));a.paste(im,((400-im.width)//2,(400-im.height)//2),im);a.save(OUT+'media/avatar.png')
missing=[k for k,v in Fl.items() if not os.path.exists(D+v)];print('missing media:',missing)
T=open(P+'prev_tpl.html').read().replace('/*DATA*/','const ITEMS='+json.dumps(I_,ensure_ascii=False).replace('</','<\\/')+';const HL='+json.dumps(HLs,ensure_ascii=False)+';')
T=T.replace('/*WEB*/false','true' if web else 'false')
open(OUT+'index.html','w').write(T);print(OUT,len(T))
