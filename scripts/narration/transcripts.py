import re,glob,json
out={}
for q in glob.glob('/home/user/geog-370-geographic-information-science/**/*.qmd',recursive=True):
    s=open(q).read()
    for m in re.finditer(r'\{\{< video /videos/(V370-\d+)\.mp4',s):
        vid=m.group(1)
        d=s.find('<details>',m.end()); e=s.find('</details>',d)
        body=re.sub(r'<summary>.*?</summary>','',s[d+9:e],flags=re.S).strip()
        out[vid]=dict(file=q.split('science/')[1],text=body)
json.dump(out,open('/tmp/nar/transcripts.json','w'),indent=1)
print(len(out),sorted(out)[:3],sorted(out)[-1])
