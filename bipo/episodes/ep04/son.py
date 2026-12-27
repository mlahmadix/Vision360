import numpy as np,soundfile as sf
from tl import *
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;N=int(round(END*SR));rng=np.random.default_rng(4);mu=np.zeros((N+SR*3,2));fx=np.zeros((N+SR*3,2))
def add(b,x,t,g=1,p=0):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    x=x[:len(b)-i]; b[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2)*1.41; b[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)*1.41
T=lambda d:np.arange(int(d*SR))/SR
f=lambda m:440*2**((m-69)/12)
def filt(x,k,fc): return sosfilt(butter(2,fc,k,fs=SR,output='sos'),x)
def mar(m,d=.7): t=T(d);w=2*np.pi*f(m)*t; return (np.sin(w)*np.exp(-t*7)+.28*np.sin(3.93*w)*np.exp(-t*22)+.08*np.sin(9.2*w)*np.exp(-t*45))*np.minimum(1,t*600)
def piz(m,d=.6): t=T(d);w=2*np.pi*f(m)*t; return sum(np.sin(k*w)/k**1.5*np.exp(-t*(5+2.5*k)) for k in range(1,8))*np.minimum(1,t*400)
def box(m,d=1.6): t=T(d);w=2*np.pi*f(m)*t; return (np.sin(w)+.35*np.sin(3*w)*np.exp(-t*6)+.12*np.sin(6.3*w)*np.exp(-t*14))*np.exp(-t*3)*np.minimum(1,t*800)
def noise(d,k,fc,dec): t=T(d); return filt(rng.standard_normal(len(t)),k,fc)*np.exp(-t*dec)

beat=END/116; L=lines; B=lambda n:S[n][0]
def vib(m,d=1.5): t=T(d);w=2*np.pi*f(m)*t; return (np.sin(w)+.25*np.sin(4*w)*np.exp(-t*5))*(1+.25*np.sin(2*np.pi*5.5*t))*np.exp(-t*2.6)*np.minimum(1,t*500)
def low(m,d,cut=900): t=T(d);w=2*np.pi*f(m)*t; return filt(sum(np.sin(k*w)/k for k in range(1,9)),'lowpass',cut)*np.minimum(1,t*25)*np.minimum(1,(d-t)*12)
# marche feutrée en ré mineur
bass=[[38,41,45,44],[43,46,50,49],[38,41,45,48],[45,43,40,37]]
ch=[[62,65,69],[62,67,70],[62,65,69],[61,64,67]]
mel=[[(0,74),(.67,77),(1.33,81),(2,80),(3,77)],[(0,79),(1,82),(1.67,81),(2.67,79)],[(0,77),(.67,74),(1.33,69),(2,68),(2.67,69),(3,74)],[(0,73),(.67,76),(1.33,79),(2,76),(3,73)]]
for b in range(29):
    t0=b*4*beat; q=b%4
    for k,n in enumerate(bass[q]): add(mu,piz(n,.7),t0+k*beat,.6)
    for k in(1,3):
        for j,n in enumerate(ch[q]): add(mu,piz(n,.4),t0+(k+.0)*beat,.12,(j-1)*.4)
    for k,n in mel[q]: add(mu,vib(n),t0+k*beat,.17,.2); (b%8>=4) and add(mu,mar(n+12),t0+k*beat,.08,-.3)
    for k in range(4):
        add(mu,noise(.05,'highpass',6500,80),t0+k*beat,.07,.3); add(mu,noise(.05,'highpass',6500,90),t0+(k+.67)*beat,.045,.3)
        if k%2: add(mu,noise(.05,'bandpass',[1500,3500],90),t0+k*beat,.22,-.2)
mu=mu[:N]; t=np.arange(N)/SR; g=np.ones(N)
def dip(a,b,v,at=.08,re=.2):
    global g; g=np.minimum(g,1-(1-v)*np.clip(np.minimum((t-a)/at,(b-t)/re+1),0,1))
for a,b in L.values(): dip(a-.08,b+.05,.45)
dip(L['h1'][0]+1.2,B('mug3'),.0,.2,.05); dip(CD-.15,B('caught')+.9,0,.15,.3); dip(L['b6'][1],B('fix'),.6); dip(JP,END,0,.05,.05)
dip(B('fix')+.02,L['s2'][0]-.2,0,.05,.05)
mu*=g[:,None]
drones=[(L['h1'][0]+1.25,B('mug3'),[38,45,51]),(CD,B('trace'),[38,44]),(B('trace'),B('caught'),[38,45,50,56])]
for a,b,ns in drones:
    q=T(b-a); e=np.minimum(1,q/.4)*np.minimum(1,(b-a-q)/.15); add(fx,filt(sum(np.sin(2*np.pi*f(n)*q+.6*np.sin(2*np.pi*5*q)) for n in ns),'lowpass',900)*e,a,.06)
def boom(d=.6): q=T(d); return np.sin(2*np.pi*(48*q+5*(1-np.exp(-q*30))))*np.exp(-q*7)
def sting(at,ns,g0=.13,d=1.2):
    for n in ns: q=T(d); add(fx,low(n,d,2200)*np.exp(-q*2),at,g0)
    add(fx,boom(),at,.7)
# accroche
sting(.02,[38,50,53,56],.08,1.5)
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
while x<B('caught')-.2:
    for d,v in((0,.55),(.2,.38)): add(fx,np.sin(2*np.pi*52*T(.18))*np.exp(-T(.18)*20),x+d,v)
    x+=.85 if x<B('trace') else .7
q=T(1.); add(fx,filt(rng.standard_normal(len(q)),'bandpass',[400,5000])*q**2.5,B('face')-1.,.16)
n7=L['n7'][1]; add(fx,np.sin(2*np.pi*(900*T(.5)-800*T(.5)**2))*np.exp(-T(.5)*4),n7+.02,.14)
for j,n in enumerate((88,91,95,100)): add(fx,box(n,1.2),n7+.35+j*.06,.09)
# dun dun DUUUN
a=B('caught'); sting(a-.42,[50,53],.12,.2); sting(a-.21,[50,53],.12,.2); sting(a,[37,49,52,55,58],.15,1.7)
for j in range(6): add(fx,mar(72+j*3,.25),L['b6'][0]+.55+j*.05,.12)
# réparation : boîte à musique en majeur
F=B('fix'); 
for j,nn in enumerate((74,78,81,86,85,81,78,81,83,79,76,79)): add(fx,box(nn),F+.05+j*.3,.13); (j%4==0) and [add(fx,piz(z,.9),F+.05+j*.3,.12) for z in(50,57,62)]
for k in range(3): add(fx,noise(.07,'bandpass',[900,3000],60)+.5*mar(86,.07),F+.35+k*.3,.35)
q=T(.25); add(fx,np.sin(2*np.pi*(300*q+1400*q*q))*np.exp(-q*12),L['n9'][0]+1.2,.3); add(fx,np.sin(2*np.pi*(400*q+1200*q*q))*np.exp(-q*12),L['s2'][0]-.15,.3)
q=T(END-JP); add(fx,np.sin(2*np.pi*(350*q+700*q*q))*np.minimum(1,q*20)*.6,JP,.16)
for k in range(2): add(fx,noise(.11,'bandpass',[700,4500],35),END-.24+k*.11,.8)
for n in('hill','int1','int2','int3','line','trace','fix'):
    q=T(.22); add(fx,filt(rng.standard_normal(len(q)),'bandpass',[700,4000])*np.sin(np.pi*q/.22)**2,B(n)-.11,.09)
fx=fx[:N]; vo=np.zeros((N,2))
for i,(a,b) in L.items(): x,_=sf.read(f'v/{i}.wav'); add(vo,x,a,1.,{'bipo':-.1,'souris':.12,'hibou':.1,'monstre':.1}.get(V[i]['who'],0))
rms=lambda x:np.sqrt((x**2).mean()); mu*=.08/rms(mu[g>.9])
for a,b in L.values(): m=(t>a-.05)&(t<b); fx[m]*=.62
sf.write('v/mix.wav',np.tanh(vo+mu+fx*.8),SR); print('ok',abs(fx).max())
