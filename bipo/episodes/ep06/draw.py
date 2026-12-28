import sys; sys.path.append('../..')
from moteur import *
import random
R0=random.Random(8); FL=[(R0.uniform(-100,1180),R0.uniform(0,2100),R0.uniform(4,11),R0.uniform(60,150),R0.uniform(0,6)) for _ in range(70)]
def sapin(c,x,y,s,col,v=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.transform(C.Matrix(1,0,-v,1,0,0)); c.rectangle(-16,-30,32,60); fs(c,h('4a3040'),0)
    for k in range(3):
        w=120-26*k; yy=-20-k*85; poly(c,[(-w,yy),(w,yy),(0,yy-150)]); fs(c,col,0)
        poly(c,[(-w*.42,yy-87),(0,yy-150),(w*.42,yy-87),(w*.15,yy-100),(-w*.12,yy-84)]); fs(c,h('dfeaff'),0)
    c.restore()
def neige(c,t,v=0):
    for x,y,r,q,p in FL: ell(c,(x+30*sin(t+p)-v*60+100)%1280-100,(y+q*t)%2100-100,r,r); fs(c,(1,1,1,.8),0)
def foret(c,t,v=0):
    grad(c,-900,1250,h('0b1440'),h('4b5fa6'),-300,1700); stars(c,t); glow(c,860,470,420,(.8,.88,1),.35)
    for i in range(12): sapin(c,-60+i*108,1010+20*(i%3),.95+.25*((i*5)%3),h('22336f'),v*.10)
    for i,(x,s) in enumerate(((-20,1.9),(150,1.5),(960,1.6),(1110,2.0))): sapin(c,x,1140+20*(i%2),s,h('1c4a5c'),v*.14)
    c.move_to(-400,1160); c.curve_to(100,1090,700,1210,1500,1120); c.line_to(1500,2500); c.line_to(-400,2500); c.close_path(); fs(c,h('dfe9ff'),0)
    c.move_to(-400,1330); c.curve_to(200,1270,800,1390,1500,1300); c.line_to(1500,2500); c.line_to(-400,2500); c.close_path(); fs(c,h('c6d5f7'),0)
def tente(c,x,y,s,col,t,v=0,lum=True):
    c.save(); c.translate(x,y); c.scale(s*(1+.05*v),s*(1-.07*v)); ell(c,0,0,250,26); fs(c,(.1,.15,.4,.25),0)
    poly(c,[(-230,0),(230,0),(0,-300)]); fs(c,h(col),9); poly(c,[(-88,0),(88,0),(0,-230)]); fs(c,h('ffcf6b') if lum else h('2a2658'),7)
    c.move_to(0,-300); c.line_to(0,-345); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); poly(c,[(0,-345),(62,-325),(0,-303)]); fs(c,h('ff5f6d'),6); c.restore()
def feu(c,x,y,s,t):
    glow(c,x,y-60*s,330*s,(1,.65,.25),.4+.05*sin(t*13)); c.save(); c.translate(x,y); c.scale(s,s)
    for a in(-.3,.3): c.save(); c.rotate(a); rr(c,-85,-20,170,32,14); fs(c,h('7a4a34'),7); c.restore()
    for w,hh,co in((58,150,'ff7a3c'),(34,95,'ffd24d')):
        k=1+.12*sin(t*15+w); c.move_to(-w,-22); c.curve_to(-w*1.2,-hh*.5,-w*.2,-hh*.6,6*sin(t*11),-hh*k); c.curve_to(w*.3,-hh*.6,w*1.2,-hh*.5,w,-22); c.close_path(); fs(c,h(co),6 if w>50 else 0)
    c.restore()
def zzz(c,t):  # indice caché : les Z tombent d'en haut, d'au-dessus de l'image
    if snu(t)<0: return
    for i in range(5):
        q=(t*.42+i/5)%1; al=min(1,(1-q)*2.2); x=(150,930,235,850,120)[i]+34*sin(q*7+i); y=-40+640*q
        c.save(); c.translate(x,y); c.rotate(.3*sin(q*6+i)); c.push_group(); txt(c,'Z',0,0,118-60*q,h('bfe6ff'),16); c.pop_group_to_source(); c.paint_with_alpha(al); c.restore()
def rron(c,t,y=420,size=150):
    u=snu(t)
    if u<0: return
    if u<.62:
        s='RRRRON'[:max(1,int(u/.62*7.5))]; p=.8+.3*snore(t); c.save(); c.translate(540+5*sin(t*95),y+4*sin(t*83)); c.rotate(-.06); c.scale(p,p); txt(c,s,0,0,size,h('ffe066'),28); c.restore()
    else:
        c.save(); c.translate(540,y); c.rotate(.05); txt(c,'pchiii…',0,0,size*.6,(1,1,1),20); c.restore()
def secoue(c,t,k=1): v=snore(t)*k; c.translate(9*v*sin(t*88),7*v*sin(t*101))
SUS={1:('LA SOURIS',lambda c,x,y,s,t:souris(c,x,y,s,t)),2:('LE HIBOU',lambda c,x,y,s,t:hibou(c,x,y,s,t,(0,0))),3:('LE MONSTRE',lambda c,x,y,s,t:monstre(c,x,y,s,t,(0,0),False,'down'))}
def studio(c,t,ec=True):
    grad(c,-300,1250,h('3a2358'),h('5a3a72'),-300,1700)
    for r in range(8):
        for i in range(-2,11):
            x=i*130+(65 if r%2 else 0); y=60+r*130; rr(c,x,y,118,118,18); fs(c,h(('4b3069','553878')[(i+r)%2]),0)
    c.rectangle(-400,1240,1900,1300); fs(c,h('7a4d3c'),0); c.rectangle(-400,1232,1900,16); fs(c,h('3a2430'),0); ell(c,560,1330,480,75); fs(c,h('c2475f'),0); ell(c,560,1330,400,55); fs(c,h('dd6a78'),0)
    if ec:
        rr(c,90,560,400,300,26); fs(c,h('20204a'),12); c.save(); rr(c,112,582,356,256,12); c.clip(); c.translate(112,560); c.scale(.33,.33); c.translate(0,-480); foret(c,t); tente(c,330,1230,1,'ff9f5a',t); feu(c,760,1230,1,t); c.restore()
def micro(c,x,y,t):
    c.set_line_cap(1)
    for w,co in((30,INK),(14,h('9aa3c8'))): c.move_to(x-130,1330); c.line_to(x-130,y-120); c.line_to(x,y); c.set_line_width(w); c.set_source_rgb(*co); c.stroke()
    ell(c,x,y,58,66); fs(c,h('c9d2f2'),9); c.set_source_rgba(.2,.2,.45,.5); c.set_line_width(5)
    for k in(-30,0,30): c.move_to(x-48,y+k); c.line_to(x+48,y+k)
    c.stroke(); c.rectangle(x-56,y+32,112,20); fs(c,h('ff5f6d'),6)
def antenne(c,t):
    on=.75+.25*sin(t*6); glow(c,905,565,260,(1,.2,.3),.35*on); rr(c,790,500,230,130,24); fs(c,h('ff4d5e'),10); txt(c,"À",905,555,42,(1,1,1),0); txt(c,"L'ANTENNE",905,604,38,(1,1,1),0)
def fauteuil(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-240,-480,480,480,110); fs(c,h('3f7f8c'),10); 
    for q in(-1,1): rr(c,q*225-55,-230,110,240,50); fs(c,h('4f98a6'),10)
    c.restore()
def bulle(c,x,y,t):
    r=22+62*snore(t); ell(c,x+r*.8,y+r*.3,r,r); fs(c,(.75,.93,1,.55),6); ell(c,x+r*.5,y-r*.1,r*.2,r*.28); fs(c,(1,1,1,.9),0)
def frame(c,t,kind,name):
    a,b=S[name]; u=(t-a)/(b-a); c.save(); post=[]; P=lambda i:lines[i]; v=snore(t)
    if kind=='C':
        secoue(c,t,1.6); zoom(c,1.1-.08*ez(u*1.4),540,900); foret(c,t,v); tente(c,250,1235,1.0,'5bb0e8',t,v,False); tente(c,900,1225,.85,'b78cf0',t,v,False); tente(c,560,1330,1.45,'ff9f5a',t,v)
        p=back((t-.85)/.3)
        if p>0: bipo(c,560,1350+(1-p)*380,1.12,t,'oh',('head','head'),look=(0,-.5))
        neige(c,t,v)
        post.append(lambda:(zzz(c,t),badge(c,'QUI RONFLE ?!',255,96),rron(c,t,480,165)))
    elif kind=='H':
        n=P('n1')[0]; zoom(c,1+.05*u,540,900); foret(c,t)
        for i,(x,co,q) in enumerate(((190,'5bb0e8',.42),(540,'b78cf0',.49),(890,'7fd08a',.56))):
            tente(c,x,1215,.78,co,t); p=back((t-n-(P('n1')[1]-n)*q)/.22)
            if p>0: txt(c,'?',x,965,190*p,h('ffe066'),24)
        feu(c,820,1375,.8,t); bipo(c,400,1390,.95,t,'det',('hip','head'),look=(.4,-.5)); neige(c,t)
        q=back((t-n)/.25); post.append(lambda:badge(c,'3 H DU MATIN',255,84,'5b6aa8',p=q) if q>0 else None)
        if t>P('n1')[1]-1.65: post.append(lambda:txt(c,'Ouvre tes oreilles !',540,440,72,h('ffe066'),20))
    elif kind=='S':
        k=int(name[-1]); grad(c,0,H,h('d9dcff'),h('98a5ea'))
        for i in range(9): c.rectangle(0,330+i*130,W,6); fs(c,(.15,.2,.5,.3),0); txt(c,str(180-i*20),70,322+i*130,38,(.15,.2,.5),0)
        zoom(c,1+.06*u,540,820); p=back((t-a)/.25); c.save(); c.translate(0,(1-p)*400)
        ell(c,540,1262,330,34); fs(c,(.1,.15,.4,.25),0); SUS[k][1](c,540,1255,(2.1,1.62,1.5)[k-1],t); c.restore(); nm=P('n%d'%(k+2))
        def f():
            badge(c,'SUSPECT N°%d'%k,250,72,'ffd24d',INK); q=back((t-nm[0]-(nm[1]-nm[0])*.6)/.2)
            if q>0: badge(c,SUS[k][0],395,78,rot=.02,p=q)
            fl=1-(t-a)/.2
            if fl>0: c.set_source_rgba(1,1,1,fl); c.paint()
        post.append(f)
    elif name=='int1':
        secoue(c,t); zoom(c,1.03+.1*u,620,950)
        poly(c,[(-900,1700),(540,-250),(1980,1700)]); grad(c,-300,1400,h('2c5f96'),h('5bb0e8'),-900,2900)
        c.set_source_rgba(1,1,1,.16); c.set_line_width(10)
        for x in(-560,-100,540,1180,1640): c.move_to(540,-250); c.line_to(x,1500)
        c.stroke(); glow(c,560,520,430,(1,.85,.45),.55); c.move_to(560,-200); c.line_to(560,440); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); rr(c,510,440,100,130,24); fs(c,h('ffd98a'),9)
        c.rectangle(-900,1230,2900,1300); fs(c,h('3c6f9e'),0); rr(c,545,1235,420,110,50); fs(c,h('ff8f7a'),9)
        bipo(c,270,1310,1.12,t,'det',('hip','point'),look=(.6,0),lean=.05); souris(c,755,1285,1.35,t)
        for q in(-1,1):  # bouchons en gruyère
            X,Y=755+q*142,893; c.save(); c.translate(X,Y); c.rotate(q*.3); rr(c,-34,-28,68,56,14); fs(c,h('ffb92e'),7); ell(c,-8,-6,10,9); fs(c,h('dd8f16'),0); ell(c,14,10,7,6); fs(c,h('dd8f16'),0); c.restore()
        post.append(lambda:(zzz(c,t),rron(c,t,330,130)))
    elif name=='int2':
        secoue(c,t); zoom(c,1.03+.1*u,600,950); foret(c,t,v); neige(c,t,v)
        c.rectangle(120,1130,40,240); fs(c,h('7a4a34'),8); c.rectangle(890,1130,40,240); fs(c,h('7a4a34'),8)
        hibou(c,530,1190,1.35,t,(-.3,.5) if t<P('h1')[0] else (0,0)); rr(c,70,1110,920,60,16); fs(c,h('a5673f'),9)
        for i in range(9): rr(c,170+7*(i%3),1085-i*26,190,26,6); fs(c,h(('ffffff','e9efff')[i%2]),6)
        c.save(); c.translate(75,0); c.move_to(860,1110); c.line_to(900,930); c.line_to(820,850); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke(); glow(c,790,960,260,(1,.9,.5),.5); poly(c,[(770,800),(870,850),(790,930),(715,870)]); fs(c,h('ff5f6d'),8); c.restore()
        rr(c,395,1190,290,100,16); fs(c,h('ffd24d'),8); txt(c,'JE BOSSE',540,1258,54,INK,0)
        post.append(lambda:(zzz(c,t),rron(c,t,330,130)))
    elif name=='int3':
        secoue(c,t); zoom(c,1.03+.1*u,560,950); foret(c,t,v); tente(c,860,1200,1.0,'7fd08a',t,v); feu(c,215,1330,1.05,t); monstre(c,590,1330,1.28,t,(0,0),False,'up'); neige(c,t,v)
        post.append(lambda:(zzz(c,t),rron(c,t,330,130)))
    elif kind in 'LU':
        cd=kind=='L' and t>=CD; up=kind=='U'; secoue(c,t); zoom(c,1+.05*u,540,820); foret(c,t,v); L=(0,-.95) if up else (0,0)
        if not up: tente(c,540,1190,1.2,'ff9f5a',t,v)
        hibou(c,415,1262,.76,t,L); souris(c,165,1290,.85,t); monstre(c,672,1270,.63,t,L,False,'down'); bipo(c,920,1300,.88,t,'oh' if up else 'ok',('hip','up' if up else 'down'),look=(-.2,-.95) if up else (-.5,0)); neige(c,t,v)
        if cd:
            def f():
                zzz(c,t); x=t-CD; n=3-int(x); fr=x%1; c.save(); c.translate(540,330); p=back(fr/.22); c.scale(p,p); ell(c,0,0,140,140); fs(c,h('ff5f6d'),13)
                c.new_path(); c.arc(0,0,118,-pi/2,-pi/2+2*pi*(1-fr)); c.set_source_rgb(1,1,1); c.set_line_width(13); c.stroke(); txt(c,str(max(n,1)),0,60,170,(1,1,1),18); c.restore(); rron(c,t,670,120)
                txt(c,'Écris ton coupable',540,1440,76,(1,1,1),20); txt(c,'en commentaire !',540,1535,76,h('ffe066'),20)
            post.append(f)
        if up: post.append(lambda:badge(c,'… SILENCE …',255,72,'5b6aa8'))
    elif kind=='P':
        grad(c,0,H,h('16204f'),h('2f3f8a')); q=ez((t-a)/1.3); t0=S['mug3'][0]; t1=CD+3
        for y,ti,co,fn in((420,'LA VOIX','ff8f7a',lambda z:mouth('narr',z)),(720,'LE RONFLEMENT','7fe3f7',lambda z:snore(z)*(.75+.25*sin(z*60)))):
            rr(c,60,y-20,960,240,28); fs(c,(.05,.07,.22,.85),8); txt(c,ti,95,y+38,46,h(co),0,'l')
            for i in range(int(84*q)):
                z=t0+(t1-t0)*i/84; w=max(6,150*max(fn(z),fn(z+.05))); rr(c,92+i*10.7,y+130-w/2,7,w,3); fs(c,h(co),0)
        X=92+84*10.7*q; c.rectangle(X,390,6,560); fs(c,h('ffe066'),0)
        bipo(c,540,1370,.92,t,'oh',('head','up'),look=(0,-.8)); post.append(lambda:badge(c,'LA PREUVE',255,84,'ffd24d',INK))
    elif kind=='B':
        zoom(c,1.25+.15*u,540,1000); foret(c,t,v); bipo(c,540,1370,1.6,t,'det',('hip','up'),look=(.1,-.9),lean=-.03); neige(c,t,v); post.append(lambda:zzz(c,t))
    else:
        w=ez((t-a)/.4) if kind=='R' else 1; secoue(c,t,1.2)
        if kind=='R' and w<1: c.translate(0,-1900*(1-w))
        zoom(c,(1.12-.1*ez(u*1.5)) if kind=='R' else 1.02+.06*u,540,900); studio(c,t,kind!='Y')
        if kind=='R':
            antenne(c,t); fauteuil(c,560,1300,1.2); ours(c,560,1290,1.32,t,v); micro(c,300,930,t)
            if not talking('narr',t) and v>0: bulle(c,595,860,t)
            post.append(lambda:rron(c,t,430,150) if t>P('n8')[1] else None)
            if t>P('n8')[0]-.15: post.append(lambda:badge(c,'LE NARRATEUR !',255,84,p=back((t-P('n8')[0]+.15)/.25)))
        elif kind=='V':
            fauteuil(c,690,1300,1.15); ours(c,690,1290,1.25,t,v); bulle(c,725,880,t); bipo(c,230,1340,1.0,t,'oh',('hip','point'),look=(.7,-.1)); post.append(lambda:rron(c,t,360,140) if t>P('b5')[1] else None)
        else:
            fauteuil(c,810,1240,.9); ours(c,810,1232,.98,t,v); bulle(c,838,910,t); micro(c,640,1010,t); bipo(c,340,1360,1.35,t,'oh',('head','head'),look=(0,0))
            post.append(lambda:(zzz(c,t),rron(c,t,400,165)) if t>P('b6')[1] else None)
    c.restore(); [f() for f in post]; caps(c,t)
if __name__=='__main__': main(frame)
