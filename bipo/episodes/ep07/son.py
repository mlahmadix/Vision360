import sys; sys.path.append('../..')
from sonlib import *
from orchestre import Orch
L=lines; B=lambda n:S[n][0]; PR=X['prise']; CL=X['clac']; SA=X['saut']; o=Orch(); b=60/158; t=np.arange(N)/SR
# 1. course-poursuite en ré mineur : tuba, pizz, xylophone, clarinette, batterie
def course(a,z,ton=0,plein=1):
    B_=[38,38,41,36,34,34,45,45]; C_=[(62,65,69)]*2+[(65,69,72),(64,67,72)]+[(62,65,70)]*2+[(61,64,69)]*2
    M=[[74,77,81,77],[74,81,80,81],[77,81,84,81],[79,76,72,76],[82,81,79,77],[74,77,82,77],[81,80,79,76],[73,76,79,81]]
    i=0
    while a+i*b/2<z-.02:
        x=a+i*b/2; m=(i//8)%8; q=i%8; v=1+.25*(x-a)/max(1,z-a)
        if q%2==0:
            o.n('tuba',B_[m]+ton+(7 if q in(2,6) else 0),x,b*.4,88*v); o.n('contrebasse',B_[m]+ton+(7 if q in(2,6) else 0),x,b*.45,80)
            o.dr('kick' if q%4==0 else 'caisse',x,86*v)
        else: [o.n('pizz',n+ton,x,b*.3,70*v,40) for n in C_[m]]
        o.dr('hat',x,46+16*(q%2))
        if plein: o.n('xylo',M[m][q%4]+ton+(12 if q>3 else 0),x,b*.4,84,88); (q%4==0) and o.n('clarinette',M[m][q//2]+ton,x,b*1.6,66,80)
        i+=1
course(B('course'),B('fondue')); o.dr('crash',B('course'),90)
[o.n('tremolo',n,0,B('course'),50+j*6) for j,n in enumerate((62,65,68,71))]; [o.n('timbales',38,k*.125,.12,40+5*k) for k in range(int(B('course')/.125))]
# coup d'orchestre + ambiance propre à chaque obstacle
for n in('fondue','brush'): [o.n('cuivres',m,B(n),.22,100) for m in(50,56,62,65)]; o.dr('crash',B(n),80)
for k in range(int((B('brush')-B('fondue')-.3)/(b))): o.n('contrebasse',(43,50)[k%2],B('fondue')+.3+k*b,b*.6,82); [o.n('pizz',n,B('fondue')+.3+(k+.5)*b,b*.3,64) for n in(59,62,67)]; o.dr('bois' if k%2 else 'bois2',B('fondue')+.3+k*b,66)
for k in range(int((B('libre')-B('brush')-.3)/(b))): x=B('brush')+.3+k*b; o.n('basson',(41,48,45,48)[k%4],x,b*.7,84); [o.n('pizz',n,x+b/2,b*.3,62) for n in(60,65,69)]; o.n('marimba',(77,76,72,69)[k%4],x,b*.5,74,90)
# 2. miracle : chœur et harpe, puis silence total sur « Non. »
l0=B('libre')
for n in(53,60,65,69,72,77): o.n('choeur',n,l0,B('chat1')-l0+.1,78); o.n('violons',n,l0,B('chat1')-l0+.1,52)
for j,n in enumerate((53,57,60,65,69,72,77,81,84,89,93)): o.n('harpe',n,l0+j*.06,1.6,84); (j>5) and o.n('celesta',n+12,l0+.5+j*.09,1,54)
# 3. supplication : violon triste
s0=B('supplie'); d=(B('chat2')-s0)/6
for k,n in enumerate((74,77,76,74,73,74)): o.n('violon',n,s0+k*d,d*1.05,92)
[o.n('violons',n,s0,d*3,50) for n in(50,57,62,65)]; [o.n('violons',n,s0+3*d,d*2.9,50) for n in(45,57,61,64)]
# 4. ruse : pizzicati sur la pointe des pieds
r0=B('ruse'); r1=L['c3'][0]-.1; k=0
while r0+k*.21<r1: o.n('pizz',(50,57,53,57,51,58,54,58)[k%8]+(k//8)*2,r0+k*.21,.12,72+k); (k%2) and o.dr('triangle' if k%4==3 else 'rim',r0+k*.21,40); (k%4==0) and o.n('basson',38+(k//4),r0+k*.21,.3,70); k+=1
[o.n('celesta',n,L['c3'][0]+j*.05,.8,84) for j,n in enumerate((79,83,86,91))]
[o.n('xylo',84-j,SA+j*.03,.06,80) for j in range(12)]; [o.n('cuivres',n,SA+.38,.25,96) for n in(55,59,62,67)]
# 5. sprint puis fanfare, coupée net par le disjoncteur
[o.n('timbales',45,SA+.75+k*.09,.08,60+6*k) for k in range(max(0,int((PR-SA-.75)/.09)))]
for j,(x,ns) in enumerate(((0,(62,66,69,74)),(b*.67,(62,66,69,74)),(b,(64,67,71,76)),(b*1.5,(66,69,74,78)),(b*3,(67,71,74,79)),(b*4,(69,73,76,81)),(b*5,(74,78,81,86)))):
    y=PR+.06+x
    if y<CL-.1: [o.n('trompettes',n,y,b*.45 if j<3 else b*.95,104) for n in ns]; [o.n('cuivres',n-12,y,b*.8,92) for n in ns[:3]]; o.n('tuba',38+(j>3)*5,y,b*.6,100); o.dr('caisse',y,90)
for k in range(int((CL-PR)/(b/2))): o.dr('kick' if k%2==0 else 'hat',PR+.06+k*b/2,84)
o.dr('crash',PR+.04,110)
# 6. chute : trois notes de basson dans le noir
e1=L['c4'][1]; [o.n('basson',n,e1+.06+j*.17,.16 if j<2 else .5,78) for j,n in enumerate((50,49,45))]
[o.n('celesta',n,L['b7'][1]+.12+j*.12,.8,60) for j,n in enumerate((86,81,74))]
mu=o.wav(N); g=np.ones(N)
def dip(a,z,v,at=.07,re=.2):
    global g; g=np.minimum(g,1-(1-v)*np.clip(np.minimum((t-a)/at,(z-t)/re+1),0,1))
for i,(a,z) in L.items(): dip(a-.06,z+.03,.18 if i in('b1','b6') else .30)
dip(B('chat1')-.02,B('supplie')-.02,0,.02,.02); dip(B('chat2')-.02,B('ruse')-.02,0,.04,.02); dip(CL-.01,e1+.03,0,.01,.03)
mu=mu*g[:,None]
# ---- bruitages
def boom(d=.5,f0=48): q=T(d); return np.sin(2*np.pi*(f0*q+6*(1-np.exp(-q*30))))*np.exp(-q*8)
def souffle(d,lo,hi): q=T(d); return filt(rng.standard_normal(len(q)),'bandpass',[lo,hi])*np.sin(np.pi*q/d)**2
def bip(fr,d): q=T(d); return (np.sin(2*np.pi*fr*q)+.3*np.sin(4*np.pi*fr*q))*np.minimum(1,q*300)*np.minimum(1,(d-q)*200)
def clic(): return noise(.05,'highpass',2500,180)+.8*noise(.05,'bandpass',[300,1500],90)
def alarme(a,v): [add(fx,bip(fr,.09),a+j*.12,v) for j,fr in enumerate((1480,1480,1100))]
[alarme(x,.34) for x in np.arange(0,B('course')-.2,.55)]; alarme(L['b7'][0]-.0+.45,.16); alarme(END-.42,.3)
add(fx,boom(.6),0,.8)
for x in np.arange(B('course'),B('fondue')-.05,np.pi/15): add(fx,boom(.1,120)*.6+noise(.1,'bandpass',[600,3000],70)*.8,x,.42,.3*np.sin(x*9)); add(fx,bip(700+90*np.sin(x*5),.03),x+.03,.05)
add(fx,souffle(.5,400,5000),B('course')-.2,.3)
# tic-tac et cœur de plus en plus rapides jusqu'à la prise
x=B('course')
while x<PR-.05:
    k=PR-x; mute=B('chat1')<x<B('supplie') or B('chat2')<x<B('ruse'); add(fx,noise(.03,'bandpass',[2200,6000],140),x,.5 if mute else .28,.25); x+=1 if k>10 else .5
x=B('supplie')
while x<PR-.05: [add(fx,np.sin(2*np.pi*54*T(.16))*np.exp(-T(.16)*20),x+d,v) for d,v in((0,.5),(.17,.34))]; x+=.45+.4*(PR-x)/(PR-B('supplie'))
# fondue : bulles
for x in np.arange(B('fondue'),B('brush')-.1,.085): q=T(.06); fr=rng.uniform(260,620); add(fx,np.sin(2*np.pi*(fr*q+fr*5*q*q))*np.sin(np.pi*q/.06),x+rng.uniform(0,.04),.16,rng.uniform(-.4,.6))
# sèche-cheveux
d=B('libre')-B('brush'); q=T(d); z=filt(rng.standard_normal(len(q)),'bandpass',[700,5200])*.55+filt(np.sign(np.sin(2*np.pi*np.cumsum(172+34*np.minimum(1,q*3))/SR)),'bandpass',[150,900])*.16; add(fx,z*np.minimum(1,q*8)*np.minimum(1,(d-q)*20),B('brush'),.30,.3)
for n in('fondue','brush'): add(fx,boom(.35),B(n),.6); w=L['s1' if n=='fondue' else 'o1'][0]; q=T(.32); add(fx,filt(np.sign(np.sin(2*np.pi*118*q))+np.sign(np.sin(2*np.pi*149*q)),'lowpass',1800)*np.minimum(1,(.32-q)*30),w-.27,.12)
# grésillement électrique (indice)
for n,z in(('fondue',B('brush')),('brush',B('libre')),('branche',CL)):
    for x in np.arange(B(n)+.2 if n!='branche' else PR+.2,z-.1,.33): add(fx,filt(np.sign(np.sin(2*np.pi*100*T(.07)))*rng.standard_normal(int(.07*SR)),'highpass',1800),x,.10,-.5)
# disque rayé puis silence du chat
q=T(.38); u=q/.38; add(fx,filt(rng.standard_normal(len(q)),'bandpass',[500,4500])*abs(np.sin(2*np.pi*(9*u-6*u*u)))*(1-u)**.5+.25*np.sin(2*np.pi*np.cumsum(900-750*u)/SR)*(1-u),B('chat1')-.03,.55)
add(fx,boom(.4),B('chat1')+.24,.7)
def grillon(a,v): 
    for k in range(3): q=T(.045); add(fx,np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.045)**2,a+k*.062,v,.5)
grillon(L['c1'][1]+.12,.12); grillon(L['c2'][1]+.1,.12)
def ronron(a,z,v): d=z-a; q=T(d); add(fx,filt(rng.standard_normal(len(q)),'lowpass',420)*np.clip(np.sin(2*np.pi*25*q),0,1)**1.5*(.65+.35*np.sin(2*np.pi*.9*q))*np.minimum(1,q*5)*np.minimum(1,(d-q)*8),a,v)
ronron(B('chat2'),B('ruse'),.9); ronron(SA+.45,PR,1.3)
# carton qui glisse, saut, atterrissage
q=T(.7); add(fx,filt(rng.standard_normal(len(q)),'bandpass',[250,1700])*(.6+.4*np.sin(2*np.pi*13*q))*np.sin(np.pi*q/.7),r0,.42,-.4)
q=T(.36); add(fx,np.sin(2*np.pi*np.cumsum(420+1500*q)/SR)*np.sin(np.pi*q/.36)*.35+souffle(.36,600,5000)*.6,SA,.4); add(fx,boom(.3,75)+noise(.3,'lowpass',900,18)*.9,SA+.36,.85,-.2)
add(fx,souffle(.5,500,5000),B('branche')-.05,.4)
# branchement : clic, étincelles, charge qui monte
add(fx,clic(),PR,1.1,.3); add(fx,clic(),PR+.05,.8,.3); add(fx,boom(.5),PR,.7); add(fx,box(88,1.4),PR+.1,.22); add(fx,box(95,1.6),PR+.22,.22)
q=T(CL-PR-.1); add(fx,np.sin(2*np.pi*np.cumsum(180+520*(q/q[-1])**2)/SR)*.5*np.minimum(1,q*4),PR+.1,.10)
for _ in range(16): add(fx,noise(.02,'highpass',4000,200),PR+rng.uniform(0,.5),.3,rng.uniform(0,.8))
# disjoncteur
add(fx,clic(),CL,1.8); add(fx,boom(.9,42),CL,1.2); add(fx,noise(.12,'bandpass',[200,3500],45),CL,1.2); q=T(.8); add(fx,np.sin(2*np.pi*np.cumsum(420*np.exp(-q*3.4)+30)/SR)*np.exp(-q*2.6),CL+.04,.4)
[grillon(CL+x,.07) for x in(.95,)]; [add(fx,mar(n,.25),CL+.62+j*.07,.28,(-1)**j*.3) for j,n in enumerate((81,86))]
add(fx,souffle(.3,300,2500),L['c4'][0]+.05,.25)
fx=fx[:N]; vo=np.zeros((N,2)); vz=np.zeros(N,bool)
for i,(a,z) in L.items(): x,_=sf.read(f'v/{i}.wav'); add(vo,x,a,1.,{'bipo':-.08,'souris':.05,'monstre':.08,'chat':.05}[V[i]['who']]); vz|=(t>a)&(t<z)
# petite pièce : la voix n'est plus « collée » sur l'image
ir=rng.standard_normal((int(.22*SR),2))*np.exp(-np.arange(int(.22*SR))/SR*26)[:,None]; ir=np.stack([filt(ir[:,k],'bandpass',[300,5000]) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); vo+=.13*np.stack([fftconvolve(vo[:,k],ir[:,k])[:N] for k in(0,1)],1)
rms=lambda x:np.sqrt((x**2).mean()); mu*=.10/rms(mu[(g>.9)&(abs(mu[:,0])>1e-4)])
gf=np.ones(N)
for i,(a,z) in L.items(): gf=np.minimum(gf,1-(.78 if i in('o1','b1','b6') else .62)*np.clip(np.minimum((t-a+.05)/.05,(z+.08-t)/.08),0,1))
fx=np.tanh(fx*gf[:,None]*.9)
print('voix',rms(vo[vz]),'musique',rms(mu[g>.9]),'sous voix',rms(mu[vz]),'fx sous voix',rms(fx[vz]*.8),'fx pic',abs(fx).max())
sf.write('v/mix.wav',np.tanh(vo+mu+fx*.8),SR)
