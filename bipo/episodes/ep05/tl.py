import json,soundfile as sf,numpy as np
V=json.load(open('v/lines.json')); FPS=30
D={k:v['dur'] for k,v in V.items()}
lines={};shots=[];doors=[];t=0
def say(i,at): lines[i]=(at,at+D[i]); return at+D[i]
def shot(kind,name,a,b): shots.append((kind,name,round(a*FPS),round(b*FPS)))
e=say('n1',.12); e=say('l1',e+.2)+.2; shot('M','moon1',0,e); t=e
e=say('b1',t+.25); e=say('n2',e+.2)+.3; shot('H','roof',t,e); t=e
for k,(n,q,r) in enumerate((('n3','b2','s1'),('n4',None,'h1'),('n5',None,'o1')),1):
    e=say(n,t+.12)+.1; shot('S','mug%d'%k,t,e); t=e
    if q: e=say(q,t+.12); a0=e+.2; e=say(r,a0)+.35; shot('T','int1',t,a0+.5); shot('G','flash',a0+.5,e)
    else: e=say(r,t+.3)+(.75 if k==2 else .3); shot('T','int%d'%k,t,e)
    t=e
e=say('n6',t+.1); CD=e+.1; e=CD+3.0; shot('L','line',t,e); t=e
e=say('n7',t+.25)+.25; shot('Z','trace',t,e); t=e
e=say('l2',t+.35)+.3; shot('F','face',t,e); t=e
e=say('b5',t+.2)+.35; shot('J','caught',t,e); t=e
e=say('n8',t+.12); e=say('l3',e+.15); CR=e+.3; e=say('n0',CR+.55)+.1; shot('R','fix',t,e); t=e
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
