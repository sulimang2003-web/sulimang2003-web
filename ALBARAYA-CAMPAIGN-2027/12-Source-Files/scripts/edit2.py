"""Phase-2 edits: python3 edit2.py 11 [fallback f1 f2 ..]"""
import edit as E;from edit import *
def seq(*a):
    r=[]
    for d,n in a:r+=sq(d,0,n)
    return r
class Until:
    """fade any overlay out by frame f1 (keeps loops clean)"""
    def __init__(s,o,f1):s.o,s.f1=o,f1
    def draw(s,x,i):
        if i>=s.f1:return
        k=min(1,(s.f1-i)/8);y=x.copy();s.o.draw(y,i);x[...]=x*(1-k)+y*k
def reel(n):
    if n=='11':return seq(('r11_sit',84),('r11_ph',54),('r11_land',166)),[Text([[('أقرب',WH),('مطعم؟',WH)],[('384',OR),('ألف',OR),('كيلو.',OR)]],92,120,8,80),Text([[('لوين',WH),('ما',WH),('وصل',WH),('خيالك.',OR)]],84,1420,206,252),CTA(1410,256)],dict(bloom=.6,sat=1.06)
    if n=='02':return seq(('r02_pull',92),('r02_twist',104),('r02_door',104)),[Text([[('حتى',WH),('الفضائيين',WH)],[('اشتهوه.',OR)]],110,1390,16,88,style='wipe'),Text([[('بس',WH),('إله',WH),('صاحب.',OR)]],112,800,160,196,style='slam',st=5),CTA(1430,244)],dict(bloom=.55,sat=1.06)
    if n=='13':return seq(('r13_dolly',84),('r13_donuts',40),('r13_paint',40),('r13_reveal',140)),[Text([[('ممنوع',WH),('اللمس.',OR)]],124,230,8,72,style='wipe'),Text([[('في',WH),('طلبات…',WH),('تحف',OR),('فنية.',OR)]],76,215,236,400),CTA(1440,258)],dict(bloom=.6,sat=1.05)
    if n=='07':return seq(('r07_drip',90),('r07_duel',76),('r07_full',130)),[Text([[('آخر',WH),('قطعة.',OR)]],140,215,40,86),Text([[('مين',WH),('بياخدها؟',WH)]],110,215,98,150,style='slam',st=5),Text([[('ليش',WH),('تختلفوا؟',WH)],[('اطلبوا',OR),('واحد',OR),('تاني.',OR)]],84,105,214,400),CTA(1440,250)],dict(bloom=.5,sat=1.06)
    if n=='04':return seq(('r04_giant',92),('r04_lift',86),('r04_match',122)),[Text([[('مهما',WH),('كبر',WH),('طلبك…',OR)]],92,1500,24,150),Text([[('علينا',WH),('توصيله.',OR)]],124,215,216,400,style='wipe'),CTA(1440,246)],dict(bloom=.5,sat=1.06)
    if n=='05':return seq(('r05_vlt',82),('r05_finger',36),('r05_helmet',38),('r05_open',146)),[Text([[('سري',WH),('للغاية.',OR)]],136,215,14,76,style='slam',st=6),Text([[('في',WH),('شغلات',WH)],[('بتستاهل',OR),('كل',OR),('هالمهمة.',OR)]],72,90,232,400),CTA(1440,258)],dict(bloom=.6,sat=1.05)
    if n=='08':return seq(('r08_ride',88),('r08_home',222)),[Text([[('مين',WH),('بينزل',WH)],[('بهيك',OR),('جو؟',OR)]],116,190,8,80),Text([[('خليك',WH),('بالدفا…',OR)]],116,1440,138,196),Text([[('واترك',WH),('المشوار',WH),('علينا.',OR)]],92,150,258,400,style='wipe'),CTA(1440,266)],dict(bloom=.55,sat=1.05)
    if n=='09':return seq(('r09_fly',150),('r09_out',150)),[Text([[('مدينة',WH),('كاملة…',WH)],[('بتتاكل.',OR)]],116,150,10,96),Text([[('عالم',WH),('كامل',WH),('من',WH),('الطعمة…',OR)],[('لباب',WH),('بيتك.',OR)]],78,90,206,400),CTA(1450,242)],dict(bloom=.5,sat=1.06)
    if n=='10':return seq(('r10_alley',84),('r10_hall',92),('r10_open',132)),[Text([[('مين',WH),('عم',WH),('يدق؟',OR)]],120,230,142,176,style='slam',st=4),Text([[('أحلى',WH),('دقة',OR),('باب',OR),('باليوم.',WH)]],88,130,220,400),CTA(1440,244)],dict(bloom=.55,sat=1.05)
    if n=='12':return seq(('r12_fridge',84),('r12_tunnel',118),('r12_exit',118)),[Text([[('البراد',WH),('فاضي؟',OR)]],124,190,6,44),Text([[('من',WH),('عالم',WH)],[('الطعمة…',WH)]],120,1300,104,176),Text([[('لعندك.',WH)]],150,150,252,400,style='slam'),CTA(1500,264)],dict(bloom=.45,sat=1.04)
    if n=='14':return seq(('r14_table',150),('r14_run',58),('r14_house',108)),[Text([[('التل',OR),('كلها',WH)],[('بين',WH),('إيديك.',WH)]],124,1330,58,122),Text([[('ولباب',WH),('بيتك.',OR)]],124,190,238,400,style='wipe'),CTA(1500,256)],dict(bloom=.5,sat=1.05)
    if n=='15':return seq(('r15_zoom',176),('r15_ride',46),('r15_loop',106)),[Text([[('هاد',WH),('الريل',WH),('اللي',WH)],[('عم',OR),('تشوفه…',OR)]],96,150,32,84),Text([[('جوّا',WH),('علبتنا.',OR)]],124,1500,108,160,style='wipe'),Text([[('وصار',WH),('عند',WH),('بابك.',WH)]],104,150,240,304),Until(CTA(1440,262),318)],dict(bloom=.5,sat=1.05)
N={'11':'moon_delivery','02':'alien_invasion','13':'food_museum','04':'giant_shawarma','05':'secret_mission','07':'last_slice','08':'winter_night','09':'food_city','10':'door_knock','12':'portal','14':'miniature_town','15':'grand_surprise'}
def frame(n,i,R):
    fr,T,g=R;x=grade(cv2.imread(fr[i]),i,**g)
    for t in T:t.draw(x,i)
    return (np.clip(x,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    n=sys.argv[1];R=reel(n)
    if len(sys.argv)>2:
        for i in map(int,sys.argv[3:]):
            if not os.path.exists(R[0][i]):R[0][i]=sys.argv[2]
            cv2.imwrite(f'{P}stills/e{n}_{i:03d}.jpg',cv2.resize(frame(n,i,R),(405,720),interpolation=cv2.INTER_AREA))
        sys.exit()
    out=f'{P}out/REEL_{n}_{N[n]}.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',f'{P}r{n}.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(len(R[0])):p.stdin.write(frame(n,i,R).tobytes())
    p.stdin.close();p.wait();print(out,len(R[0])/24)
