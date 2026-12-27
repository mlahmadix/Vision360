import sys; sys.path.append('../..')
from sonlib import *
beat=END/96; L=lines; B=lambda n:S[n][0]
def vib(m,d=1.5): t=T(d);w=2*np.pi*f(m)*t; return (np.sin(w)+.25*np.sin(4*w)*np.exp(-t*5))*(1+.25*np.sin(2*np.pi*5.5*t))*np.exp(-t*2.6)*np.minimum(1,t*500)
def low(m,d,cut=900): t=T(d);w=2*np.pi*f(m)*t; return filt(sum(np.sin(k*w)/k for k in range(1,9)),'lowpass',cut)*np.minimum(1,t*25)*np.minimum(1,(d-t)*12)
# petit tango de cambrioleur en la mineur
bass=[[45,40,45,40],[50,45,50,45],[40,47,44,40],[45,43,41,40]]
ch=[[60,64,69],[62,65,69],[59,64,68],[60,64,69]]
mel=[[(0,76),(.5,75),(1,76),(2,81),(3,79)],[(0,77),(.5,76),(1,77),(2,74),(3.5,72)],[(0,71),(.5,74),(1,80),(2,77),(3,76)],[(0,72),(.5,71),(1,69),(2.5,68),(3,69)]]
for b in range(24):
    t0=b*4*beat; q=b%4
    for k,n in enumerate(bass[q]): add(mu,piz(n,.7),t0+k*beat,.6)
    for k in(.0,1.5,3):
        for j,n in enumerate(ch[q]): add(mu,piz(n,.4),t0+(k+.0)*beat,.12,(j-1)*.4)
    for k,n in mel[q]: add(mu,vib(n),t0+k*beat,.17,.2); (b%8>=4) and add(mu,mar(n+12),t0+k*beat,.08,-.3)
    for k in range(4):
        add(mu,noise(.05,'highpass',6500,80),t0+k*beat,.07,.3); add(mu,noise(.05,'highpass',6500,90),t0+(k+.67)*beat,.045,.3)
        if k%2: add(mu,noise(.05,'bandpass',[1500,3500],90),t0+k*beat,.22,-.2)
mu=mu[:N]; t=np.arange(N)/SR; g=np.ones(N)
def dip(a,b,v,at=.08,re=.2):
    global g; g=np.minimum(g,1-(1-v)*np.clip(np.minimum((t-a)/at,(b-t)/re+1),0,1))
for a,b in L.values(): dip(a-.08,b+.05,.45)
dip(L['h1'][0]+.7,B('mug3'),.15,.2,.1); dip(CD-.15,B('face')+.1,0,.15,.3); dip(CR-.15,CR+.5,0,.05,.1)
mu*=g[:,None]
for a,b,ns in[(CD,B('trace'),[45,51]),(B('trace'),L['l2'][0]-.05,[45,48,51,57])]:
    q=T(b-a); e=np.minimum(1,q/.4)*np.minimum(1,(b-a-q)/.15); add(fx,filt(sum(np.sin(2*np.pi*f(n)*q+.6*np.sin(2*np.pi*5*q)) for n in ns),'lowpass',900)*e,a,.06)
def boom(d=.6): q=T(d); return np.sin(2*np.pi*(48*q+5*(1-np.exp(-q*30))))*np.exp(-q*7)
def sting(at,ns,g0=.13,d=1.2):
    for n in ns: q=T(d); add(fx,low(n,d,2200)*np.exp(-q*2),at,g0)
    add(fx,boom(),at,.7)
# accroche
sting(.02,[45,52,57,60],.08,1.5)
for j,n in enumerate((81,80,79,78)): add(fx,box(n,.9),L['l1'][0]-.12+j*.05,.05)
# révélation des ombres et fiches suspects
n=L['n2'][0]
for k,q in enumerate((.28,.36,.44)): add(fx,boom(.35),n+q*1.2-.2,.35); add(fx,mar(50+k*3,.4),n+q*1.2-.2,.3)
for k in(1,2,3):
    a=B('mug%d'%k); q=T(.12); add(fx,noise(.12,'highpass',2500,45),a,.35); add(fx,noise(.06,'highpass',3000,90),a+.09,.2); add(fx,box(98,.7),a+.02,.05)
    nm=L['n%d'%(k+2)]; add(fx,boom(.3)+.4*noise(.3,'lowpass',1800,30),nm[0]+(nm[1]-nm[0])*.6,.5)
# compte à rebours : tic-tac + coeur
for k in range(6): add(fx,noise(.04,'bandpass',[1800,5000],110),CD+k*.5,.5,.2*(-1)**k)
for k in range(3): add(fx,mar(69+3*k,.5),CD+k,.4); add(fx,box(81+3*k,.8),CD+k,.12)
x=CD
while x<L['l2'][0]-.3:
    for d,v in((0,.55),(.2,.38)): add(fx,np.sin(2*np.pi*52*T(.18))*np.exp(-T(.18)*20),x+d,v)
    x+=.85 if x<B('trace') else .7
# souris ratée : sifflet descendant et chute
F=B('flash'); q=T(.8); add(fx,np.sin(2*np.pi*(500*q+500*np.sin(np.pi*q/.8)*.25))*np.exp(-q*1.2),F+.1,.12)
hit=S['flash'][1]-.35; add(fx,boom(.35)+.5*noise(.35,'lowpass',1500,25),hit,.6); [add(fx,box(n,.8),hit+.1+j*.07,.07) for j,n in enumerate((88,93,90,95))]
# loupe, révélation, stupeur
[add(fx,box(n,1.2),L['n7'][1]-.6+j*.06,.08) for j,n in enumerate((84,88,91,96))]
a=L['l2'][0]; [add(fx,mar(n,.6),a-.32+j*.08,.3) for j,n in enumerate((69,73,76,81))]; add(fx,boom(.4),a,.4)
sting(B('caught'),[45,57,60,64],.12,1.1)
# réparation, promesse puis CROC
q=T(.25); add(fx,np.sin(2*np.pi*(300*q+1400*q*q))*np.exp(-q*12),L['n8'][0]+.75,.3)
for k in range(3): add(fx,noise(.07,'bandpass',[900,3000],60)+.5*mar(86,.07),B('fix')+1.05+k*.25,.3)
add(fx,box(93,.9),L['l3'][0]-.05,.08)
for k,v in((0,1.),(.06,.7),(.13,.5)): add(fx,noise(.13,'bandpass',[600,4800],30),CR+k,v)
add(fx,boom(.3),CR,.4)
for n in('roof','int1','flash','int2','int3','line','trace','fix'):
    q=T(.22); add(fx,filt(rng.standard_normal(len(q)),'bandpass',[700,4000])*np.sin(np.pi*q/.22)**2,B(n)-.11,.09)
fx=fx[:N]; vo=np.zeros((N,2))
for i,(a,b) in L.items(): x,_=sf.read(f'v/{i}.wav'); add(vo,x,a,1.,{'bipo':-.1,'souris':.12,'hibou':.1,'monstre':.1}.get(V[i]['who'],0))
rms=lambda x:np.sqrt((x**2).mean()); mu*=.08/rms(mu[g>.9])
for a,b in L.values(): m=(t>a-.05)&(t<b); fx[m]*=.62
sf.write('v/mix.wav',np.tanh(vo+mu+fx*.8),SR); print('ok',abs(fx).max())
