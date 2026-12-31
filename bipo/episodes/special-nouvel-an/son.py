import sys; sys.path.append('../..')
from sonlib import *
from orchestre import Orch
L=lines; B=lambda n:S[n][0]; E=lambda n:S[n][1]; ST=X['stop']; POP=X['pop']; MI=X['minuit']; o=Orch(); t=np.arange(N)/SR
a0,b0=L['s1']; d3=(b0-a0)/3
# 1. compte à rebours : roulement et accords qui montent
for j,ns in enumerate(((60,64,67),(62,65,69),(64,67,72))): [o.n('cuivres',n,a0+j*d3,d3*.7,96) for n in ns]; o.n('timbales',36+2*j,a0+j*d3,.3,110); o.dr('kick',a0+j*d3,100)
for j in range(int((ST-.05)/.06)): o.dr('caisse',.02+j*.06,34+int(50*j*.06/ST))
# 2. l'horloge bloquée : tout s'arrête, puis petite marche boiteuse « tic... tic... »
[o.n('basson',n,ST+.34+j*.13,.12,84) for j,n in enumerate((55,51,48))]
b=.27; x=B('unun')+.05; k=0; BA=[36,43,34,41,32,39,31,43]; CH=[(60,63,67),(58,62,65),(56,60,63),(59,62,67)]; ME=[72,75,79,78,79,75,72,74,70,74,77,76,77,74,70,71]
while x<B('indice')-.05:
    q=(x-ST)/(B('indice')-ST); m=(k//4)%4; [o.n('pizz',n,x,b*.5,58+20*q,44) for n in CH[m]] if k%2 else (o.n('contrebasse',BA[(k//2)%8]+12,x,b*1.5,92),o.n('tuba',BA[(k//2)%8],x,b,70))
    o.dr('bois' if k%2 else 'bois2',x,62); 
    if x>B('accuse') and k%2==0: o.n('clarinette',ME[(k//2)%16],x,b*1.7,74,84)
    if x>B('sans'): o.n('celesta',ME[k%16]+12,x,b*.6,62,90)
    if x>B('pousse'): o.n('tremolo',60+k%5,x,b,70)
    x+=b; k+=1
i0=B('indice'); i1=B('gruyere')
for j,n in enumerate((60,63,66,69)): o.n('tremolo',n,i0+j*(i1-i0)/6,i1-i0-j*(i1-i0)/6-.05,60+j*9)
[o.n('cuivres',n,i1+.05,.5,104) for n in(60,64,67,72)]; [o.n('harpe',n,i1+.02+j*.025,1,92) for j,n in enumerate((60,64,67,72,76,79,84))]; o.dr('crash',i1+.05,88)
[o.n('basson',n,L['s3'][1]+.05+j*.13,.12,82) for j,n in enumerate((48,42))]
for j in range(int((POP-B('pop'))/.055)): o.n('tremolo',60+j,B('pop')+j*.055,.08,76); o.dr('caisse',B('pop')+j*.055,40+4*j)
# 3. minuit : « Ce n'est qu'un au revoir » (air traditionnel), puis accélération folle
M=[(65,1.5),(65,.5),(65,1),(69,1),(67,1.5),(65,.5),(67,1),(69,1),(65,1.5),(65,.5),(69,1),(72,1),(74,3),(74,1),(72,1.5),(69,.5),(69,1),(65,1),(67,1.5),(65,.5),(67,1),(69,1),(65,1.5),(62,.5),(62,1),(60,1),(65,3),(74,1)]
AC=[(53,57,60),(48,52,58),(53,57,60),(46,53,58),(53,57,60),(48,52,58),(50,53,58),(53,57,60)]
x=MI+.05; pos=0; i=0; fin_=L['b6'][0]-.06
while x<fin_:
    bt=.30 if x<B('attention') else .30-.17*min(1,(x-B('attention'))/(B('mois')-B('attention'))) ; n,l=M[i%len(M)]; q=0 if x<B('mois') else min(5,int((x-B('mois'))/.6)+1); dd=min(l*bt,fin_-x)
    [o.n(z,n+w+q,x,dd*.92,v_) for z,w,v_ in(('trompettes',0,96),('violons',12,86),('xylo',12,84))]
    for s_ in np.arange(0,l,.5):
        y=x+s_*bt
        if y>fin_: break
        m=int(pos+s_)//4%8; 
        if (pos+s_)%1==0: o.n('tuba',AC[m][0]-12+q,y,bt*.8,90); o.dr('kick' if (pos+s_)%2==0 else 'clap',y,92)
        else: [o.n('pizz',w+12+q,y,bt*.4,74) for w in AC[m]]; o.dr('hat',y,60)
    x+=l*bt; pos+=l; i+=1
[o.n('choeur',n,MI+.05,E('fete')-MI-.1,76) for n in(65,69,72)]; o.dr('crash',MI+.03,112)
n0=L['b6'][1]; [o.n('celesta',n,n0+.05+j*.1,.5,76) for j,n in enumerate((76,76,76)) if n0+.05+j*.1<B('fin')]
f0_=B('fin'); [o.n('harpe',n,f0_+j*.035,.6,84) for j,n in enumerate((84,81,77,74,72,69,65,62,60,57,53))]; [o.n('timbales',36,f0_+.9+j*.06,.06,54+5*j) for j in range(10)]; [o.n('cuivres',n,f0_+.92,.5,80) for n in(55,59,62,65)]
mu=o.wav(N); g=np.ones(N)
def dip(a,z,v,at=.07,re=.2):
    global g; g=np.minimum(g,1-(1-v)*np.clip(np.minimum((t-a)/at,(z-t)/re+1),0,1))
for i,(a,z) in L.items(): dip(a-.05,z+.03,.3 if i in('b5','o3','s1') else .25)
dip(ST+.02,ST+.3,.0,.02,.03); dip(B('gouter')-.02,L['s3'][1]+.02,0,.04,.03); dip(fin_,L['b6'][1],0,.03,.03)
mu=mu*g[:,None]
# ---- bruitages
def boom(d=.5,f0=48): q=T(d); return np.sin(2*np.pi*(f0*q+6*(1-np.exp(-q*30))))*np.exp(-q*8)
def souffle(d,lo,hi): q=T(d); return filt(rng.standard_normal(len(q)),'bandpass',[lo,hi])*np.sin(np.pi*q/d)**2
def gliss(d,f0,f1): q=T(d); return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*q/d)/SR)*np.sin(np.pi*q/d)
def tic(f=2600): return noise(.05,'bandpass',[f*.7,f*1.6],120)+.4*boom(.05,300)
def cloche(m,d=2.2): q=T(d); w=2*np.pi*440*2**((m-69)/12)*q; return sum(a*np.sin(r*w)*np.exp(-q*k) for r,a,k in((.5,.5,1.2),(1,1,1.8),(1.19,.6,2.2),(1.5,.4,2.8),(2,.6,3),(2.74,.3,5),(4.1,.2,8)))*.35
def metal(d=.8): q=T(d); return sum(np.sin(2*np.pi*f_*q)*np.exp(-q*k) for f_,k in((310,6),(523,7),(811,9),(1277,11),(2130,15)))*.4
def petard(x,v=1.): add(fx,boom(.4,60),x,.55*v,rng.uniform(-.5,.5)); add(fx,noise(.5,'highpass',2500,9)*(rng.random(int(.5*SR))>.6),x+.05,.3*v,rng.uniform(-.7,.7))
def foule(d): q=T(d); return filt(rng.standard_normal(len(q)),'bandpass',[500,3500])*(.6+.4*np.sin(2*np.pi*9*q))*np.sin(np.pi*q/d)**.6
for j in range(3): add(fx,tic(),a0+j*d3,.9); add(fx,boom(.35,56),a0+j*d3,.9)
add(fx,metal(),ST,1.2); add(fx,boom(.6,42),ST,1.3); add(fx,noise(.2,'bandpass',[300,3000],22),ST,.8); [add(fx,gliss(.09,900-90*j,600-60*j),ST+.12+j*.06,.2) for j in range(5)]
x=ST+1.
while x<POP: add(fx,tic(1500),x,.45,-.2); add(fx,gliss(.07,500,420),x+.05,.12,-.2); x+=1
add(fx,boom(.4,50),B('casse'),.9); add(fx,souffle(.25,600,6000),B('accuse')-.1,.4); add(fx,boom(.35,60),B('accuse')+.03,.9); add(fx,metal(.4),B('moi')+.05,.35,.4)
z_=B('sans')+(E('sans')-B('sans'))*.5; add(fx,boom(.4,50),z_,1.); add(fx,noise(.12,'bandpass',[200,1800],36),z_,.8)
p0=B('pousse'); [add(fx,gliss(.22,240+30*j,330+45*j),p0+.1+j*.24,.22,.2) for j in range(int((E('pousse')-p0-.2)/.24))]; add(fx,noise(E('pousse')-p0,'bandpass',[150,700],.2),p0,.12)
c0=L['b3'][1]; st=(E('indice')-c0)/3
for j in range(3): add(fx,box(74+j*3,.6),c0+j*st,.42); add(fx,boom(.35,58),c0+j*st,.9); add(fx,boom(.3,52),c0+j*st+.15,.5)
add(fx,souffle(.4,500,7000),i1-.02,.55)
for k in range(3): q=T(.045); add(fx,np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.045)**2,B('gouter')+.05+k*.062,.12,.5)
add(fx,gliss(.5,250,900),B('pop')+.03,.3); q=T(.12); add(fx,np.sin(2*np.pi*(300*q+2600*q*q))*np.exp(-q*22),POP,1.3); add(fx,noise(.08,'highpass',1500,60),POP,.8); add(fx,gliss(.4,1700,500),POP+.05,.2,.5)
[add(fx,cloche(m),MI+j*.62,.6 if j else .85) for j,m in enumerate((65,60,65,60))]; add(fx,foule(1.7),MI,.28); [petard(MI+.1+j*.33) for j in range(8)]; [add(fx,gliss(.18,700,1500),MI+.2+j*.23,.1,(-1)**j*.5) for j in range(5)]
x=B('attention'); w=.22
while x<B('noel'): add(fx,tic(2600),x,.38,.2); w=max(.045,w*.93); x+=w
add(fx,gliss(E('mois')-B('attention'),200,1600),B('attention'),.14)
[ (add(fx,souffle(.22,500,7000),B('mois')+j*.6-.05,.6,(-1)**j*.4),add(fx,box(84+2*j,.5),B('mois')+j*.6,.25)) for j in range(4)]
q=T(.4); u_=q/.4; add(fx,filt(rng.standard_normal(len(q)),'bandpass',[500,4500])*abs(np.sin(2*np.pi*(9*u_-6*u_*u_)))*(1-u_)**.5,fin_,.5)
[add(fx,noise(.06,'highpass',5000,50),n0+.02+j*.09,.3,.4) for j in range(6)]
add(fx,gliss(.8,1500,300),f0_,.22); add(fx,souffle(.9,400,5000),f0_,.4); add(fx,tic(),f0_+.9,.8); add(fx,boom(.35,52),f0_+.9,.8)
fx=fx[:N]; vo=np.zeros((N,2)); vz=np.zeros(N,bool)
for i,(a,z) in L.items(): x,_=sf.read(f'v/{i}.wav'); add(vo,x,a,.9 if i=='o3' else 1.,{'bipo':-.06,'souris':-.1 if i=='s1' else 0,'monstre':.15,'hibou':-.05}[V[i]['who']]); vz|=(t>a)&(t<z)
ir=rng.standard_normal((int(.3*SR),2))*np.exp(-np.arange(int(.3*SR))/SR*18)[:,None]; ir=np.stack([filt(ir[:,k],'bandpass',[300,4500]) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); vo+=.10*np.stack([fftconvolve(vo[:,k],ir[:,k])[:N] for k in(0,1)],1)
rms=lambda x:np.sqrt((x**2).mean()); mu*=.10/rms(mu[(g>.9)&(abs(mu[:,0])>1e-4)])
gf=np.ones(N)
for i,(a,z) in L.items(): gf=np.minimum(gf,1-(.6 if i=='s1' else .8)*np.clip(np.minimum((t-a+.05)/.05,(z+.08-t)/.08),0,1))
fx=np.tanh(fx*gf[:,None]*.9)
print('voix',rms(vo[vz]),'musique',rms(mu[g>.9]),'sous voix',rms(mu[vz]),'fx sous voix',rms(fx[vz]*.8),'fx pic',abs(fx).max())
sf.write('v/mix.wav',np.tanh(vo+mu+fx*.8),SR)
