import sys;from PIL import Image,ImageDraw
o,n,*f=sys.argv[1:];n=int(n);h=int(f[0]);f=f[1:]
I=[]
for p in f:
    g=Image.open(p).convert('RGB');g=g.resize((int(h*g.width/g.height),h),1);ImageDraw.Draw(g).text((6,4),p.split('/')[-1][:-4],fill=(255,255,0));I.append(g)
R=[I[i:i+n] for i in range(0,len(I),n)];W=max(sum(g.width+4 for g in r) for r in R);c=Image.new('RGB',(W,len(R)*(h+4)))
for j,r in enumerate(R):
    x=0
    for g in r:c.paste(g,(x,j*(h+4)));x+=g.width+4
c.save(o,quality=88)
