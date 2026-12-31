"""python3 check.py mp4 out.jpg : contact sheet of 15 frames + technical and loudness report"""
import cv2,numpy as np,sys,subprocess as sp
p,o=sys.argv[1:3];c=cv2.VideoCapture(p);n=int(c.get(7));T=[]
fr=[];last=None;freeze=0
for i in range(n):
    ok,f=c.read();s=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA)
    if last is not None and np.abs(s.astype(int)-last).mean()<.25:freeze+=1
    last=s.astype(int);fr.append(s)
T=[fr[int(i)] for i in np.linspace(0,n-1,15)];cv2.imwrite(o,np.vstack([np.hstack(T[:8]),np.hstack(T[8:]+[T[0]*0])]))
print(p,'frames',n,'near-static pairs',freeze,'black frames',sum(f.mean()<2 for f in fr))
print(sp.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,sample_rate,channels,duration:format=size,bit_rate','-of','compact',p],capture_output=True,text=True).stdout)
r=sp.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true,silencedetect=n=-50dB:d=0.4','-f','null','-'],capture_output=True,text=True).stderr
print('\n'.join(l for l in r.split('\n')[-25:]+[l for l in r.split('\n') if 'silence_' in l] if any(k in l for k in('I:','Peak:','LRA:','silence_'))))
