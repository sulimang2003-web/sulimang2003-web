import subprocess,glob,json,re,os,sys;from concurrent.futures import ThreadPoolExecutor as T
D='/home/user/sulimang2003-web/ALBARAYA-CAMPAIGN-2027/'
def m(f):
    p=json.loads(subprocess.run(['ffprobe','-v','error','-count_packets','-show_streams','-show_format','-of','json',f],capture_output=True,text=True).stdout);v=[s for s in p['streams'] if s['codec_type']=='video'][0];a=[s for s in p['streams'] if s['codec_type']=='audio'][0]
    e=subprocess.run(['ffmpeg','-threads','1','-hide_banner','-i',f,'-vf','scale=180:-1,blackdetect=d=0.03:pix_th=0.08','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return dict(f=os.path.relpath(f,D),w=v['width'],h=v['height'],fps=v['r_frame_rate'],vc=v['codec_name'],pf=v['pix_fmt'],ac=a['codec_name'],n=int(v['nb_read_packets']),d=float(p['format']['duration']),mb=round(int(p['format']['size'])/1e6,1),I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]),pk=float(re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1]),black=re.findall(r'black_duration:([\d.]+)',e),err=len(re.findall('rror while decod|Invalid',e)))
F=sorted(glob.glob(D+'04-Reels/*.mp4')+glob.glob(D+'10-Paid-Ads/*.mp4')+glob.glob(D+'06-Stories/Video/*.mp4'))
with T(4) as t:R=list(t.map(m,F))
json.dump(R,open('meas.json','w'))
for r in R:print(r['f'].split('/')[-1][:14],r['w'],r['h'],r['fps'],r['vc'],r['pf'],r['ac'],r['n'],r['d'],r['mb'],r['I'],r['pk'],r['black'],r['err'])
