"""Builds site/index.html from the saved answers. Run: python build/build_game.py"""
import json, pathlib, statistics as st
from questions import QUESTIONS, POSTCARDS
here=pathlib.Path(__file__).parent
A={}
for l in open(here/"answers.txt"):
    i,o,lo,hi,n,r=l.rstrip("\n").split("|",5); A[i]=[float(o),float(lo),float(hi),int(n),r]
# Left out: the quoted reason argues against the odds given, so the card would confuse players.
DROP={"hiv","cd"}
# Quotes are the model's own words. These are only shortened to a clean stopping point (marked with an ellipsis).
CUT={"encyclopedia":" are substantial","online":" it is unlikely","robotaxi":" public expectations","moon":" long-term commitment","obama":" make it unlikely"}
# Facts the 1999 AI got wrong inside its own reason.
NOTE={"queen":"She was 73.","sprint":"The record in 1999 was 9.79.","india-pop":"China was bigger in 1999."}
qs=[]
for i,c,s,h,w in QUESTIONS:
    if i in DROP: continue
    o,lo,hi,n,r=A[i]
    r=r.removeprefix("One short, plain sentence: ").removeprefix('"')
    if i in CUT:
        k=r.rindex(CUT[i])+len(CUT[i]); r=r[:k]+"…"
    assert "One short" not in r and (r.endswith(".") or i in CUT),(i,r)
    qs.append(dict(id=i,s=s,h=h,w=w,o=int(o) if o==int(o) else o,lo=int(lo),hi=int(hi),r=r,**({"note":NOTE[i]} if i in NOTE else {})))
P=dict(l.rstrip("\n").split("|",1) for l in open(here/"postcards.txt"))
data=dict(n=len(qs),wrong=sum(not((q["o"]>50)==q["h"] and q["o"]!=50) for q in qs),brier=round(st.mean((q["o"]/100-q["h"])**2 for q in qs),3),
  wide=sum(q["hi"]-q["lo"]>=50 for q in qs), url="https://huggingface.co/spaces/vivek24290/odds-from-1999",
  q=qs,cards=[dict(q=q,a=P[i],now=n) for i,q,n in POSTCARDS])
print({k:v for k,v in data.items() if k not in("q","cards")})
FONT="https://cdn.jsdelivr.net/npm/@fontsource/vt323@5.3.1/files/vt323-latin-400-normal.woff2"
h=(here/"game.src.html").read_text().replace("@@FONT@@",FONT).replace("@@DATA@@",json.dumps(data,ensure_ascii=False).replace("</","<\\/"))
assert "@@" not in h
out=here.parent/"site/index.html"; out.write_text(h); print("wrote",out)
