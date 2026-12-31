"""stories: python3 stories.py plate NN scale spp | python3 stories.py text NN plate.png"""
import sys,importlib
ST={'01':('reel01','freeze',60,.85,.10),'02':('reel01','freeze',88,1.35,.0),'03':('reel06','hero',2,.72,.06),'04':('reel02','twist',70,.80,.10),'05':('reel10','hall',36,.88,.06),'06':('reel07','drip',86,.72,.10),'07':('reel04','match',0,.62,.12),'08':('reel11','sit',40,.80,.03),'09':('reel12','fridge',22,.84,.10),'10':('reel13','donuts',22,.80,.08),'11':('reel08','home',88,.78,.06),'12':('reel14','table',104,.90,.06),'13':('reel15','zoom',62,.72,.14),'14':('reel09','fly',44,.86,.08),'15':('reel05','vlt',74,.80,.12)}
if sys.argv[1]=='plate':
    from lib import *
    n,sc,spp=sys.argv[2],float(sys.argv[3]),int(sys.argv[4]);mo,sh,f,k,y=ST[n];M=importlib.import_module(mo);w,h=int(1080*sc),int(1920*sc)
    if mo in('reel01','reel06'):s,fn,o,d=M.build(sh,w=w,h=h,spp=spp,blur=False)
    else:s=reset(w,h,spp,False,exposure=.1);fn,o,d=M.R[sh][0](s)
    fn(f);c=bpy.context.scene.camera.data;c.lens*=k;c.shift_y=y;s.cycles.adaptive_threshold=.02;s.cycles.denoising_prefilter='ACCURATE';s.cycles.denoising_quality='HIGH';render(P+(f'stills/s_{n}.png' if sc<1 else f'frames/hi_story{n}.png'))
else:
    from poster import *
    T={'01':([[('لو',WH),('وقف',WH),('الزمن…',WH)],[('شو',OR),('بتطلب؟',OR)]],112,270,None),
    '02':([[('هالمطر',WH)],[('ما',OR),('بيبلّل.',OR)]],140,270,'كل نقطة هون مصنوعة على الكمبيوتر.'),
    '03':([[('شو',WH),('جوّا',WH)],[('الصندوق؟',OR)]],140,270,None),
    '04':([[('بتشارك',WH),('الفضائيين',WH)],[('برغرك؟',OR)]],98,270,None),
    '05':([[('سجّل',WH),('دقة',WH),('بابك.',OR)]],116,270,'وابعتلنا ياها عالدايركت.'),
    '06':([[('مين',WH),('بياخد',WH)],[('آخر',OR),('قطعة؟',OR)]],132,270,None),
    '07':([[('كم',WH),('واحد',WH),('لازم',WH)],[('ليخلّصها؟',OR)]],118,270,None),
    '08':([[('وين',WH),('نوصّلك؟',OR)]],136,270,None),
    '09':([[('براد',WH),('مين',WH)],[('هيك',OR),('هلّق؟',OR)]],136,270,None),
    '10':([[('قدّيش',WH)],[('بتستاهل؟',OR)]],136,270,None),
    '11':([[('أكلة',WH),('الشتي',WH)],[('عندك',OR),('شو',OR),('هي؟',OR)]],118,270,None),
    '12':([[('لاقي',WH),('بيتك.',WH)]],140,270,'وابعتلنا الموقع.'),
    '13':([[('هاد',WH),('الشخص',WH)],[('هو',WH),('إنت.',WH)]],130,270,'شوف الريل للآخر.'),
    '14':([[('شو',WH),('أول',WH),('شي',WH)],[('بتاكله',OR),('هون؟',OR)]],122,270,None),
    '15':([[('كلمة',WH),('السر:',WH)],[('جوعان.',OR)]],140,270,'اكتبها بالدايركت.')}
    NM={'01':'time_stops','02':'rain_secret','03':'whats_inside','04':'share_with_aliens','05':'door_knock','06':'last_slice','07':'giant_shawarma','08':'where_to','09':'empty_fridge','10':'museum_rating','11':'winter_food','12':'find_your_home','13':'this_is_you','14':'food_city','15':'password'}
    n,src=sys.argv[2:4];L,sz,y,sub=T[n];x=base(src,1080,1920,.5);grad(x,.88 if n in('12','10','01') else .55,.62);txt(x,L,sz,y,540,850,1.2)
    if sub:txt(x,[[(sub,WH)]],46,int(y+sz*(1.2*len(L)+.22)),540,500)
    n not in('04','07','12') and logo(x,104,540,1600);save(x,f'STORY_{n}_{NM[n]}')
