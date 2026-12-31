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
plan('slam1','s1',.1,.05)
plan('slam2','o1',.12,.05)
plan('verdict','h1',.08,.1)
plan('genie','b1',.08,.12)
a0=t; e=max(say('s2',t+.1),say('o2',t+.5)); t=e+.25; shot('triche','triche',a0,t)
X['go']=t+.1
plan('menace','h2',.15,.15)
plan('anti','o3',.15,.1)
plan('liste','b2',.12,.35)
plan('facile','b3',.12,.2)
plan('six','s3',.15,.6)
plan('indice','b4',.15,.12)
X['dring']=t
plan('envers','b5',.5,.7)
plan('oups','h3',.8,.65)
plan('vingt','s4',.08,.85)
plan('moi','b6',.1,.7)
plan('zero','h4',.2,.12)
X['tamp']=t; a0=t; t+=.42; shot('tampon','tampon',a0,t)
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
