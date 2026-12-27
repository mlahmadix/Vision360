import sys; sys.path.append('../..')
from moteur import *
import random
SUS={1:('LA SOURIS',lambda c,x,y,s,t:souris(c,x,y,s,t)),2:('LE HIBOU',lambda c,x,y,s,t:hibou(c,x,y,s,t,(0,0))),3:('LE MONSTRE',lambda c,x,y,s,t:monstre(c,x,y,s,t,(0,0),False,'down'))}
GR=h('ffb92e')
def miettes(c,x,y,R,k=1):  # indice caché : miettes de gruyère autour de la bouche de la Lune
    for a,b,r in((-.36,.50,.034),(-.29,.62,.026),(.20,.56,.036),(.12,.66,.022),(-.42,.60,.018),(.27,.47,.02)):
        c.save(); c.translate(x+a*R,y+b*R); c.rotate(a*9); rr(c,-r*R,-r*R,2*r*R,1.7*r*R,r*R*.5); fs(c,GR,max(2,R*.011)); c.restore()
def lune5(c,x,y,R,t,mood='sad',patch=0,mi=True):
    lune(c,x,y,R,t,mood,patch); mi and miettes(c,x,y,R)
def maison(c,x,y,w,hh,col,toit,win,t,seed):
    c.rectangle(x,y-hh,w,hh+900); fs(c,col,0); poly(c,[(x-22,y-hh),(x+w+22,y-hh),(x+w/2,y-hh-w*.55)]); fs(c,toit,0)
    for i in range(2):
        for j in range(3):
            on=(seed*7+i*3+j*5)%4!=0; rr(c,x+w*(.2+.38*i),y-hh+30+j*105,w*.22,58,8); fs(c,h('ffd98a') if on else h('2a2658'),0)
def ciel(c,t): grad(c,-900,1200,h('0f1a4a'),h('7a4a8c'),-300,1700); stars(c,t)
def toits(c,t):
    ciel(c,t)
    for i,(x,w,hh) in enumerate(((-140,190,130),(70,150,240),(240,210,90),(470,160,200),(650,220,110),(890,170,260),(1080,200,140))): maison(c,x,1130,w,hh,h('3b2f6e'),h('2c2459'),0,t,i)
    # cheminée et fumée
    for k in range(4):
        q=(t*.25+k/4)%1; ell(c,985+40*sin(q*5+k),1010-q*330,24+46*q,20+38*q); fs(c,(.85,.82,1,.22*(1-q)),0)
    c.rectangle(945,1030,80,200); fs(c,h('a5516b'),7); rr(c,930,1010,110,36,8); fs(c,h('c9677f'),7)
    # toit du premier plan
    c.rectangle(-400,1210,1900,1300); fs(c,h('8f3f5c'),0)
    for r in range(13):
        y=1235+r*72
        for i in range(-3,16):
            x=i*110+(55 if r%2 else 0); c.new_path(); c.move_to(x-55,y-30); c.line_to(x-55,y+18); c.arc_negative(x,y+18,55,pi,0); c.line_to(x+55,y-30); c.close_path(); fs(c,h(('9a4663','8a3c58','a34d69')[(i*3+r)%3]),4,h('5d2645'))
    rr(c,-400,1190,1900,40,18); fs(c,h('b85c76'),7)
def roue(c,x,y,r):
    ell(c,x,y,r,r*.9); fs(c,GR,7); ell(c,x,y,r*.78,r*.7); fs(c,h('ffd05e'),0)
    for a,b,q in((-.3,-.2,.16),(.25,.1,.2),(-.1,.35,.11),(.3,-.35,.1)): ell(c,x+a*r,y+b*r,q*r,q*r*.85); fs(c,h('dd8f16'),0)
def cave(c,t):
    grad(c,-300,1300,h('4a3350'),h('7a5058'),-300,1700)
    for r in range(18):
        for i in range(-3,12): rr(c,i*160+(80 if r%2 else 0)-300,-200+r*82,150,72,12); fs(c,(1,.85,.7,.05+.03*((i*5+r*3)%3)),0)
    for y in(420,690,960):
        for i,x in enumerate((90,300,520,740,960)):
            if not(y==690 and i==3): roue(c,x,y-78,78-6*((i+y//10)%3))
        c.rectangle(-300,y,1700,30); fs(c,h('8a5a34'),7)
    c.rectangle(-400,1200,1900,1300); fs(c,h('5c3b3f'),0); c.rectangle(-400,1192,1900,16); fs(c,h('3a2430'),0)
    glow(c,540,250,620,(1,.8,.45),.35+.04*sin(t*9))
def salade(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    for i,(a,b,r) in enumerate(((-95,-95,62),(95,-95,62),(-45,-140,66),(50,-140,66),(0,-100,72))): ell(c,a,b+4*sin(t*6+i),r,r*.85); fs(c,h(('6fcf5b','58b84a')[i%2]),7)
    ell(c,-60,-120,26,26); fs(c,h('ff5f6d'),6); ell(c,70,-110,26,26); fs(c,h('ff5f6d'),6)
    c.move_to(-170,-85); c.curve_to(-150,40,150,40,170,-85); c.close_path(); fs(c,h('7fb8f0'),9); c.restore()
def frame(c,t,kind,name):
    a,b=S[name]; u=(t-a)/(b-a); c.save(); post=[]; P=lambda i:lines[i]
    if kind=='M':
        k=max(0,1-(t-P('l1')[0])/.4) if t>P('l1')[0] else 0; z=1.12-.12*ez(u*1.5)
        zoom(c,z,540+10*sin(t*80)*k,820); toits(c,t); lune5(c,520,760,375,t)
        post.append(lambda:badge(c,'QUI A MANGÉ LA LUNE ?',255,66))
    elif kind=='H':
        n=P('n2')[0]; e=back((t-a)/.3)
        if t>n: zoom(c,1+.03*(t-n),540,820)
        toits(c,t); lune5(c,770,500,215,t); q0=ez((t-n+.2)/.35) if t>n-.2 else 0
        for i,(x,q) in enumerate(((470,.28),(680,.36),(905,.44))):
            p=back((t-n-q*1.2+.25)/.25)
            if p>0:
                c.push_group(); c.save(); c.translate(x,1290); c.scale(p,p); c.translate(-x,-1290)
                [lambda:souris(c,x,1290,.75,t),lambda:hibou(c,x,1290,.7,t),lambda:monstre(c,x,1290,.68,t,(0,0),False,'down')][i](); c.restore(); g=c.pop_group()
                c.set_source_rgb(*h('0e0b2c')); c.mask(g); txt(c,'?',x,1190,130*p,h('ffe066'),16)
        bipo(c,540-325*q0,1290+(1-e)*500,1.3-.32*q0,t,'oh' if t<n-.2 else 'det',('up','up') if t<n-.2 else ('hip','up'),lou=t>=n-.2,look=(.3,0))
    elif kind=='S':
        k=int(name[-1]); grad(c,0,H,h('cfeee6'),h('8fd0c4'))
        for i in range(9): c.rectangle(0,330+i*130,W,6); fs(c,(.1,.35,.4,.35),0); txt(c,str(180-i*20),70,322+i*130,38,(.1,.35,.4),0)
        zoom(c,1+.06*u,540,820); p=back((t-a)/.25); c.save(); c.translate(0,(1-p)*400)
        ell(c,540,1262,330,34); fs(c,(.1,.3,.35,.25),0); SUS[k][1](c,540,1255,(2.1,1.62,1.5)[k-1],t); c.restore(); nm=P('n%d'%(k+2))
        def f():
            badge(c,'SUSPECT N°%d'%k,250,72,'ffd24d',INK); q=back((t-nm[0]-(nm[1]-nm[0])*.6)/.2)
            if q>0: badge(c,SUS[k][0],395,78,rot=.02,p=q)
            fl=1-(t-a)/.2
            if fl>0: c.set_source_rgba(1,1,1,fl); c.paint()
        post.append(f)
    elif name=='int1':
        z=1+.12*u; zoom(c,z,600,900); cave(c,t); spot(c,745,1270)
        bipo(c,270,1290,1.12,t,'det',('hip','point'),look=(.6,0),lean=.05); souris(c,760,1290,1.25,t,scared=1)
    elif kind=='G':
        q=cl((t-a)/(b-a-.35)); toits(c,t); lune5(c,330,600,270,t,'happy',1,mi=False)
        if q<1:
            x=1000-840*q; y=1330-1900*q*(1-q)*.72
            for i in range(1,7):
                r=max(0,q-i*.045); ell(c,1000-840*r,1210-1900*r*(1-r)*.72,16-2*i,16-2*i); fs(c,(1,1,1,.7-.1*i),0)
            souris(c,x,y,1.05,t,bond=1)
        else:
            c.save(); c.translate(160,1320); c.scale(1.25,.72); souris(c,40,0,1.05,t,scared=1); c.restore()
            for i in range(5): spark(c,210+150*cos(i*1.257+t*5),1010+45*sin(i*1.257+t*5),24)
        post.append(lambda:badge(c,'RATÉ !' if q>.62 else 'HIER SOIR…',235,72,'ff5f6d' if q>.62 else '5b6aa8'))
    elif name=='int2':
        up=ez((t-P('h1')[0]-.75)/.7); zoom(c,1.1+.35*up,540+190*up,900-430*up); toits(c,t); lune5(c,730,440,205,t)
        bipo(c,270,1280,1.12,t,'ok',('hip','head'),look=(.5,-.7*up)); hibou(c,755,1280,1.05,t,(0,-.95) if t>P('h1')[0]+.35 else (0,0))
    elif name=='int3':
        zoom(c,1.04+.12*u,600,900); toits(c,t); lune5(c,290,430,150,t); spot(c,745,1270)
        monstre(c,700,1270,1.12,t,(-.2,.1)); salade(c,300,1310,1.15,t)
    elif kind=='L':
        cd=t>=CD; zoom(c,1+.05*u,540,820); toits(c,t); lune5(c,540,560,250,t)
        hibou(c,415,1262,.70,t,(0,-.9)); souris(c,165,1290,.78,t); monstre(c,672,1270,.58,t,(0,0),False,'down'); bipo(c,925,1300,.82,t,'ok',('hip','down'),look=(-.5,0))
        if cd:
            def f():
                x=t-CD; n=3-int(x); fr=x%1; c.save(); c.translate(900,330); p=back(fr/.22); c.scale(p,p); ell(c,0,0,140,140); fs(c,h('ff5f6d'),13)
                c.new_path(); c.arc(0,0,118,-pi/2,-pi/2+2*pi*(1-fr)); c.set_source_rgb(1,1,1); c.set_line_width(13); c.stroke(); txt(c,str(max(n,1)),0,60,170,(1,1,1),18); c.restore()
                txt(c,'Écris ton coupable',540,1440,76,(1,1,1),20); txt(c,'en commentaire !',540,1535,76,h('ffe066'),20)
            post.append(f)
    elif kind=='Z':
        k=ez(u*1.6); zoom(c,1+1.1*k,540-65*k,820+130*k); toits(c,t); lune5(c,520,760,375,t)
        X=478+(1-k)*420+8*sin(t*3); Y=965+(1-k)*420+6*cos(t*3)
        c.move_to(X+145,Y+145); c.line_to(X+250,Y+255); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgb(*h('8a5a34')); c.set_line_width(26); c.stroke()
        ell(c,X,Y,200,200); fs(c,(.75,.95,1,.12),0); ell(c,X,Y,200,200); c.set_source_rgb(*INK); c.set_line_width(28); c.stroke_preserve(); c.set_source_rgb(*YL); c.set_line_width(15); c.stroke()
    elif kind=='F':
        n=P('l2')[0]; zoom(c,1.16+.1*u,520,800); toits(c,t); lune5(c,520,780,390,t,'sad' if t<n else 'happy')
        if t>n: post.append(lambda:badge(c,"C'ÉTAIT ELLE !",255,80,p=back((t-n)/.25)))
    elif kind=='J':
        n=P('b5')[0]; sh=max(0,1-(t-a)/.5); zoom(c,1.05+.1*u,540+18*sin(t*90)*sh,840); toits(c,t); lune5(c,540,420,190,t,'happy')
        hibou(c,150,1250,.74,t,(0,-.8)); souris(c,325,1330,.8,t,scared=1); monstre(c,905,1265,.72,t,(-.5,-.5),False,'down')
        bipo(c,585,1290,1.15,t,'oh',('head','head'),look=(0,-.5))
        fl=1-(t-a)/.25
        if fl>0: post.append(lambda:(c.set_source_rgba(1,1,1,.9*fl),c.paint()))
    else:
        n=P('n8')[0]; pa=max(back((t-n-.75)/.3),0) if t<CR else 0; z2=ez((t-P('l3')[0]+.25)/.3); sh=max(0,1-(t-CR)/.35) if t>CR else 0
        zoom(c,1+.12*z2,540+16*sin(t*95)*sh,820-20*z2); toits(c,t)
        lune5(c,520,760,375,t,'happy' if t>=n+1.1 else 'sad',patch=pa,mi=t>=CR)
        if t<P('l3')[0]-.1:
            c.set_line_cap(1)
            for ww,cc in((26,INK),(14,h('b27a47'))):
                c.set_source_rgb(*cc); c.set_line_width(ww)
                for q in(-52,52): c.move_to(900+q,1400); c.line_to(900+q,830)
                for k in range(6): c.move_to(848,1370-k*95); c.line_to(952,1370-k*95)
                c.stroke()
            bipo(c,900,905,.72,t,'happy' if pa>.9 else 'det',('up','down'))
        if t>CR:
            q=t-CR; rnd=random.Random(3)
            for i in range(26):
                an=rnd.uniform(0,6.28); v=rnd.uniform(250,900); r=rnd.uniform(9,24); ell(c,790+cos(an)*v*q,620+sin(an)*v*q+1100*q*q,r,r*.8); fs(c,GR,4)
            def f():
                p=back(q/.18)
                if q<.75: c.save(); c.translate(690,520); c.rotate(.08); c.scale(p,p); txt(c,'CROC !',0,0,150,h('ffe066'),30); c.restore()
            post.append(f)
    c.restore(); [f() for f in post]; caps(c,t)
if __name__=='__main__': main(frame)
