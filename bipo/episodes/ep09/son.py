import sys; sys.path.append('../..')
from sonlib import *
from orchestre import Orch
L=lines; B=lambda n:S[n][0]; GO=X['go']; DR=X['dring']; TA=X['tamp']; o=Orch(); t=np.arange(N)/SR
b=60/144  # panique à l'école, en do mineur
def stab(x,ns,v=104,d=.3): [o.n('cuivres',n,x,d,v) for n in ns]; o.n('tuba',ns[0]-24,x,d+.1,110); o.dr('crash',x,90)
# 1. tampons : deux coups d'orchestre, montée de panique
stab(.1,(60,63,66,72)); stab(B('slam2')+.1,(61,64,67,73)); stab(B('verdict')+.02,(59,62,65,71))
for j in range(int((B('verdict')-.4)/.1)): o.n('tremolo',60+(j//5),.35+j*.1,.12,58); o.n('xylo',(84,83,87,83)[j%4],.35+j*.1,.07,64)
x=B('verdict')
for k_ in range(int((L['h1'][1]-x)/(b/2))): o.n('basson',(48,47,46,45,44,43,42,41)[k_%8],x+k_*b/2,b*.4,88); (k_%2) and o.dr('caisse',x+k_*b/2,56)
# 2. le génie : fanfare en do majeur
g0=B('genie'); [o.n('harpe',n,g0-.12+j*.025,.9,88) for j,n in enumerate((60,64,67,72,76,79,84,88))]
for q,ns in((0,(60,64,67,72)),(b*.67,(60,64,67,72)),(b,(65,69,72,77)),(b*2,(67,71,74,79)),(b*3,(72,76,79,84))):
    if g0+.05+q<B('triche')-.1: [o.n('trompettes',n,g0+.05+q,b*.6,102) for n in ns]; o.n('tuba',ns[0]-24,g0+.05+q,b*.6,98); o.dr('caisse',g0+.05+q,86)
[o.n('choeur',n,g0+.05,B('triche')-g0-.1,70) for n in(60,64,67)]
stab(B('triche')+.02,(58,61,64,70)); [o.n('timbales',40,B('triche')+.3+j*.12,.1,80) for j in range(8)]
# 3. contre-la-montre : la musique accélère jusqu'à la sonnerie
x=GO+.35; k_=0; BA=[36,36,43,36,32,32,39,32,41,41,36,41,43,43,38,31]; CH_=[(60,63,67),(60,63,68),(60,65,68),(59,62,67)]; ME=[72,75,79,75,80,79,75,72,77,80,84,80,83,79,74,71]
while x<B('indice')-.05:
    q=(x-GO)/(DR-GO); d=b/2*(1.08-.28*q); m=(k_//8)%4; o.n('pizz',CH_[m][k_%3],x,d*.6,70+20*q,40); o.dr('bois' if k_%2 else 'bois2',x,50+20*q)
    if k_%2==0: o.n('contrebasse',BA[(k_//2)%16]+12,x,d*1.7,96); o.n('tuba',BA[(k_//2)%16],x,d*1.2,80); o.dr('kick',x,76)
    else: o.dr('rim',x,58)
    if x>B('liste'): o.n('xylo',ME[k_%16],x,d*.6,76,90)
    if x>B('facile') and k_%2==0: o.n('clarinette',ME[(k_//2)%16]-12,x,d*1.8,78,80)
    x+=d; k_+=1
i0=B('indice')
for j,n in enumerate((60,63,66,69,72)): o.n('tremolo',n,i0+j*(DR-i0)/7,DR-i0-j*(DR-i0)/7-.03,62+j*8)
# 4. révélation
r0=S['envers'][0]+(S['envers'][1]-S['envers'][0])*.5; stab(DR+.02,(60,64,67,72),108,.5); [o.n('choeur',n,DR+.05,S['envers'][1]-DR,86) for n in(60,64,67,72)]
[o.n('harpe',n,r0+j*.03,1.2,98) for j,n in enumerate((60,62,64,67,69,72,74,76,79,81,84,88))]; [o.n('trompettes',n,r0+.38,.45,108) for n in(67,72,76,79)]; o.dr('crash',r0+.38,104)
[o.n('basson',n,L['h3'][1]+.08+j*.16,.15,86) for j,n in enumerate((48,42))]
# 5. fête, puis arrêt net sur « Et moi ? »
v0=B('vingt'); k_=0; fin_=B('moi')+.5
while v0+k_*b/2<fin_-.05:
    x=v0+k_*b/2; o.dr('kick' if k_%2==0 else 'clap',x,92); o.n('tuba',(36,43,41,43)[(k_//2)%4],x,b*.4,96) if k_%2==0 else [o.n('trompettes',n,x,b*.3,86) for n in(64,67,72)]; o.n('xylo',(84,88,91,88,89,86,83,86)[k_%8],x,b*.4,90); k_+=1
[o.n('celesta',n,L['b6'][1]+.06+j*.12,.6,72) for j,n in enumerate((79,75,72))]
o.n('contrebasse',36,B('zero'),.9,90); [o.n('timbales',36,TA+j*.05,.05,60+7*j) for j in range(8)]
mu=o.wav(N); g=np.ones(N)
def dip(a,z,v,at=.07,re=.2):
    global g; g=np.minimum(g,1-(1-v)*np.clip(np.minimum((t-a)/at,(z-t)/re+1),0,1))
for i,(a,z) in L.items(): dip(a-.05,z+.03,.18 if i in('s1','o1','h1') else .25)
dip(B('oups')-.02,L['h3'][1]+.02,0,.04,.03); dip(fin_,L['b6'][1],0,.03,.03); dip(L['h4'][0]-.02,TA-.01,.1,.04,.03)
mu=mu*g[:,None]
# ---- bruitages
def boom(d=.5,f0=48): q=T(d); return np.sin(2*np.pi*(f0*q+6*(1-np.exp(-q*30))))*np.exp(-q*8)
def souffle(d,lo,hi): q=T(d); return filt(rng.standard_normal(len(q)),'bandpass',[lo,hi])*np.sin(np.pi*q/d)**2
def clic(): return noise(.05,'highpass',2500,180)+.8*noise(.05,'bandpass',[300,1500],90)
def vaisselle(v=1): q=T(.35); f=rng.uniform(1900,3600); return v*(np.sin(2*np.pi*f*q)+.6*np.sin(2*np.pi*f*1.51*q)+.4*np.sin(2*np.pi*f*2.32*q))*np.exp(-q*17)*.4
def carton(): return noise(.12,'bandpass',[180,1400],38)+.6*boom(.12,110)
def gliss(d,f0,f1): q=T(d); return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*q/d)/SR)*np.sin(np.pi*q/d)
def grouik(d): q=T(d); f=70+45*np.sin(2*np.pi*3.1*q)+30*np.sin(2*np.pi*7.3*q); return np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR)*(.55+.45*np.sin(2*np.pi*19*q)))*np.sin(np.pi*q/d)**.5
def papier(): return noise(.16,'highpass',1800,26)*.8+noise(.16,'bandpass',[600,2500],20)*.4
def tampon(x,v=1.): add(fx,boom(.5,44),x,1.35*v); add(fx,noise(.14,'bandpass',[150,1800],36),x,1.1*v); add(fx,papier(),x+.05,.4*v)
add(fx,souffle(.12,500,6000),0,.6); tampon(.1); tampon(B('slam2')+.1)
for j in range(6): add(fx,papier(),B('verdict')+.05+j*.19,.4,rng.uniform(-.7,.7))
w=B('verdict')+(S['verdict'][1]-B('verdict'))*.6; add(fx,clic(),w,1.0); add(fx,boom(.3,60),w,.6); add(fx,souffle(.25,600,6000),w-.1,.35)
[add(fx,box(n,.9),g0+.05+j*.07,.2,(-1)**j*.4) for j,n in enumerate((84,88,91,96,100))]; [add(fx,noise(.1,'highpass',3000,30),g0+.1+j*.06,.16,rng.uniform(-.8,.8)) for j in range(9)]
for j in range(12): add(fx,papier(),B('triche')+.1+j*.12,.26,(-1)**j*.6); (j%2) and add(fx,boom(.1,130),B('triche')+.2+j*.12,.35)
add(fx,boom(.4,46),B('menace'),1.); add(fx,box(79,.5),GO,.4); add(fx,box(74,.5),GO+.1,.4)
x=DR-np.floor(DR-GO)
while x<DR-.02: add(fx,noise(.03,'bandpass',[2200,6000],140),x,.5,.2); (x+.5<DR) and add(fx,noise(.03,'bandpass',[1500,4000],140),x+.5,.3,-.2); x+=1
add(fx,papier(),B('anti')+.05,.7,.1); add(fx,gliss(.22,400,900),B('anti')+.02,.3)
for j in range(4): add(fx,noise(.05,'bandpass',[1500,6000],80),B('liste')+.2+j*.16,.35,.3)
x=B('facile')+(S['facile'][1]-B('facile'))*.62; [add(fx,noise(.04,'highpass',2500,90),x-.2+j*.05,.4,.2) for j in range(4)]; add(fx,box(91,.8),x+.02,.3)
add(fx,papier(),B('six')+.02,.6,-.4); add(fx,papier(),B('six')+(S['six'][1]-B('six'))*.35,.6,.4)
q0,q1=L['b4']; c0=q0+(q1-q0)*.45; st=(q1-c0)/3
for j in range(3): add(fx,box(74+j*3,.6),c0+j*st,.42); add(fx,boom(.35,58),c0+j*st,.9); add(fx,boom(.3,52),c0+j*st+.17,.6)
q=T(.55); add(fx,(np.sin(2*np.pi*1950*q)+.7*np.sin(2*np.pi*2480*q)+.4*np.sin(2*np.pi*3910*q))*(np.sin(2*np.pi*24*q)>-.2)*np.minimum(1,(.55-q)*12)*.4,DR,.5); add(fx,boom(.6,42),DR,.9)
add(fx,gliss(.42,300,1500),r0-.04,.4); add(fx,souffle(.42,500,7000),r0-.04,.6); add(fx,boom(.5,44),r0+.38,1.)
for k in range(3): q=T(.045); add(fx,np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.045)**2,B('oups')+.3+k*.062,.12,.5)
q=T(1.2); add(fx,filt(rng.standard_normal(len(q)),'bandpass',[500,3500])*(.6+.4*np.sin(2*np.pi*9*q))*np.sin(np.pi*q/1.2),v0,.22); [add(fx,gliss(.18,700,1500),v0+.1+j*.23,.12,(-1)**j*.5) for j in range(4)]
q=T(.4); u_=q/.4; add(fx,filt(rng.standard_normal(len(q)),'bandpass',[500,4500])*abs(np.sin(2*np.pi*(9*u_-6*u_*u_)))*(1-u_)**.5,fin_,.5)
add(fx,souffle(.35,300,2500),B('zero')+.08,.3); add(fx,gliss(.42,1100,250),TA,.35); add(fx,souffle(.42,400,6000),TA,.7)
fx=fx[:N]; vo=np.zeros((N,2)); vz=np.zeros(N,bool)
for i,(a,z) in L.items(): x,_=sf.read(f'v/{i}.wav'); add(vo,x,a,1.,{'bipo':-.08,'souris':.05 if i!='s2' else 0,'monstre':.08 if i!='o3' else .5,'hibou':-.05 if i!='h3' else -.5}[V[i]['who']]); vz|=(t>a)&(t<z)
# petite pièce : la voix n'est plus « collée » sur l'image
ir=rng.standard_normal((int(.22*SR),2))*np.exp(-np.arange(int(.22*SR))/SR*26)[:,None]; ir=np.stack([filt(ir[:,k],'bandpass',[300,5000]) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); vo+=.13*np.stack([fftconvolve(vo[:,k],ir[:,k])[:N] for k in(0,1)],1)
rms=lambda x:np.sqrt((x**2).mean()); mu*=.10/rms(mu[(g>.9)&(abs(mu[:,0])>1e-4)])
gf=np.ones(N)
for i,(a,z) in L.items(): gf=np.minimum(gf,1-(.93 if i=='s1' else .78 if i in('o1','b5','b6') else .8)*np.clip(np.minimum((t-a+.05)/.05,(z+.08-t)/.08),0,1))
fx=np.tanh(fx*gf[:,None]*.9)
print('voix',rms(vo[vz]),'musique',rms(mu[g>.9]),'sous voix',rms(mu[vz]),'fx sous voix',rms(fx[vz]*.8),'fx pic',abs(fx).max())
sf.write('v/mix.wav',np.tanh(vo+mu+fx*.8),SR)
