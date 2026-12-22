import json,re,sys,difflib,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
vid=sys.argv[1]  # e.g. V370-009
n=vid[-3:]
dur=float(sys.argv[2])
VOICE='af_heart'; SR=24000
segs=json.load(open(f'/tmp/nar/seg{n}.json'))
text=json.load(open('/tmp/nar/transcripts.json'))[vid]['text']
norm=lambda w: re.sub(r'[^a-z0-9]','',w.lower())
paras=[p.split() for p in re.split(r'\n\s*\n',text)]
words=[];para_start=set()
for p in paras: para_start.add(len(words)); words+=p
tn=[norm(w) for w in words]
on=[];oseg=[]
for i,s in enumerate(segs):
    for w in s['text'].split():
        on.append(norm(w));oseg.append(i)
# char streams
tpos=[];c=0
for w in words: tpos.append(c); c+=len(w)+1
TT=c
opos=[];segc=[];c=0
for i,sg in enumerate(segs):
    st=c
    for w in sg['text'].split(): opos.append(c); c+=len(w)+1
    segc.append((st,max(c,st+1)))
OT=c
sm=difflib.SequenceMatcher(None,tn,on,autojunk=False)
anch=[(0.0,0.0)]
for a_,b_,size in sm.get_matching_blocks():
    for k_ in range(size):
        if len(tn[a_+k_])>=2 or size>2: anch.append((tpos[a_+k_],opos[b_+k_]))
anch.append((TT,OT))
anch.sort()
# enforce monotone
mono=[anch[0]]
for x,y in anch[1:]:
    if y>=mono[-1][1] and x>=mono[-1][0]: mono.append((x,y))
ax=np.array([m[0] for m in mono],float); ay=np.array([m[1] for m in mono],float)
def otime(o):
    for (st,en),sg in zip(segc,segs):
        if o<en: 
            f=max(0,(o-st)/(en-st)); return sg['start']+f*(sg['end']-sg['start'])
    return segs[-1]['end']
wt=[otime(np.interp(tpos[i],ax,ay)) for i in range(len(words))]
# sentences
sents=[];cur=[]
for i,w in enumerate(words):
    if i in para_start and cur: sents.append(cur);cur=[]
    cur.append(i)
    if re.search(r'[.?!]["\']?$',w): sents.append(cur);cur=[]
if cur: sents.append(cur)

SUBS=[(r'\bIDW\b','I D W'),(r'\bOSM\b','O S M'),(r'\bUTM\b','U T M'),(r'\bEPSG (\d+)',lambda m:'E P S G '+' '.join(m.group(1))),(r'\bEPSG\b','E P S G'),
(r'\bGEOIDs\b','geo I Ds'),(r'\bGEOID\b','geo I D'),(r'\bGEO ID\b','geo I D'),(r'\bIDs\b','I Ds'),(r'\bID\b','I D'),(r'\bACS\b','A C S'),(r'\bEPA\b','E P A'),
(r'\bDEMs\b','dems'),(r'\b2000s\b','two thousands'),(r'\b3857\b','three eight five seven'),(r'1400000US','one four zero zero zero zero zero U S'),
(r'\bGLO-30\b','G L O thirty'),(r'\bPO boxes','P O boxes'),(r'\bUS\b','U S'),(r'\bNC OneMap','N C One Map'),(r"Alabama's 01","Alabama's zero one"),(r'\bNAD83\b','NAD eighty-three')]
def speak(t):
    for a,b in SUBS: t=re.sub(a,b,t)
    return t
k=Kokoro('/tmp/nar/kokoro-v1.0.onnx','/tmp/nar/voices-v1.0.bin')
track=np.zeros(int((dur+5)*SR),np.float32)
cursor=0.0;log=[]
for j,s in enumerate(sents):
    t0=wt[s[0]]
    nxt=wt[sents[j+1][0]] if j+1<len(sents) else dur-0.5
    t=speak(' '.join(words[i] for i in s))
    start=max(t0,cursor+0.12)
    win=nxt-start-0.1
    sp=1.0
    a,_=k.create(t,voice=VOICE,speed=sp,lang='en-us')
    if len(a)/SR>win+0.4 and win>0:
        sp=min(1.12,len(a)/SR/(win+0.3))
        a,_=k.create(t,voice=VOICE,speed=sp,lang='en-us')
    i0=int(start*SR); track[i0:i0+len(a)]+=a[:len(track)-i0]
    cursor=start+len(a)/SR
    log.append(f'{start:6.2f} {cursor:6.2f} next {nxt:6.2f} sp {sp:.2f} {t[:50]}')
track=track[:int(dur*SR)]
sf.write(f'/tmp/nar/voice{n}.wav',track,SR)
open(f'/tmp/nar/log{n}.txt','w').write('\n'.join(log));print(vid,'matched %.2f'%(len(mono)/len(words)),'segs',len(segs),end=' '); print('overrun' if cursor>dur else 'ok',cursor,dur)
