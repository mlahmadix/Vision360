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
plan('accuse','h1',.06,.12)
plan('bouche','b1',.05,.2)
plan('pizzas','h2',.12,.62); X['chute']=t-.55
plan('heros','b2',.3,.12)
plan('miettes','b3',.35,.45)
plan('souris','s1',.22,.15)
plan('monstre','b4',.12,.35)
plan('ventre','o1',.1,.45)
plan('indice','b5',.12,.2)
plan('revele','b6',.12,.35)
plan('dessert','o2',.6,.65)
plan('compte','h4',.2,.3)
plan('petits','o4',.15,.6)
plan('suite','b7',.05,.3)
X['clac']=t
a0=t; e=max(say('h3',t+.42),say('s2',t+.64),say('o3',t+.86)); t=e+.12; shot('noir','noir',a0,t)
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
