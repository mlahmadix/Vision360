import sys; sys.path.append('../..')
from sonlib import *
from orchestre import Orch
L=lines; B=lambda n:S[n][0]; CL=X['clac']; CH=X['chute']; o=Orch(); t=np.arange(N)/SR
b=60/132; sw=.64  # swing d'enquête à la cantine, en sol mineur
def swing(a,z,gr,acc,mel=None,ins='clarinette',v=1.,bat=1):
    k=0
    while a+k*b<z-.05:
        x=a+k*b; m=(k//4)%len(acc); o.n('contrebasse',gr[m][k%4],x,b*.8,92*v)
        if k%2: [o.n('pizz',n,x,b*.25,66*v,40) for n in acc[m]]
        if bat: o.dr('hat',x,48*v); (k%2) and (o.dr('rim',x,62*v),o.dr('hat',x+b*sw,40*v)); (k%4==0) and o.dr('kick',x,70*v)
        if mel:
            for d,n in ((0,mel[k%len(mel)][0]),(sw,mel[k%len(mel)][1])):
                if n and x+d*b<z-.05: o.n(ins,n,x+d*b,b*.32,78*v,84)
        k+=1
G=[(43,46,50,46),(48,51,55,51),(43,46,50,55),(50,48,45,42)]; A=[(58,62,67),(60,63,67),(58,62,67),(57,60,66)]
Me=[(74,79),(None,78),(79,82),(None,79),(75,79),(84,None),(82,79),(None,75),(74,70),(None,74),(79,None),(74,79),(78,81),(None,78),(74,None),(72,69)]
# 1. accusation : coup d'orchestre et galop chromatique
for x,n0 in((0,55),(.8,57)): [o.n('cuivres',n0+d,x,.3,104) for d in(0,3,6,12)]; o.dr('crash',x,92); o.n('tuba',n0-24,x,.4,110)
for j in range(int(B('bouche')/.1)): o.n('xylo',79+(j%8 if j//8%2==0 else 8-j%8),j*.1,.08,70,80); o.n('tremolo',58+(j//4),j*.1,.12,60)
# 2. Bipo proteste
swing(B('bouche'),B('pizzas'),G,A,Me,'clarinette')
# 3. la pile de boîtes : pas lourds, puis tout s'écroule
for k in range(int((CH-B('pizzas'))/(b/2))): o.n('basson',(43,42,41,40,39,38,37,36)[k%8],B('pizzas')+k*b/2,b*.4,92); o.n('tuba',(31,30,29,28)[k//2%4],B('pizzas')+k*b/2,b*.4,84)
[o.n('xylo',96-j*2,CH+j*.035,.06,84) for j in range(12)]
# 4. le détective : petite fanfare
h0=B('heros')
for x,ns in((.05,(62,67,70)),(.05+b*sw,(62,67,70)),(.05+b,(65,70,74)),(.05+2*b,(67,70,79)),(.05+3*b,(69,74,78))):
    [o.n('trompettes',n,h0+x,b*.5,96) for n in ns]; o.n('tuba',ns[1]-24,h0+x,b*.5,96); o.dr('caisse',h0+x,82)
o.dr('crash',h0+.04,84)
# 5. miettes : sur la pointe des pieds
m0=B('miettes'); k=0
while m0+k*b/2<B('souris')-.1: o.n('pizz',(55,58,56,59,57,60,58,61)[k%8],m0+k*b/2,.12,80); (k%2) and o.n('celesta',(86,87,88,89)[k//2%4],m0+k*b/2,.3,72); k+=1
# 6. la souris : xylophone affolé
[o.n('cuivres',n,B('souris')+.03,.2,98) for n in(56,59,62,65)]
swing(B('souris')+b,B('monstre'),[(48,55,51,55),(43,50,46,50)],[(63,67,72),(62,67,70)],[(84,87),(91,87),(84,87),(90,87),(82,86),(91,86),(82,86),(89,86)],'xylo',.95)
# 7. le monstre : tuba dandinant, flûte qui siffle l'air de rien
m1=B('monstre')
for k in range(int((lines['o1'][1]-m1)/b)): o.n('tuba',(36,31)[k%2],m1+k*b,b*.6,100); [o.n('pizz',n,m1+(k+.5)*b,b*.3,60) for n in(60,64,67)]; o.dr('bois' if k%2 else 'bois2',m1+k*b,58)
[o.n('flute',n,m1+.05+j*b*.5,b*.42,82,90) for j,n in enumerate((84,88,91,88,89,86,84,None)) if n and m1+j*b*.5<B('ventre')]
# 8. suspense
i0=B('indice'); i1=B('revele')
for j,n in enumerate((55,58,61,64)): o.n('tremolo',n,i0,(i1-i0)/2,60+j*4); o.n('tremolo',n+3,i0+(i1-i0)/2,(i1-i0)/2-.05,76+j*4)
# 9. révélation : chœur, harpe, cuivres
for n in(55,59,62,67,71,79): o.n('choeur',n,i1+.02,B('dessert')-i1,92)
[o.n('harpe',n,i1+j*.04,1.4,92) for j,n in enumerate((43,50,55,59,62,67,71,74,79,83,86,91))]; [o.n('trompettes',n,i1+.03,.7,104) for n in(67,71,74,79)]; o.dr('crash',i1+.02,108); o.n('tuba',31,i1+.02,.9,104)
# 10. aveu : silence, puis deux notes piteuses
e=L['o4'][1]; [o.n('basson',n,L['o2'][1]+.1+j*.2,.17 if j<1 else .3,92) for j,n in enumerate((50,43))]; [o.n('basson',n,e+.08+j*.19,.17 if j<1 else .3,92) for j,n in enumerate((43,36))]
# 11. la suite : swing majeur au complet
s0=B('suite'); swing(s0,CL,[(43,47,50,52),(48,52,55,57),(43,47,50,52),(50,54,57,54)],[(59,62,67),(60,64,67),(59,62,67),(60,66,69)],[(79,83),(86,83),(88,86),(None,83),(84,88),(91,88),(86,84),(None,81)],'clarinette',1.08)
k=0
while s0+k*b*2<CL-.3: [o.n('trompettes',n,s0+(k*2+1)*b+b*sw,b*.25,80) for n in(67,71,74)]; k+=1
mu=o.wav(N); g=np.ones(N)
def dip(a,z,v,at=.07,re=.2):
    global g; g=np.minimum(g,1-(1-v)*np.clip(np.minimum((t-a)/at,(z-t)/re+1),0,1))
for i,(a,z) in L.items(): dip(a-.05,z+.03,.12 if i=='h1' else .30)
dip(CH+.45,B('heros')-.02,0,.05,.02); dip(L['o1'][1],i0-.02,0,.04,.02); dip(B('dessert')-.01,e+.03,0,.04,.03); dip(CL-.01,END,0,.01,.03)
mu=mu*g[:,None]
# ---- bruitages
def boom(d=.5,f0=48): q=T(d); return np.sin(2*np.pi*(f0*q+6*(1-np.exp(-q*30))))*np.exp(-q*8)
def souffle(d,lo,hi): q=T(d); return filt(rng.standard_normal(len(q)),'bandpass',[lo,hi])*np.sin(np.pi*q/d)**2
def clic(): return noise(.05,'highpass',2500,180)+.8*noise(.05,'bandpass',[300,1500],90)
def vaisselle(v=1): q=T(.35); f=rng.uniform(1900,3600); return v*(np.sin(2*np.pi*f*q)+.6*np.sin(2*np.pi*f*1.51*q)+.4*np.sin(2*np.pi*f*2.32*q))*np.exp(-q*17)*.4
def carton(): return noise(.12,'bandpass',[180,1400],38)+.6*boom(.12,110)
def gliss(d,f0,f1): q=T(d); return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*q/d)/SR)*np.sin(np.pi*q/d)
def grouik(d): q=T(d); f=70+45*np.sin(2*np.pi*3.1*q)+30*np.sin(2*np.pi*7.3*q); return np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR)*(.55+.45*np.sin(2*np.pi*19*q)))*np.sin(np.pi*q/d)**.5
add(fx,boom(.6),0,.9); add(fx,souffle(.4,500,5000),0,.4)
for k in range(12): add(fx,vaisselle(),.03+k*.062+rng.uniform(0,.03),.34,rng.uniform(-.7,.7)); (k%3==0) and add(fx,noise(.12,'highpass',2500,45),.1+k*.06,.25,rng.uniform(-.6,.6))
add(fx,souffle(.3,400,4000),.7,.5); add(fx,boom(.4,60),.8,.9)
v0,v1=S['bouche']; z=v0+(v1-v0)*.42; add(fx,boom(.3),v0,.5); add(fx,souffle(.2,800,6000),z-.1,.3); [add(fx,mar(n,.2),z+.05+j*.09,.25) for j,n in enumerate((69,63))]
p=B('pizzas'); add(fx,boom(.5,42),p,1.1); [add(fx,carton(),p+.02+j*.04,.3,.2) for j in range(4)]
q=T(.5); add(fx,filt(np.sign(np.sin(2*np.pi*np.cumsum(58+22*np.sin(2*np.pi*5*q))/SR)),'bandpass',[250,1500])*np.sin(np.pi*q/.5),CH-.5,.16,.2)
for j in range(17): add(fx,carton(),CH+.12+j*.024+rng.uniform(0,.03),.55,rng.uniform(-.6,.7))
add(fx,boom(.7,40),CH+.32,1.2)
h=B('heros'); add(fx,gliss(.28,280,900),h,.35); [add(fx,carton(),h+.1+j*.07,.35,rng.uniform(-.7,.7)) for j in range(6)]; add(fx,souffle(.3,900,7000),h+.12,.35); add(fx,box(91,.9),h+.3,.2,.4)
m=B('miettes')
for j in range(7): add(fx,noise(.05,'bandpass',[1500,6000],80),m+.1+j*.15,.22,-.4+j*.12)
for j in range(9): add(fx,noise(.06,'bandpass',[250,1100],50),m+.72+j*.09,.5,.4)
s=B('souris'); q=T(.25); add(fx,filt(np.sign(np.sin(2*np.pi*np.cumsum(90+500*q)/SR))*rng.standard_normal(len(q)),'bandpass',[900,5000]),s-.12,.3); add(fx,gliss(.3,350,1300),s+.02,.4); add(fx,boom(.3,80),s+.03,.7)
[add(fx,noise(.03,'bandpass',[900,4000],110),x,.12,-.2) for x in np.arange(s+.4,B('monstre')-.1,.17)]
x=s+(B('monstre')-s)*.62; q=T(.32); add(fx,(np.sign(np.sin(2*np.pi*140*q))+np.sign(np.sin(2*np.pi*149*q)))*np.minimum(1,(.32-q)*30)*.3,x-.1,.12)
add(fx,souffle(.45,300,4000),m1-.12,.6); add(fx,boom(.4),m1+.25,.7)
o1=L['o1'][1]; add(fx,grouik(.55),o1-.02,.75,.1); add(fx,boom(.5,45),o1+.02,.6)
q0,q1=L['b5']; c0=q0+(q1-q0)*.42; st=(q1-c0)/3
for x in np.arange(i0+.1,c0-.1,.5): add(fx,noise(.03,'bandpass',[2200,6000],140),x,.4)
for j in range(3): add(fx,box(74+j*3,.6),c0+j*st,.42); add(fx,boom(.35,58),c0+j*st,.9); add(fx,boom(.3,52),c0+j*st+.17,.6)
add(fx,souffle(.4,500,7000),i1-.3,.6); add(fx,boom(.8,42),i1,1.1); [add(fx,box(n,1.2),i1+.05+j*.06,.2,(-1)**j*.4) for j,n in enumerate((91,95,98,103))]
d=B('dessert'); add(fx,carton(),d+.3,.35)
q=T(.42); add(fx,np.tanh(2.5*np.sin(2*np.pi*np.cumsum(105+35*np.sin(2*np.pi*2*q))/SR)*(.5+.5*np.sin(2*np.pi*27*q)))*np.sin(np.pi*q/.42),e+.33,.42,.05)
[add(fx,boom(.1,120)*.5+noise(.1,'bandpass',[600,3000],70)*.5,x,.3) for x in np.arange(s0+.1,CL-.5,np.pi/8)]
[add(fx,noise(.12,'highpass',2200,30),s0+.9+j*.09,.3,.5) for j in range(3)]; add(fx,souffle(.25,500,5000),CL-.4,.35); add(fx,clic(),CL-.1,1.3,-.5)
add(fx,clic(),CL,1.8); add(fx,boom(.9,42),CL,1.2); add(fx,noise(.12,'bandpass',[200,3500],45),CL,1.2); q=T(.5); add(fx,np.sin(2*np.pi*np.cumsum(420*np.exp(-q*4)+30)/SR)*np.exp(-q*4),CL+.04,.4)
[add(fx,mar(n,.2),CL+.3+j*.05,.25,(j-1)*.5) for j,n in enumerate((76,81,86))]
fx=fx[:N]; vo=np.zeros((N,2)); vz=np.zeros(N,bool)
for i,(a,z) in L.items(): x,_=sf.read(f'v/{i}.wav'); add(vo,x,a,1.,{'bipo':-.08,'souris':.05 if i!='s2' else 0,'monstre':.08 if i!='o3' else .5,'hibou':-.05 if i!='h3' else -.5}[V[i]['who']]); vz|=(t>a)&(t<z)
# petite pièce : la voix n'est plus « collée » sur l'image
ir=rng.standard_normal((int(.22*SR),2))*np.exp(-np.arange(int(.22*SR))/SR*26)[:,None]; ir=np.stack([filt(ir[:,k],'bandpass',[300,5000]) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); vo+=.13*np.stack([fftconvolve(vo[:,k],ir[:,k])[:N] for k in(0,1)],1)
rms=lambda x:np.sqrt((x**2).mean()); mu*=.10/rms(mu[(g>.9)&(abs(mu[:,0])>1e-4)])
gf=np.ones(N)
for i,(a,z) in L.items(): gf=np.minimum(gf,1-(.93 if i=='h1' else .78 if i in('o1','b5','b6') else .8)*np.clip(np.minimum((t-a+.05)/.05,(z+.08-t)/.08),0,1))
fx=np.tanh(fx*gf[:,None]*.9)
print('voix',rms(vo[vz]),'musique',rms(mu[g>.9]),'sous voix',rms(mu[vz]),'fx sous voix',rms(fx[vz]*.8),'fx pic',abs(fx).max())
sf.write('v/mix.wav',np.tanh(vo+mu+fx*.8),SR)
