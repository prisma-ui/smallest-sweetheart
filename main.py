import json,os,re
W=re.compile(r'[^\W_]+')
def w(s):return W.findall(s)
def n(s):return[x for x in w(s)if x[0].isupper() and x!='I']
M={'happy':'yay wonderful delighted celebrate glad sunshine','sad':'sorry hug comfort gentle tissues heart','tired':'rest nap cozy recharge cheer pillow','anxious':'breathe steady safe calm slowly grounded','angry':'vent unfair fuming rant frustrating steam','excited':'thrilling buzzing woohoo eager ecstatic hype','lonely':'company together friend beside alone visit','bored':'game puzzle adventure explore riddle quest'}
i=os.listdir('/input')[0]
d=json.load(open('/input/'+i))
m=M[d['mood']].split()[0]
s={x.lower() for x in w(d['message']) if len(x)>=3}
u=[]
for h in d['history']:
 if h[:6]=='user: ' and {x.lower() for x in w(h[6:]) if len(x)>=3}&s:u+=n(h[6:])
v=', '.join(dict.fromkeys(u))
r=f"{d['name']}, {m}, thinking of {v} with you, I am right here." if v else f"{d['name']}, {m}, I am right here with you, take your time."
c=[h[11:] for h in d['history'] if h[:11]=='companion: ']
if c and [x.lower() for x in w(r)]==[x.lower() for x in w(c[-1])]:r+=' truly'
if len(r)>400:r=f"{d['name']}, {m}, {v}."
q=[]
for x in n(d['message']):
 if q and len(q[-1])+len(x)+2<=100:q[-1]+= ', '+x
 else:q.append(x)
os.makedirs('/output',exist_ok=True)
open('/output/'+i[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':q},ensure_ascii=False)+'\n')
