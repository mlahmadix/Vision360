import sys; sys.path.append('../..')
from sonlib import *
from orchestre import Orch
B=lambda n:S[n][0]; E_=lambda n:S[n][1]; o=Orch(); t=np.arange(N)/SR
AT,SA,MA,CO,FI,AS=(X[k] for k in('atchoum','saut','maj','coupable','fin','assis'))
# 1. film policier, coupé net
[o.n('tremolo',n,0,.5,96) for n in(50,57,60,63)]; [o.n('cuivres',n,0,.46,104) for n in(50,57,62,65)]; [o.n('timbales',38,k*.08,.08,90+4*k) for k in range(6)]
# 2. recherche : pas de loup, swing malicieux, monte d'un ton à chaque pièce
def loup(a,z,ton,d=.16,niv=1):
    BA=[38,45,41,45,36,43,40,43]; ME=[62,0,65,68,0,69,68,65,62,0,60,62,0,65,0,61]; k=0; x=a
    while x<z-.05:
        if k%2==0: o.n('contrebasse',BA[(k//2)%8]+ton,x,d*1.5,96); o.n('pizz',BA[(k//2)%8]+12+ton,x,d,74)
        else: [o.n('pizz',n+ton,x,d*.6,60) for n in(62,65,69)]
        if ME[k%16]: o.n('clarinette',ME[k%16]+12+ton,x,d*1.1,84,80); niv>1 and o.n('xylo',ME[k%16]+24+ton,x,d*.6,70,90)
        o.dr('rim' if k%4==2 else 'hat',x,54); k+=1; x+=d
    return
c0=B('canape'); [o.n('basson',n,c0+.95+j*.16,.14,96) for j,n in enumerate((50,49,48,47,45))]
loup(B('cherche'),B('chaise'),0); loup(B('chaise'),B('envers'),2,.15,2); loup(B('envers'),B('frigo'),4,.14,2)
f0=B('frigo'); [o.n('tremolo',n,f0,AT-f0,58+4*j) for j,n in enumerate((62,63,69,70))]; [o.n('celesta',n,f0+.15+j*.17,.5,66) for j,n in enumerate((86,87,93,94,86,87,93))]
[o.n('tuba',n,AT+.3+j*.14,.13,90) for j,n in enumerate((45,41,38))]
loup(B('couloir'),E_('couloir')-.25,5,.145,2); [o.n('harpe',n,E_('couloir')-.3+j*.04,.5,84) for j,n in enumerate((62,65,69,74,77,81))]
# 3. le chat : accord, puis silence
[o.n('cuivres',n,B('chat')+.35,.35,104) for n in(49,55,58,64)]; o.dr('crash',B('chat')+.35,84); [o.n('basson',n,B('chat')+1.45+j*.2,.18,88) for j,n in enumerate((45,38))]
# 4. effort : tuba lourd
p0=B('pousse'); k=0
while p0+k*.314<E_('pousse')-.1: x=p0+k*.314; o.n('tuba',(33,34,35,36,37,38,39)[k%7],x,.24,112); o.n('basson',(45,46,47,48,49,50,51)[k%7],x,.24,92); o.dr('kick',x,90); [o.n('violons',n+k,x+.157,.13,76) for n in(61,64)]; k+=1
# 5. chaleur : valse sucrée, harpe au saut
h0=B('chaleur'); [o.n('violons',n,h0,SA-h0,64) for n in(53,57,60,64)]; [o.n('clarinette',n,h0+.05+j*.3,.3,88) for j,n in enumerate((72,76,74,69))]; [o.n('harpe',n,h0+j*.15,.8,70) for j,n in enumerate((53,57,60,64,65,69,72,76))]
[o.n('xylo',67+2*j,SA+j*.035,.06,84) for j in range(12)]
# 6. victoire
w0=B('wifi')
for j,(x,ns) in enumerate(((0,(60,64,67,72)),(.2,(60,64,67,72)),(.3,(62,65,69,74)),(.5,(64,67,72,76)),(.9,(67,72,76,79)))):
    [o.n('trompettes',n,w0+x,.16 if j<3 else .36 if j<4 else .65,108) for n in ns]; [o.n('cuivres',n-12,w0+x,.25,94) for n in ns[:3]]; o.n('tuba',36 if j<4 else 43,w0+x,.25,104); o.dr('caisse',w0+x,90)
o.dr('crash',w0,104); [o.n('harpe',n,w0+.9+j*.03,1,84) for j,n in enumerate((60,64,67,72,76,79,84,88))]
m0=B('film'); k=0
while m0+k*.15<MA-.05:
    x=m0+k*.15; [o.n('pizz',n,x,.12,70) for n in((48,) if k%4==0 else (43,) if k%4==2 else (64,67,72))]; o.n('xylo',(84,88,91,88,86,89,93,89)[k%8],x,.1,62,90); o.n('flute',(84,88,91,88,86,89,93,89)[k%8],x,.13,72); o.dr('hat',x,44); k+=1
# 7. le coupable sans Bipo
r0=B('fin'); [o.n('tremolo',n,r0,CO-r0-.05,64+6*j) for j,n in enumerate((50,57,60,63,66))]; [o.n('timbales',38,r0+.45+j*.08,.08,54+7*j) for j in range(int((CO-r0-.5)/.08))]
[o.n('cuivres',n,CO,.8,110) for n in(50,57,62,66,69)]; [o.n('trompettes',n,CO,.8,106) for n in(69,74,78)]; o.n('tuba',38,CO,.8,112); o.dr('crash',CO,110)
[o.n('violons',n,FI,.95,84) for n in(50,57,62,66,74)]; [o.n('harpe',n,FI+j*.05,.9,80) for j,n in enumerate((50,57,62,66,69,74,78,81))]
# 8. le chat revient, puis boucle
q0=B('retour'); [o.n('pizz',n,q0+j*.13,.1,84) for j,n in enumerate((50,57,53))]; [o.n('basson',n,AS+.35+j*.17,.15 if j<2 else .4,92) for j,n in enumerate((50,49,45))]
[o.n('celesta',n,B('boucle')+.25+j*.16,.8,62) for j,n in enumerate((74,77,81))]; [o.n('tremolo',n,END-.75,.74,40+14*j) for j,n in enumerate((50,57,60,63))]
mu=o.wav(N); g=np.ones(N)
def dip(a,z,v,at=.02,re=.05):
    global g; g=np.minimum(g,1-(1-v)*np.clip(np.minimum((t-a)/at,(z-t)/re+1),0,1))
dip(X['gel'],c0+.9,0); dip(AT-.02,AT+.25,0); dip(B('chat')+.75,B('chat')+1.4,0); dip(MA,r0-.02,0); dip(AS-.02,AS+.3,0)
mu*=g[:,None]
# ---------- bruitages
def boom(d=.5,f0=48): q=T(d); return np.sin(2*np.pi*(f0*q+6*(1-np.exp(-q*30))))*np.exp(-q*8)
def souffle(d,lo,hi): q=T(d); return filt(rng.standard_normal(len(q)),'bandpass',[lo,hi])*np.sin(np.pi*q/d)**2
def bip(fr,d): q=T(d); return (np.sin(2*np.pi*fr*q)+.3*np.sin(4*np.pi*fr*q))*np.minimum(1,q*300)*np.minimum(1,(d-q)*200)
def clic(): return noise(.05,'highpass',2500,180)+.8*noise(.05,'bandpass',[300,1500],90)
def glis(f1,f2,d,vib=0): q=T(d); return (lambda p:np.sin(p)+.25*np.sin(2*p)+.12*np.sin(3*p))(2*np.pi*np.cumsum(f1+(f2-f1)*q/d+vib*np.sin(2*np.pi*9*q))/SR)*np.minimum(1,q*80)*np.minimum(1,(d-q)*40)
def bipo_(x,L,v=.22):  # petite voix de robot, sans mots
    for a,b_,d in L: add(fx,glis(a,b_,d,25),x,v,-.1); x+=d+.03
def grillon(a,v):
    for k in range(3): q=T(.045); add(fx,np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.045)**2,a+k*.062,v,.5)
def pas(a,z,w):
    for x in np.arange(a,z-.05,np.pi/w): add(fx,boom(.1,120)*.6+noise(.1,'bandpass',[600,3000],70)*.8,x,.4,.3*np.sin(x*9))
# film : bug numérique
q=T(.4); add(fx,np.sign(np.sin(2*np.pi*np.cumsum(np.where((q*26).astype(int)%2,210,95))/SR))*(1-q/.4)*.3,X['gel'],.7); add(fx,noise(.25,'bandpass',[800,5000],12),X['gel'],.5)
for x in np.arange(X['gel']+.45,c0,.25): add(fx,bip(880,.05),x,.10)
bipo_(c0+.05,((700,1500,.18),(1500,900,.3))); add(fx,souffle(.35,500,4000),c0,.4)
for _ in range(16): add(fx,noise(.03,'bandpass',[900,4000],110),c0+.3+rng.uniform(0,.8),.35,rng.uniform(-.7,.7))
bipo_(c0+.95,((620,420,.13),(620,420,.13),(560,300,.26)),.26)
pas(B('cherche'),B('chaise'),11); pas(B('couloir'),E_('couloir'),11)
def barre(x,n): [add(fx,mar(n+j*7,.5),x+j*.07,.35) for j in(0,1)]
barre(B('cherche')+1.0,76); barre(B('frigo')+.1,79); barre(B('couloir')+.95,81)
for n in('chaise','envers','frigo','pousse','wifi'): add(fx,souffle(.28,500,5500),B(n)-.1,.45)
add(fx,clic(),B('chaise')+.08,.8); bipo_(B('chaise')+.25,((600,900,.16),)); q=T(.3); add(fx,np.sin(2*np.pi*np.cumsum(260+500*abs(np.sin(q*22)))/SR)*np.exp(-q*6),B('envers')+.05,.35); bipo_(B('envers')+.35,((700,1050,.16),))
# frigo : porte, ronron, dents qui claquent, éternuement
add(fx,boom(.25,80),f0,.7); q=T(AT-f0); add(fx,np.sin(2*np.pi*100*q)*.10+filt(rng.standard_normal(len(q)),'lowpass',300)*.25,f0,.5)
for x in np.arange(f0+.2,AT-.35,.07): add(fx,noise(.02,'bandpass',[1800,5000],200),x,.30,rng.uniform(-.2,.2))
bipo_(AT-.38,((700,1300,.16),(1300,1700,.15)),.25); q=T(.4); add(fx,filt(rng.standard_normal(len(q)),'bandpass',[700,7000])*np.exp(-q*11)*np.minimum(1,q*200),AT,1.3); add(fx,glis(1500,350,.28),AT,.35); add(fx,boom(.4,60),AT,.9); [add(fx,mar(n,.3),AT+.35+j*.12,.3) for j,n in enumerate((69,62))]
for j in range(5): add(fx,box(98+j*2,.5),AT+.15+j*.06,.10,(-1)**j*.5)
# chat : ronron, grillon, clignement
def ronron(a,z,v): d=z-a; q=T(d); add(fx,filt(rng.standard_normal(len(q)),'lowpass',420)*np.clip(np.sin(2*np.pi*25*q),0,1)**1.5*(.65+.35*np.sin(2*np.pi*.9*q))*np.minimum(1,q*5)*np.minimum(1,(d-q)*8),a,v)
ronron(B('chat')+.4,B('pousse'),1.3); grillon(B('chat')+.95,.14); ronron(SA+.45,w0,1.2); ronron(B('film'),MA,.6); ronron(AS+.1,B('boucle'),1.4)
for x in np.arange(p0+.05,E_('pousse')-.2,.628): bipo_(x,((330,470,.26),),.24); q=T(.3); add(fx,filt(np.sign(np.sin(2*np.pi*np.cumsum(160+90*q)/SR))*rng.standard_normal(len(q)),'bandpass',[300,1500])*np.sin(np.pi*q/.3),x+.1,.4,.2)
q=T(SA-h0); add(fx,(np.sin(2*np.pi*np.cumsum(140+160*q/q[-1])/SR)+.4*np.sin(2*np.pi*np.cumsum(280+320*q/q[-1])/SR))*np.minimum(1,q*3)*np.minimum(1,(q[-1]-q)*8),h0,.14)
add(fx,glis(520,760,.16),h0+.75,.16,.3); q=T(.4); add(fx,np.sin(2*np.pi*np.cumsum(380+1300*q)/SR)*np.sin(np.pi*q/.4)*.4+souffle(.4,600,5000)*.5,SA,.45); add(fx,boom(.25,90),SA+.42,.8); add(fx,glis(900,500,.14),SA+.44,.25)
bipo_(w0+.1,((800,1400,.13),(1000,1700,.13),(1200,2000,.3)),.26); [add(fx,box(n,1.2),w0+j*.07,.2) for j,n in enumerate((84,88,91,96))]
add(fx,souffle(.3,500,5000),m0-.05,.35); bipo_(m0+.2,((900,1300,.12),(900,1500,.2)))
# mise à jour : ding, puis extinction
[add(fx,box(n,1.2),B('maj')+.12+j*.12,.4) for j,n in enumerate((88,93))]; q=T(.5); add(fx,np.sin(2*np.pi*np.cumsum(900*np.exp(-q*4)+60)/SR)*np.exp(-q*3),MA,.45); [add(fx,bip(fr,.16),MA+.45+j*.18,.14) for j,fr in enumerate((523,659,784))]
# révélation : foule du film
q=T(1.1); add(fx,filt(rng.standard_normal(len(q)),'bandpass',[500,2200])*np.sin(np.pi*np.minimum(1,q/1.1))**.6*(.7+.3*np.sin(2*np.pi*3*q)),CO,.35); add(fx,boom(.6),CO,.9)
for _ in range(70): add(fx,noise(.025,'bandpass',[900,3800],120),FI+rng.uniform(0,.95),.22,rng.uniform(-.8,.8))
for x in(r0+.5,r0+1.0): add(fx,bip(1040,.04),x,.08)
# le chat se rassoit
q=T(.35); add(fx,np.sin(2*np.pi*np.cumsum(380+1200*q)/SR)*np.sin(np.pi*q/.35)*.35+souffle(.35,600,5000)*.5,AS-.35,.4); add(fx,boom(.35,70)+noise(.35,'lowpass',700,15)*1.2,AS,1.1); [add(fx,bip(fr,.12),AS+.12+j*.14,.16) for j,fr in enumerate((520,390))]
for x in np.arange(B('boucle')+.2,END-.1,.25): add(fx,bip(880,.05),x,.10)
fx=np.tanh(fx[:N]*.9); rms=lambda x:np.sqrt((x**2).mean()); mu*=.13/rms(mu[(g>.9)&(abs(mu[:,0])>1e-4)])
m=np.tanh(mu+fx*.8); print('musique',rms(mu),'fx',rms(fx),'pic',abs(m).max(),'silence max (s)'); sf.write('v/mix.wav',m,SR)
