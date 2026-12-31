import json,soundfile as sf,numpy as np
V=json.load(open('v/lines.json')); FPS=30
D={k:v['dur'] for k,v in V.items()}
lines={};shots=[];t=0
def say(i,at): lines[i]=(at,at+D[i]); return at+D[i]
def shot(kind,name,a,b): shots.append((kind,name,round(a*FPS),round(b*FPS)))
X={}
def plan(name,rep=None,av=.1,ap=.15,mini=0):
    """un plan : silence avant, réplique, silence après"""
    global t
    e=max((say(rep,t+av) if rep else t+av)+ap,t+mini); shot(name,name,t,e); t=e
plan('compte','s1',.08,.12)
X['stop']=t
plan('clang',None,0,0,.9)
plan('unun','o1',.05,.1)
plan('casse','h1',.08,.15)
plan('accuse','s2',.12,.25)
plan('moi','b1',.08,.15)
plan('sans','h2',.12,.12)
plan('salade','o2',.1,.15)
plan('pousse','b2',.1,.45)
plan('indice','b3',.15,1.7)
plan('gruyere','b4',.35,.35)
plan('gouter','s3',.35,.35)
plan('pop',None,0,0,.95)
X['pop']=S0=shots[-1][2]/FPS+.55
X['minuit']=t
a0=t; e=say('o3',say('b5',t+.12)+.03); t=e+1.0; shot('fete','fete',a0,t)
plan('attention','h3',.1,.1)
plan('mois',None,0,0,2.4)
plan('noel','b6',.1,.55)
plan('fin',None,0,0,1.8)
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
if __name__=='__main__':
    print(END); [print(n,round(a/FPS,2),round((b-a)/FPS,2)) for _,n,a,b in shots]
