import sys; sys.path.append('../..')
from sonlib import *
from orchestre import Orch
L=lines; B=lambda n:S[n][0]; E=lambda n:S[n][1]; GO=X['go']; o=Orch(); t=np.arange(N)/SR
P0=B('off')+.25; P1=B('bonjour')+.25; AR=B('frein')+.95
def stab(x,ns,v=104,d=.3): [o.n('cuivres',n,x,d,v) for n in ns]; o.n('tuba',ns[0]-24,x,d+.1,110); o.dr('crash',x,88)
# galop du bus fou, en ré mineur, de plus en plus rapide
CH=[(62,65,69),(62,65,69),(58,62,67),(61,64,69)]; BA=[38,45,38,45,43,38,45,40]; ME=[74,77,81,77,79,77,76,74,79,82,86,82,81,79,77,76]
def galop(x0,x1,d0,d1,niv):
    x=x0; k=0
    while x<x1-.04:
        q=(x-x0)/(x1-x0); d=d0+(d1-d0)*q; m=(k//8)%4
        if k%2: [o.n('pizz',n,x,d*.7,80) for n in CH[m]]; o.dr('caisse',x,46+10*niv)
        else: o.n('tuba',BA[(k//2)%8],x,d*.9,98); o.n('contrebasse',BA[(k//2)%8]+12,x,d*.9,86); o.dr('kick',x,76)
        o.dr('bois' if k%4<2 else 'bois2',x,44); o.dr('bois2',x+d*.5,34)
        if niv>1: o.n('xylo',ME[k%16],x,d*.7,78,88); o.n('xylo',ME[k%16]-(1 if k%3 else -2),x+d*.5,d*.4,60,88)
        if niv>2: o.n('violons',ME[(k//2)%16],x,d*1.1,76,40)
        x+=d; k+=1
stab(.02,(62,65,68,74),112,.5); [o.n('tremolo',n,.1,E('vide')-.15,70) for n in(62,65,68)]
for j in range(8): o.n('timbales',38+(j%2)*7,.1+j*.12,.1,84)
stab(B('accuse')+.02,(61,64,70)); galop(B('accuse')+.2,B('mare'),.21,.2,1)
stab(B('mare')+.02,(62,65,68,74)); galop(B('mare')+.2,B('gauche'),.2,.19,2)
[o.n('violons',60+j,B('gauche')+j*.07,.08,80) for j in range(int((B('vire')-B('gauche'))/.07))]
stab(B('vire')+.02,(62,66,69,74),110,.5); galop(B('vire')+.2,B('court'),.18,.17,3)
[o.n('basson',n,L['h2'][1]+.04+j*.11,.1,92) for j,n in enumerate((45,38))]
galop(B('bouton'),B('ours'),.2,.19,2)
# le chauffeur court : clarinette moqueuse
x=B('ours'); k=0
while x<E('ours')-.05: o.n('clarinette',(74,73,74,77,76,74,73,70)[k%8],x,.13,90,80); (k%2==0) and (o.n('tuba',(38,45)[(k//2)%2],x,.16,100),o.dr('kick',x,70)); (k%2) and o.dr('rim',x,64); x+=.16; k+=1
i0=B('indice'); i1=E('indice'); [o.n('tremolo',n,i0+j*(i1-i0)/7,i1-i0-j*(i1-i0)/7-.03,60+j*8) for j,n in enumerate((57,62,65,68,71))]
h0=B('antenne'); stab(h0+.02,(62,65,69,74)); r0=h0+(E('antenne')-h0)*.36; [o.n('harpe',n,r0+j*.03,1.1,96) for j,n in enumerate((62,65,69,74,77,81,86,89))]; [o.n('choeur',n,r0,E('antenne')-r0,84) for n in(62,66,69,74)]; o.dr('crash',r0,96)
galop(B('telec'),P0-.02,.17,.13,3)
# silence, puis soulagement
[o.n('celesta',n,AR+.75+j*.1,.5,66) for j,n in enumerate((74,78,81))]
s0=B('sauve')
for j,(q,ns) in enumerate(((0,(62,66,69,74)),(.16,(62,66,69,74)),(.32,(67,71,74,79)),(.64,(69,73,76,81)),(.96,(74,78,81,86)))):
    if s0+q<E('sauve')-.05: [o.n('trompettes',n,s0+.03+q,.2,98) for n in ns]; o.n('tuba',ns[0]-24,s0+.03+q,.2,98); o.dr('clap',s0+.03+q,86)
[o.n('celesta',n,P1+j*.09,.5,84) for j,n in enumerate((74,78,81,86))]
y0=L['b5'][1]; [o.n('tremolo',n,y0-.35,.5,66) for n in(56,59,62)]; stab(B('non')+.02,(61,64,67,70),110,.5); galop(B('non')+.2,END-.05,.19,.13,3); [o.n('timbales',38,END-.5+j*.06,.06,60+6*j) for j in range(8)]
mu=o.wav(N); g=np.ones(N)
def dip(a,z,v,at=.05,re=.2):
    global g; g=np.minimum(g,1-(1-v)*np.clip(np.minimum((t-a)/at,(z-t)/re+1),0,1))
for i,(a,z) in L.items(): dip(a-.05,z+.03,.2 if i in('s1','o1','h1','o2') else .26)
dip(B('court')+.02,L['h2'][1]-.02,0,.04,.03); dip(P0,AR+.7,0,.03,.05)
mu=mu*g[:,None]
# ---- bruitages
def boom(d=.5,f0=48): q=T(d); return np.sin(2*np.pi*(f0*q+6*(1-np.exp(-q*30))))*np.exp(-q*8)
def souffle(d,lo,hi): q=T(d); return filt(rng.standard_normal(len(q)),'bandpass',[lo,hi])*np.sin(np.pi*q/d)**2
def gliss(d,f0,f1): q=T(d); return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*q/d)/SR)*np.sin(np.pi*q/d)
def crisse(d,f0=1500,f1=900): q=T(d); ph=2*np.pi*np.cumsum(f0+(f1-f0)*q/d+60*np.sin(2*np.pi*23*q)+rng.standard_normal(len(q))*120)/SR; return filt(np.tanh(2*np.sin(ph))+.5*rng.standard_normal(len(q)),'bandpass',[700,4500])*np.minimum(1,q*25)*np.minimum(1,(d-q)*12)*.5
def moteur(a,z,f0,f1,v):
    n=int((z-a)*SR); q=np.arange(n)/SR; f_=f0+(f1-f0)*q/(z-a)+3*np.sin(2*np.pi*5*q); p=np.cumsum(f_)/SR; w=sum(np.sin(2*np.pi*p*k)/k for k in range(1,9))*(.75+.25*np.sin(np.pi*p))+.25*filt(rng.standard_normal(n),'lowpass',500)
    add(fx,filt(w,'lowpass',900)*np.minimum(1,q*12)*np.minimum(1,(z-a-q)*12),a,v)
def klaxon(d=.45): q=T(d); return np.tanh(1.5*(np.sin(2*np.pi*349*q)+np.sin(2*np.pi*440*q)+.5*np.sin(2*np.pi*698*q)))*np.minimum(1,q*60)*np.minimum(1,(d-q)*25)
def ding(m=88,d=1.): q=T(d); w=2*np.pi*440*2**((m-69)/12)*q; return (np.sin(w)+.4*np.sin(2.76*w)*np.exp(-q*6))*np.exp(-q*5)*np.minimum(1,q*800)
def bip(f_=1480): q=T(.09); return np.sin(2*np.pi*f_*q)*np.minimum(1,q*200)*np.minimum(1,(.09-q)*200)
for a,z,f0,f1,v in((0,B('mare'),62,74,.16),(B('mare'),B('court'),74,92,.15),(B('court'),B('indice'),78,90,.11),(B('indice'),B('antenne'),84,96,.15),(B('antenne'),P0,92,122,.15),(P0,P0+.35,100,35,.15),(y0-.1,B('non'),30,60,.25),(B('non'),END,55,120,.3)): moteur(a,z,f0,f1,v)
add(fx,klaxon(.3),0,.28); add(fx,klaxon(.22),.36,.2); add(fx,souffle(.5,300,5000),0,.6); add(fx,boom(.5,46),.02,1.)
# le bip de l'antenne, calé sur les phares : indice sonore discret, fort à la révélation
k=0
while k/2.2<END:
    x=k/2.2; k+=1
    if x<P0-.05 or x>=P1: add(fx,bip(),x,.34 if B('antenne')<=x<E('telec') else .2 if x>=P1 and x<B('non') else .07,.1)
add(fx,boom(.3,70),B('accuse')+.02,.7); add(fx,gliss(.2,300,700),B('moi')+.02,.25)
add(fx,souffle(.5,300,4000),B('mare'),.55); add(fx,ding(81,.7),GO+.05,.16)
add(fx,crisse(.75,1100,1500),B('gauche')+.12,.3); add(fx,crisse(E('vire')-B('vire')-.1),B('vire'),.55,-.2); add(fx,boom(.5,50),E('vire')-.25,1.); add(fx,souffle(.5,200,1800),B('vire')+.3,.5)
d_=(L['h2'][1]+.1); add(fx,gliss(.45,900,350),B('court'),.14)
bt=B('bouton')
for j in range(int((E('bouton')-bt)*.55/.2)+1): add(fx,noise(.05,'bandpass',[900,3500],90),bt+.02+j*.2,.45,.3)
add(fx,ding(88),bt+.04,.34,.2); add(fx,ding(84),bt+.2,.3,.2)
x=B('ours')+.05
while x<E('ours'): add(fx,boom(.1,120),x,.4); add(fx,noise(.06,'bandpass',[500,3000],60),x,.3); x+=.157
for j in range(3): add(fx,gliss(.1,500+80*j,900),B('ours')+.3+j*.45,.13,.3)
q0,q1=L['b3']; c0=q0+(q1-q0)*.42; st=(q1-c0)/3
for j in range(3): add(fx,box(74+j*3,.6),c0+j*st,.42); add(fx,boom(.35,58),c0+j*st,.9); add(fx,boom(.3,52),c0+j*st+.17,.6)
add(fx,souffle(.3,500,7000),r0-.2,.5); add(fx,boom(.5,44),r0,1.)
q=T(.5); [add(fx,np.sin(2*np.pi*(500*q+4*np.sin(2*np.pi*14*q)))*np.sin(np.pi*q/.5),B('telec')+.1+j*.6,.13) for j in range(2)]
add(fx,noise(.05,'highpass',2500,150),P0,1.1); add(fx,gliss(.45,900,90),P0+.02,.35)
add(fx,crisse(AR-B('frein'),1700,800),B('frein'),.7); add(fx,boom(.5,55),AR,1.); add(fx,souffle(.5,1500,8000),AR+.05,.3)
q=T(.34); cr=np.tanh(3*np.sin(2*np.pi*(150+60*q/.34)*q))*(.5+.5*np.sign(np.sin(2*np.pi*38*q)))*np.sin(np.pi*q/.34); add(fx,filt(cr,'bandpass',[250,2600]),AR+.22,.75,.4)
[add(fx,noise(.1,'highpass',3000,30),s0+.05+j*.07,.16,rng.uniform(-.8,.8)) for j in range(10)]
add(fx,souffle(.35,500,6000),END-.35,.6)
fx=fx[:N]; vo=np.zeros((N,2)); vz=np.zeros(N,bool)
for i,(a,z) in L.items(): x,_=sf.read(f'v/{i}.wav'); add(vo,x if i!='n1' else filt(x,'bandpass',[180,5500])*1.1,a,1.,{'bipo':.05,'souris':-.05,'monstre':-.08,'hibou':.05,'narr':0}[V[i]['who']]); vz|=(t>a)&(t<z)
ir=rng.standard_normal((int(.18*SR),2))*np.exp(-np.arange(int(.18*SR))/SR*30)[:,None]; ir=np.stack([filt(ir[:,k],'bandpass',[300,5000]) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); vo+=.11*np.stack([fftconvolve(vo[:,k],ir[:,k])[:N] for k in(0,1)],1)
rms=lambda x:np.sqrt((x**2).mean()); mu*=.10/rms(mu[(g>.9)&(abs(mu[:,0])>1e-4)])
gf=np.ones(N)
for i,(a,z) in L.items(): gf=np.minimum(gf,1-.76*np.clip(np.minimum((t-a+.05)/.05,(z+.08-t)/.08),0,1))
fx=np.tanh(fx*gf[:,None]*.9)
print('voix',rms(vo[vz]),'musique',rms(mu[g>.9]),'sous voix',rms(mu[vz]),'fx sous voix',rms(fx[vz]*.8),'fx pic',abs(fx).max())
sf.write('v/mix.wav',np.tanh(vo+mu+fx*.8),SR)
