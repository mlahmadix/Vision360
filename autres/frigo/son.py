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
beat=END/96
ch=[(48,[64,67,72]),(45,[64,69,72]),(50,[65,69,74]),(43,[65,71,74]),(48,[64,67,72]),(40,[64,67,71]),(41,[65,69,72]),(43,[65,71,74])]
mel=[[(0,79),(.67,76),(1,79),(2,84),(3,81)],[(0,81),(1,79),(1.67,76),(2,72),(3,76)],[(0,77),(.67,81),(1,86),(2,84),(2.67,81),(3,77)],[(0,79),(1,74),(2,79),(2.67,78),(3,79)],
[(0,79),(.67,76),(1,79),(2,84),(3,88)],[(0,86),(.67,83),(1,79),(2,76),(3,79)],[(0,81),(1,84),(1.67,81),(2,77),(3,81)],[(0,83),(.67,81),(1,79),(2,74),(2.67,77),(3,71)]]
for b in range(24):
    r,cs=ch[b%8]; t0=b*4*beat
    for k,n in((0,r),(2,r+7 if r<45 else r-5)): add(mu,piz(n,.8),t0+k*beat,.5)
    for k in(1,3):
        for j,n in enumerate(cs): add(mu,piz(n),t0+k*beat+j*.006,.13,(j-1)*.4)
    for k,n in mel[b%8]: 
        add(mu,mar(n),t0+k*beat,.3,.15); 
        if b>=8 and b%2: add(mu,box(n+12),t0+k*beat,.05,-.4)
    for k in range(4):
        add(mu,noise(.08,'highpass',7000,60),t0+(k+.67)*beat,.05,.3); 
        if k%2: add(mu,noise(.12,'bandpass',[1200,4000],40),t0+k*beat,.13,-.1)
        else: add(mu,np.sin(2*np.pi*(55*T(.2)+4*(1-np.exp(-T(.2)*40))))*np.exp(-T(.2)*18),t0+k*beat,.35)
mu[:SR*3]+=mu[N:N+SR*3]; mu=mu[:N]
# automation : silences comiques + voix devant
t=np.arange(N)/SR;g=np.ones(N)
def dip(a,b,v,at=.08,re=.25): 
    global g; g=np.minimum(g,1-(1-v)*np.clip(np.minimum((t-a)/at,(b-t)/re+1),0,1))
for a,b in lines.values(): dip(a-.08,b+.05,.42)
yv=lines['y1'][1]-1.5
dip(yv,S['k2'][0],0,.12,.05); dip(lines['m1'][1]+.05,doors[4][0],0,.05); dip(doors[4][1],S['card'][0],0,.04,.03); dip(lines['y2'][1]-1.0,S['k4'][0],0,.3,.05)
mu*=g[:,None]
# bruitages
def step(): return np.sin(2*np.pi*90*T(.12))*np.exp(-T(.12)*40)+.35*noise(.12,'lowpass',900,45)
def steps(a,b,g0,p): 
    x=a
    while x<b: add(fx,step(),x,g0,p); x+=np.pi/8
steps(.2,3,.3,.5); steps(S['k2'][0],S['k2'][1]-.6,.22,.5); steps(S['k4'][0],END-.1,.25,.6)
for a,b in doors:
    q=T(.13); add(fx,np.sin(2*np.pi*(180*q+900*q*q))*np.exp(-q*22)*.7+noise(.13,'bandpass',[500,2500],25)*.5,a,.5)
    for j,n in enumerate((84,88,91)): add(fx,box(n,1.),a+.06+j*.045,.07,.2*j-.2)
    add(fx,np.sin(2*np.pi*70*T(.3))*np.exp(-T(.3)*16)+.4*noise(.3,'lowpass',1500,30),b-.03,.65)
    for j in range(4): add(fx,mar(96+j*2,.15),b+.02+j*.05,.03,(-1)**j*.5)
def drone(a,b,ns,gg): 
    q=T(b-a); e=np.minimum(1,q/.4)*np.minimum(1,(b-a-q)/.3); add(fx,sum(np.sin(2*np.pi*f(n)*q+.4*np.sin(2*np.pi*4.5*q)) for n in ns)*e,a,gg)
drone(yv+.05,S['k2'][0],[38,45,50,53],.05)
for j,n in enumerate((76,74,72,69)): add(fx,box(n),lines['m1'][1]+.3+j*.36,.16)
drone(lines['m1'][1]+.2,doors[4][0]+.1,[57,60,64],.022)
for j in range(3):  # grillons
    for k in range(3):
        q=T(.045); add(fx,np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.045)**2,doors[4][1]+.35+j*.45+k*.062,.09,.4)
c0=S['card'][0]; add(fx,box(76,1.4),c0+.12,.35); add(fx,box(72,1.6),c0+.6,.35)
q=T(.45); add(fx,np.sin(2*np.pi*(150*q+60*np.sin(2*np.pi*9*q)/(9)*np.exp(-q*4)*3))*np.exp(-q*7),land,.5); add(fx,step(),land,.6)
q=T(.35); 
for a in(land-.35,): add(fx,np.sin(2*np.pi*(1300*q-1250*q*q))*.25*np.minimum(1,q*20),a,.25)
for j,n in enumerate((60,59,58,57)): # trombone triste
    d=.17 if j<3 else .55; q=T(d); w=2*np.pi*f(n)*q+(.25*np.sin(2*np.pi*6*q) if j==3 else 0); add(fx,sum(np.sin(k*w)/k for k in range(1,7))*np.minimum(1,q*50)*np.minimum(1,(d-q)*30),lines['y2'][1]+.05+j*.18,.11)
for n in('i1','k2','i2','k3','i3','i4','k4'): 
    q=T(.22); add(fx,filt(rng.standard_normal(len(q)),'bandpass',[700,4000])*np.sin(np.pi*q/.22)**2,S[n][0]-.11,.09)
fx=fx[:N]
vo=np.zeros((N,2))
for i,(a,b) in lines.items(): x,_=sf.read(f'v/{i}.wav'); add(vo,x,a,1.0,{'kevin':.12,'carotte':-.12}.get(V[i]['who'],0))
rms=lambda x:np.sqrt((x**2).mean()); 
print('voix',rms(vo[abs(vo[:,0])>.02]),'mus',rms(mu[g>.95]),'fx pic',abs(fx).max())
mu*=.085/rms(mu[g>.95])
sf.write('v/mix.wav',np.tanh((vo+mu+fx*.8)*1.0),SR)
