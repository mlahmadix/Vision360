import json,soundfile as sf,numpy as np
V=json.load(open('v/lines.json')); FPS=30
D={k:v['dur'] for k,v in V.items()}
lines={};shots=[];doors=[];t=0
def say(i,at): lines[i]=(at,at+D[i]); return at+D[i]
def shot(kind,name,a,b): shots.append((kind,name,round(a*FPS),round(b*FPS)))
e=say('n1',.12); e=say('l1',e+.25)+.25; shot('M','moon1',0,e); t=e
e=say('b1',t+.35); e=say('n2',e+.25)+.45; shot('H','hill',t,e); t=e
for k,(n,q,r) in enumerate((('n3','b2','s1'),('n4','b3','h1'),('n5','b4','o1')),1):
    e=say(n,t+.18)+.15; shot('S','mug%d'%k,t,e); t=e
    e=say(q,t+.15); e=say(r,e+.25)+.3; shot('T','int%d'%k,t,e); t=e
e=say('n6',t+.1); CD=e+.15; e=CD+3.0; shot('L','line',t,e); t=e
e=say('n7',t+.35); m=t+.35+(e-t-.35)*.66; shot('Z','trace',t,m); shot('F','face',m,0); 
e=say('b5',e+.75)+.45; shots[-1]=shots[-1][:3]+(round(e*FPS),); t=e
e=say('n8',t+.12); e=say('b6',e+.3)+.3; shot('J','caught',t,e); t=e
e=say('n9',t+.15); e=say('s2',e+.2); JP=e+.05; e=say('n0',e+.12)+.12; shot('R','fix',t,e); t=e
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
