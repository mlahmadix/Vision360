import sys; sys.path.append('../..')
from sonlib import *
beat=END/96; L=lines; B=lambda n:S[n][0]
def low(m,d,cut=900): t=T(d);w=2*np.pi*f(m)*t; return filt(sum(np.sin(k*w)/k for k in range(1,9)),'lowpass',cut)*np.minimum(1,t*25)*np.minimum(1,(d-t)*12)
def boom(d=.6): q=T(d); return np.sin(2*np.pi*(48*q+5*(1-np.exp(-q*30))))*np.exp(-q*7)
# berceuse à trois temps en ré mineur, sur la pointe des pieds
bass=[38,45,43,38,46,41,40,45]; ch=[(62,65,69),(61,64,67),(62,67,70),(62,65,69),(62,65,70),(60,65,69),(62,67,70),(61,64,69)]
mel=[[(0,81),(2,77)],[(0,79),(1,76),(2,73)],[(0,82),(1.5,79),(2,77)],[(0,77),(2,74)],[(0,77),(1,82),(2,81)],[(0,81),(2,77)],[(0,79),(1,77),(2,76)],[(0,73),(1,76),(2,81)]]
for b in range(32):
    t0=b*3*beat; q=b%8; add(mu,piz(bass[q],.8),t0,.7)
    for k in(1,2):
        for j,n in enumerate(ch[q]): add(mu,piz(n,.35),t0+k*beat,.15,(j-1)*.4)
        add(mu,noise(.05,'highpass',6500,90),t0+k*beat,.05,.3)
    for k,n in mel[q]: add(mu,box(n,1.4),t0+k*beat,.13,.25); (b%16>=8) and add(mu,mar(n-12,.5),t0+(k+.5)*beat,.12,-.3)
mu=mu[:N]; t=np.arange(N)/SR; g=np.ones(N)
def dip(a,b,v,at=.08,re=.2):
    global g; g=np.minimum(g,1-(1-v)*np.clip(np.minimum((t-a)/at,(b-t)/re+1),0,1))
for a,b in L.values(): dip(a-.08,b+.05,.45)
for a,d in SN: dip(a,a+d*.62,.4)
dip(-1,1.0,.0); dip(CD-.15,B('preuve'),.0); dip(B('silence')-.05,B('studio')+.3,0); dip(L['b6'][1],END+1,.0)
mu*=g[:,None]
# le ronflement
def ronfle(d):
    n=int(d*.62*SR); q=np.arange(n)/SR; u=q/q[-1]; r=np.cumsum(27+7*u)/SR; p=(1-r%1)**2.2
    x=filt(rng.standard_normal(n),'bandpass',[260,1700])*p*1.5+filt(np.sign(np.sin(2*np.pi*np.cumsum(88+22*u)/SR))*p,'bandpass',[90,1100])*.8
    e=np.minimum(1,u/.12)*np.minimum(1,(1-u)/.1)*(.55+.45*u); m=int(d*.33*SR); w=np.arange(m)/m
    y=(np.sin(2*np.pi*np.cumsum(1150-480*w+25*np.sin(w*40))/SR)*.16+filt(rng.standard_normal(m),'highpass',2500)*.10)*np.sin(np.pi*w)**.8
    return np.concatenate([x*e,np.zeros(int(.02*SR)),y])
ro=np.zeros((N+SR*3,2))
for a,d in SN: add(ro,ronfle(d),a,1)
ro=ro[:N]; ro*=.95/abs(ro).max(); ro*=1.0
for i,(a,b) in L.items(): ro*=(1-.62*np.clip(np.minimum((t-a+.05)/.06,(b+.05-t)/.1),0,1))[:,None]
# accroche, titres, fiches suspects
add(fx,boom(.5),.02,.6); add(fx,noise(.3,'bandpass',[500,2500],14),.85,.3); [add(fx,mar(n,.5),.9+j*.06,.3) for j,n in enumerate((62,69,74))]
n1=L['n1']; add(fx,box(74,1.5),n1[0]-.05,.14); add(fx,box(74,1.5),n1[0]+.3,.12); add(fx,box(74,1.5),n1[0]+.65,.1)
for k,q in enumerate((.42,.49,.56)): add(fx,mar(57+k*4,.5),n1[0]+(n1[1]-n1[0])*q,.35)
for k in(1,2,3):
    a=B('mug%d'%k); add(fx,noise(.12,'highpass',2500,45),a,.35); add(fx,noise(.06,'highpass',3000,90),a+.09,.2)
    nm=L['n%d'%(k+2)]; add(fx,boom(.3)+.4*noise(.3,'lowpass',1800,30),nm[0]+(nm[1]-nm[0])*.6,.5)
# compte à rebours
for k in range(6): add(fx,noise(.04,'bandpass',[1800,5000],110),CD+k*.5,.55,.2*(-1)**k)
for k in range(3): add(fx,mar(69+3*k,.5),CD+k,.4)
x=CD
while x<CD+2.9:
    for d,v in((0,.5),(.2,.35)): add(fx,np.sin(2*np.pi*52*T(.18))*np.exp(-T(.18)*20),x+d,v)
    x+=.85
# preuve : bips du tracé ; silence : grillon ; révélation
for k in range(8): add(fx,box(74+[0,3,7,10][k%4],.4),B('preuve')+k*.16,.06)
for k in range(4): q=T(.07); add(fx,np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.07)*(np.sin(2*np.pi*45*q)>0),B('silence')+.05+k*.1+(.75 if k>1 else 0),.10,.5)
s0=B('studio'); q=T(.45); add(fx,filt(rng.standard_normal(len(q)),'bandpass',[400,3500])*np.sin(np.pi*q/.45)**2,s0-.05,.35)
for n in(38,50,57,62,66): q=T(1.4); add(fx,low(n,1.4,2200)*np.exp(-q*2),s0+.38,.11)
add(fx,boom(),s0+.38,.8)
a=L['b5'][1]; [add(fx,mar(n,.5),a+.05+j*.09,.3) for j,n in enumerate((69,66,62))]
for n in('camp1','int1','int2','int3','line','toi','ours','fin'):
    q=T(.22); add(fx,filt(rng.standard_normal(len(q)),'bandpass',[700,4000])*np.sin(np.pi*q/.22)**2,B(n)-.11,.09)
fx=fx[:N]; vo=np.zeros((N,2))
for i,(a,b) in L.items(): x,_=sf.read(f'v/{i}.wav'); add(vo,x,a,1.,{'bipo':-.1,'souris':.12,'hibou':.1,'monstre':.1}.get(V[i]['who'],0))
rms=lambda x:np.sqrt((x**2).mean()); mu*=.07/rms(mu[g>.9])
for a,b in L.values(): m=(t>a-.05)&(t<b); fx[m]*=.62
sf.write('v/mix.wav',np.tanh(vo+mu+fx*.8+ro*.95),SR)
sn=np.array([snore(x)>.5 for x in t[::480]]).repeat(480)[:N]; vz=np.zeros(N,bool)
for a,b in L.values(): vz|=(t>a)&(t<b)
print('ok ronfl seul',rms(ro[sn&~vz]*.6),'sous voix',rms(ro[sn&vz]*.6),'voix',rms(vo[vz]),'zique',rms(mu))
