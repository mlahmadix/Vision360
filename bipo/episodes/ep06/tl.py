import json,soundfile as sf,numpy as np
V=json.load(open('v/lines.json')); FPS=30
D={k:v['dur'] for k,v in V.items()}
lines={};shots=[];doors=[];t=0
def say(i,at): lines[i]=(at,at+D[i]); return at+D[i]
def shot(kind,name,a,b): shots.append((kind,name,round(a*FPS),round(b*FPS)))
e=say('b1',1.15)+.2; shot('C','camp0',0,e); t=e
e=say('n1',t+.15)+.15; shot('H','camp1',t,e); t=e
for k,(n,q,r) in enumerate((('n3','b2','s1'),('n4',None,'h1'),('n5',None,'o1')),1):
    e=say(n,t+.12)+.12; shot('S','mug%d'%k,t,e); t=e
    e=say(q,t+.7)+.1 if q else t+.75
    e=say(r,e)+(.6 if k==3 else .4); shot('T','int%d'%k,t,e); t=e
e=say('n6',t+.1); CD=e+.1; e=CD+3.0; shot('L','line',t,e); t=e
e=say('b3',t+.25)+.3; shot('P','preuve',t,e); t=e
e=say('n7',t+.35)+.45; shot('U','silence',t,e); t=e
e=say('b4',t+.1)+.15; shot('B','toi',t,e); t=e
e=say('n8',t+.55)+1.35; shot('R','studio',t,e); t=e
e=say('b5',t+.15)+.55; shot('V','ours',t,e); t=e
e=say('b6',t+.1)+1.1; shot('Y','fin',t,e); t=e
END=shots[-1][3]/FPS
S={n:(a/FPS,b/FPS) for _,n,a,b in shots}
# Ronflements : seulement quand le narrateur se tait (c'est l'indice)
SN=[]; _g=0
for _a,_b in sorted(v for k,v in lines.items() if V[k]['who']=='narr')+[(END+.12,0)]:
    _w=_a-.12-_g
    if _w>.75:
        _n=max(1,round(_w/1.45)); SN+=[(_g+i*_w/_n,_w/_n) for i in range(_n)]
    _g=_b+.12
def snore(t):
    """0..1 : inspiration bruyante puis petit sifflement"""
    for a,d in SN:
        u=(t-a)/d
        if 0<=u<1: return (min(1,u/.12)*min(1,(.62-u)/.08) if u<.62 else 0)
    return 0
def snu(t):
    for a,d in SN:
        if a<=t<a+d: return (t-a)/d
    return -1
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
