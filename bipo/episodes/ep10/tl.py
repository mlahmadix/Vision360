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
plan('vide','s1',.12,.1,1.3)
plan('accuse','o1',.08,.1)
plan('moi','b1',.08,.12)
X['go']=t+.05
plan('mare','h1',.1,.15)
plan('gauche','b2',.1,.1)
plan('vire',mini=1.05)
plan('court','h2',.15,.3)
plan('bouton','o2',.3,.2)
plan('ours','n1',.12,.25)
plan('indice','b3',.1,.12)
plan('antenne','h3',.1,.2)
plan('telec','b4',.1,.2)
plan('eteins','s2',.05,.08)
plan('off',mini=.6)
plan('frein',mini=1.75)
plan('sauve','o3',.08,.3)
plan('bonjour','b5',.35,.2)
plan('non','s3',.12,.12,1.5)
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
