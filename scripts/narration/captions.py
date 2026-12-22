import subprocess,numpy as np,sys,json
# caption band in 1280x720: y ~ 640-710, x 140-1140
f=sys.argv[1]; out=sys.argv[2]; cap=out+'.png'
W,H=1000,70; X,Y=140,640
raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps=10,crop={W}:{H}:{X}:{Y},format=gray','-f','rawvideo','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W)
# box present: many dark pixels; text: bright pixels inside dark
dark=(fr<90).mean((1,2)); bright=(fr>200)
present=dark>0.35
segs=[];cur=None
for i in range(len(fr)):
    if not present[i]:
        if cur: segs.append(cur);cur=None
        continue
    if cur is None: cur=[i,i];continue
    ref=fr[cur[1]]
    d=(np.abs(fr[i].astype(int)-ref)>60).mean()
    if d>0.01: segs.append(cur);cur=[i,i]
    else: cur[1]=i
if cur: segs.append(cur)
segs=[s for s in segs if s[1]-s[0]>=2]
res=[]
for a,b in segs:
    m=(a+b)/2/10
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(m),'-i',f,'-frames:v','1','-vf',f'crop={W}:{H}:{X}:{Y},format=gray,negate,scale=iw*2:-1',cap],stdin=subprocess.DEVNULL)
    t=subprocess.run(['tesseract',cap,'-','--psm','7'],capture_output=True,text=True,stdin=subprocess.DEVNULL).stdout.strip()
    res.append(dict(start=a/10,end=(b+1)/10,text=t))
json.dump(res,open(out,'w'),indent=0)
for r in res: print(r['start'],r['end'],r['text'])
