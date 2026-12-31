import sys,os,subprocess,json;P=os.path.dirname(os.path.abspath(__file__))+'/'
mk=open(P+'assets/mark_white.svg').read();mk=mk[mk.index('<svg'):]
A='fill="none" stroke="#FFFAF3" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"';O='fill="#F26419"';OS=A.replace('#FFFAF3','#F26419')
I={'01_عنّا':('about',None),
'02_خدماتنا':('services',f'<path {A} d="M50 88h156v112a12 12 0 0 1-12 12H62a12 12 0 0 1-12-12z"/><path {A} d="M44 88l14-32h140l14 32"/><path {OS} d="M100 124c0 40 56 40 56 0"/>'),
'03_اطلب':('order',f'<path {A} d="M68 54h120a26 26 0 0 1 26 26v66a26 26 0 0 1-26 26h-62l-44 36v-36H68a26 26 0 0 1-26-26V80a26 26 0 0 1 26-26z"/><circle cx="92" cy="113" r="13" {O}/><circle cx="128" cy="113" r="13" {O}/><circle cx="164" cy="113" r="13" {O}/>'),
'04_مطاعم':('restaurants',f'<path {A} d="M48 116c0-44 36-66 80-66s80 22 80 66z"/><path {OS} d="M44 144c18 16 32-6 50 4s30 12 48 0 34 12 70-4"/><path {A} d="M48 176h160c0 22-14 32-32 32H80c-18 0-32-10-32-32z"/>'),
'05_حلويات':('sweets',f'<path {A} d="M62 138l16 66a10 10 0 0 0 10 8h80a10 10 0 0 0 10-8l16-66"/><path {A} d="M52 138c-14-26 8-44 24-42 2-30 34-44 56-34 28-8 52 12 50 36 20 0 32 22 20 40z"/><circle cx="128" cy="38" r="15" {O}/><path {OS} d="M104 166l4 26M152 166l-4 26"/>'),
'06_آراءكم':('reviews',f'<path {A} d="M128 206C60 160 42 126 42 98a42 42 0 0 1 86-14 42 42 0 0 1 86 14c0 28-18 62-86 108z"/><path {OS} d="M92 122c16 26 56 26 72 0"/>'),
'07_عروض':('offers',f'<path {A} d="M132 44h66a14 14 0 0 1 14 14v66l-86 86a14 14 0 0 1-20 0l-60-60a14 14 0 0 1 0-20z"/><circle cx="174" cy="82" r="15" {O}/><path {OS} d="M98 134l26 26"/>'),
'08_أسئلة':('faq',None)}
def svg(k):
    n,b=I[k]
    if n=='about':return f'<div style="width:350px;height:350px;display:grid;place-items:center">{mk.replace("<svg","<svg style=\"width:330px;height:auto\"",1)}</div>'
    if n=='faq':return '<div style="font:900 430px Alx;color:#FFFAF3;line-height:1;margin-top:-40px">؟</div>'
    return f'<svg viewBox="0 0 256 256" width="400" height="400">{b}</svg>'
css=f"@font-face{{font-family:Alx;src:url(file://{P}assets/Alexandria.ttf);font-weight:100 900}}*{{margin:0;box-sizing:border-box}}body{{font-family:Alx;direction:rtl}}"
def shot(html,w,h,out,scale=1):
    p=P+'tmp_h.html';open(p,'w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>{html}');open(P+'shot.js','w').write("const{chromium}=require('playwright');(async()=>{const[,,f,o,w,h,s]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+s});await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:o});await b.close()})()")
    subprocess.run(['node',P+'shot.js',p,out,str(w),str(h),str(scale)],check=True)
BG='background:radial-gradient(circle at 50% 50%,#3a3835 0,#262523 38%,#191817 75%)'
if __name__=='__main__':
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for k,(n,_) in I.items():shot(f'<div style="width:1080px;height:1920px;{BG};display:grid;place-items:center"><div style="width:620px;height:620px;border-radius:50%;border:10px solid #F26419;display:grid;place-items:center">{svg(k)}</div></div>',1080,1920,f'{o}/HL-{k[:2]}_{n}.png')
    row=''.join(f'<div style="text-align:center;font-size:24px;color:#222"><div style="width:148px;height:148px;border-radius:50%;border:2px solid #d9d9d9;padding:7px;margin:0 auto 10px"><div style="width:130px;height:130px;border-radius:50%;{BG};display:grid;place-items:center;overflow:hidden"><div style="zoom:.2;width:620px;height:620px;border-radius:50%;border:10px solid #F26419;display:grid;place-items:center">{svg(k)}</div></div></div>{k[3:]}</div>' for k in I)
    shot(f'<div style="background:#fff;padding:60px 50px;width:1500px;display:grid;grid-template-columns:repeat(8,1fr);gap:16px">{row}</div>',1500,330,f'{o}/HIGHLIGHTS_account-preview.png',2)
