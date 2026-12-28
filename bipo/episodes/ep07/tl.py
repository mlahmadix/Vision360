import json,soundfile as sf,numpy as np
V=json.load(open('v/lines.json')); FPS=30
D={k:v['dur'] for k,v in V.items()}
lines={};shots=[];doors=[];t=0
def say(i,at): lines[i]=(at,at+D[i]); return at+D[i]
def shot(kind,name,a,b): shots.append((kind,name,round(a*FPS),round(b*FPS)))
X={}
def plan(name,rep=None,av=.1,ap=.15,mini=0):
    """un plan : silence avant, réplique, silence après"""
    global t
    e=max((say(rep,t+av) if rep else t+av)+ap,t+mini); shot(name,name,t,e); t=e
plan('alarme','b1',.05,.12)
plan('course','b2',.05,.1)
plan('fondue','s1',.3,.2)
plan('brush','o1',.3,.25)
plan('libre','b3',.35,.35)
plan('chat1','c1',.55,.55)
plan('supplie','b4',.1,.2)
plan('chat2','c2',.35,.45)
plan('ruse','b5',.35,.2)
plan('boite','c3',.25,.75); X['saut']=t-.62
X['prise']=t+.5
plan('branche','b6',1.0,.45)
X['clac']=t
plan('noir','c4',1.35,.35)
plan('fin','b7',.25,.75)
END=shots[-1][3]/FPS
S={n:(a/FPS,b/FPS) for _,n,a,b in shots}
env={}
for i in V:
    x,_=sf.read(f'v/{i}.wav'); n=1600; m=len(x)//n+1; x=np.pad(x,(0,m*n-len(x))).reshape(m,n)
    e=np.sqrt((x**2).mean(1)); env[i]=np.clip(e/.22,0,1)
def mouth(who,t):
    for i,(a,b) in lines.items():
        if V[i]['who']==who and a<=t<b:
            k=min(int((t-a)*FPS),len(env[i])-1); return float(env[i][k])
    return 0
def talking(who,t): return any(V[i]['who']==who and a<=t<b for i,(a,b) in lines.items())
if __name__=='__main__': print(END); print(shots)
