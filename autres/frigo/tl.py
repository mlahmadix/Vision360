import json,soundfile as sf,numpy as np
V=json.load(open('v/lines.json')); FPS=30
D={k:v['dur'] for k,v in V.items()}
lines={};shots=[];doors=[];t=0
def say(i,at): lines[i]=(at,at+D[i]); return at+D[i]
def shot(kind,name,a,b): shots.append((kind,name,round(a*FPS),round(b*FPS)))
# 1
e=say('f1',.15)+.3; shot('K','k1',0,e); t=e
# 2
e=say('c1',t+.1); o=e+.12; e=say('k1',o+.5)+.45; doors.append((o,e)); e=say('c2',e+.55); e=say('y1',e+.3)+.65; shot('I','i1',t,e); t=e
# 3
e=say('f2',t+.45)+.25; shot('K','k2',t,e); t=e
# 4
s=t
for k in('k2','k3','k4'):
    o=t+.18; e=say(k,o+.28)+.2; doors.append((o,e)); t=e+.12
t+=.45; shot('I','i2',s,t)
# 5
e=say('f3',t+.15)+.2; shot('K','k3',t,e); t=e
# 6
s=t; e=say('m1',t+.12); e=say('p1',e+.4); o=e+.75; e=say('k5',o+.45)+.35; doors.append((o,e)); t=e+1.7; shot('I','i3',s,t)
# 7
shot('C','card',t,t+1.5); t+=1.5
s=t; o=t+.15; e=o+1.25; doors.append((o,e)); land=o+.75; e=say('z1',e+.25); e=say('y2',e+.45)+1.0; shot('I','i4',s,e); t=e
# 8
e=say('f4',t+.15)+.3; shot('K','k4',t,e); t=e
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
def door(t):
    r=0
    for a,b in doors:
        r=max(r,min(max((t-a)/.13,0),1)*min(max((b-t)/.1,0),1))
    return r
if __name__=='__main__': print(END); print(shots); print(lines)
