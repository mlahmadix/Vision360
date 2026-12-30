import sys; sys.path.append('../..')
from moteur import *
CL=X['clac']; CH=X['chute']
def vol(c,x,w,f):
    """personnage avec volume : reflet à gauche, ombre à droite"""
    c.push_group(); f(); g=C.LinearGradient(x-w,0,x+w,0)
    for p,a in((0,(1,1,.85,.09)),(.3,(1,1,.9,0)),(.6,(.1,.05,.3,0)),(1,(.1,.05,.3,.36))): g.add_color_stop_rgba(p,*a)
    c.set_operator(C.OPERATOR_ATOP); c.set_source(g); c.paint(); c.set_operator(C.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
def saladier(c,x,y,s,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    for i,(a,b,r) in enumerate(((-105,-128,44),(105,-126,44),(-60,-165,52),(62,-168,50),(0,-186,56),(-30,-140,50),(34,-138,50))):
        c.new_path()
        for k in range(15): q=k*2*pi/14; R=r*(1 if k%2 else 1.2); c.line_to(a+R*cos(q),b+R*.86*sin(q))
        c.close_path(); fs(c,h(('58b957','86d66f','6cc960')[i%3]),6); c.move_to(a,b+r*.6); c.line_to(a,b-r*.6); c.set_source_rgba(1,1,1,.45); c.set_line_width(5); c.stroke()
    for a,b in((-82,-168),(20,-215),(88,-170)): ell(c,a,b,23,22); fs(c,h('ff4f4f'),6); ell(c,a-7,b-7,6,5); fs(c,(1,1,1,.8),0)
    c.move_to(-160,-125); c.curve_to(-150,-20,-90,0,0,0); c.curve_to(90,0,150,-20,160,-125); c.close_path(); fs(c,(.72,.9,1,.62),9)
    c.move_to(-130,-100); c.curve_to(-122,-50,-100,-32,-80,-24); c.set_source_rgba(1,1,1,.9); c.set_line_width(10); c.stroke()
    rr(c,-170,-138,340,24,12); fs(c,h('e6f6ff'),7); c.restore()
def assiette(c,x,y,s=1,r=0,sale=True):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); ell(c,0,0,95,26); fs(c,(1,1,1),7); ell(c,0,-3,60,14); fs(c,h('dfe6f2'),4)
    if sale:
        for a,b in((-30,-6),(12,2),(34,-5)): ell(c,a,b,9,4); fs(c,h('e2553b'),0)
    c.restore()
def pileass(c,x,y,n,s=1,w=0):
    for i in range(n): assiette(c,x+w*i*i*.5+5*sin(i*2.3),y-i*21*s,s,w*.004*i,i==n-1)
def carton(c,x,y,s,r=0):  # boîte de pizza
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-150,-44,300,44,6); fs(c,h('e8b06d'),8); c.rectangle(-146,-40,292,9); fs(c,h('f7d09a'),0); txt(c,'PIZZA',0,-7,28,h('c22f45'),0); c.restore()
def pizzac(c,x,y,s,r):  # part de pizza
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); poly(c,[(-60,-50),(60,-50),(0,80)]); fs(c,h('ffce4a'),7); rr(c,-72,-72,144,34,17); fs(c,h('d58a45'),7)
    for a,b in((-18,-15),(20,-12),(0,28)): ell(c,a,b,13,13); fs(c,h('e2453b'),0)
    c.restore()
def cantine(c,t,sal=840,fan=True):
    grad(c,-700,930,h('ffe79a'),h('ffc15c'),-700,2600)
    for i in range(-5,14): c.rectangle(i*130,-700,60,1400); fs(c,(1,1,1,.10),0)
    c.rectangle(-700,700,2600,240); fs(c,h('8fd8b6'),6); c.set_source_rgba(1,1,1,.55); c.set_line_width(5)
    for y in(775,850): c.move_to(-700,y); c.line_to(1900,y)
    for i in range(-9,25): c.move_to(i*78,703); c.line_to(i*78,930)
    c.stroke()
    for x in(30,770):  # fenêtres
        rr(c,x-12,468,304,214,14); fs(c,h('b9713f'),8); c.rectangle(x,480,280,190); g=C.LinearGradient(0,480,0,670); g.add_color_stop_rgb(0,*h('6cc6ff')); g.add_color_stop_rgb(1,*h('d6f3ff')); c.set_source(g); c.fill()
        c.save(); c.rectangle(x,480,280,190); c.clip(); ell(c,x+60,660,130,60); ell(c,x+230,670,120,75); fs(c,h('72c76a'),0)
        for a,b in((70,540),(105,530),(140,545)): ell(c,x+a+8*sin(t*.5),b,36,22); fs(c,(1,1,1),0)
        c.restore(); c.rectangle(x+134,480,12,190); c.rectangle(x,570,280,10); fs(c,h('b9713f'),0)
    rr(c,392,464,300,222,12); fs(c,h('2b5148'),14,h('8a5a34')); txt(c,'MENU',542,524,50,h('ffe066'),0); txt(c,'Pizza',542,588,46,(1,1,1),0); txt(c,'Salade',542,652,46,h('a9f08f'),0)
    for i in range(9 if fan else 0): x=-90+i*150; y=390+16*sin(i*1.6); poly(c,[(x-36,y),(x+36,y),(x,y+44)]); fs(c,h(('ff6f7d','5cc8ff','a78bfa')[i%3]),5)
    for x in(150,930): c.move_to(x,-700); c.line_to(x,60); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); poly(c,[(x-28,55),(x+28,55),(x+92,135),(x-92,135)]); fs(c,h('ff6f5e'),8); glow(c,x,150,170,(1,.97,.7),.55)
    c.rectangle(-700,1236,2600,1700); fs(c,h('f6dcae'),0)  # sol en damier
    Y=[1236,1282,1345,1430,1545,1700,1910,2200]
    for j in range(7):
        f=lambda x,y:540+(x-540)*(y-900)/336
        for i in range(-14,24):
            if (i+j)%2: poly(c,[(f(i*110,Y[j]),Y[j]),(f(i*110+110,Y[j]),Y[j]),(f(i*110+110,Y[j+1]),Y[j+1]),(f(i*110,Y[j+1]),Y[j+1])]); c.set_source_rgb(*h('e9a86f')); c.fill()
    for x in(30,770): poly(c,[(x,480),(x+280,480),(x+20,1700),(x-460,1700)]); c.set_source_rgba(1,1,.85,.13); c.fill()  # soleil
    c.rectangle(-700,962,2600,290); fs(c,h('3a9d8f'),8)  # comptoir
    for i in range(-3,8): rr(c,i*250+16,1000,218,205,16); fs(c,h('4fb5a4'),6)
    rr(c,-720,926,2640,42,10); fs(c,h('e3ebf2'),8)
    for x,n in((60,3),(250,1),(430,2)): rr(c,x-105,908,210,20,8); fs(c,h('b9c5d3'),6); pileass(c,x,902,n,.8)
    ell(c,sal,927,150,12); fs(c,(.1,.05,.3,.3),0); saladier(c,sal,922,1.0,t)
def plateau(c,x,y,w,q):
    rr(c,x,y,w,q,22); fs(c,h('ff8a2b'),8); rr(c,x+18,y+15,w-36,q-30,12); fs(c,h('ffb066'),5); rr(c,x+34,y+22,w*.3,9,4); fs(c,(1,1,1,.6),0)
def table(c,t):
    rr(c,-600,1640,2400,70,20); fs(c,h('ffe9c4'),9); c.rectangle(-600,1705,2400,900); fs(c,h('fff6e6'),8)
    for i in range(-6,18):
        for j in range(6):
            if (i+j)%2: c.rectangle(i*100,1709+j*70,100,70); c.set_source_rgb(*h('ff8f7f')); c.fill()
    pileass(c,120,1640,5,1.15); pileass(c,960,1640,3,1.15); rr(c,300,1560,84,86,14); fs(c,h('7fd0ff'),7); carton(c,640,1650,.95,-.05)
def aile(c,x,y,s,a,q=-1):  # aile tendue
    c.save(); c.translate(x+q*105*s,y-225*s); c.scale(q*s,s); c.rotate(a); c.move_to(0,-34); c.curve_to(80,-60,170,-34,235,-6); c.curve_to(180,2,190,18,160,20); c.curve_to(150,38,120,34,110,40); c.curve_to(70,50,20,44,0,30); c.close_path(); fs(c,h('7a4f33'),7); c.restore()
def cartable(c,x,y,s,ouv,t,sec=0,av=True,ar=True):
    c.save(); c.translate(x,y); c.rotate(.07*sin(t*40)*sec); c.scale(s,s)
    if ar:
        rr(c,-60,-330-30*ouv,120,80,34); c.set_source_rgb(*INK); c.set_line_width(30); c.stroke_preserve(); c.set_source_rgb(*h('8b3fd1')); c.set_line_width(14); c.stroke()
        if ouv: rr(c,-185,-400,370,190,40); fs(c,h('7a34ba'),9)
    if av:
        rr(c,-195,-265,390,265,46); fs(c,h('a259e6'),9); rr(c,-130,-120,260,100,24); fs(c,h('8b3fd1'),7)
        if not ouv: rr(c,-195,-270,390,130,44); fs(c,h('b877f5'),9); rr(c,-26,-165,52,52,12); fs(c,YL,7)
        spark(c,-120,-215,26,.9)
    c.restore()
def gruyere(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); poly(c,[(-110,40),(110,40),(110,-20),(-60,-70),(-110,-20)]); fs(c,h('ffc93c'),8)
    for a,b,q in((-60,0,17),(10,12,13),(66,-2,18),(-10,-34,11)): ell(c,a,b,q,q*.8); fs(c,h('e09a1c'),4)
    c.restore()
def miettes(c,pts):
    for i,(x,y,r) in enumerate(pts): poly(c,[(x-r,y),(x-r*.2,y-r*.8),(x+r,y-r*.2),(x+r*.5,y+r*.6),(x-r*.5,y+r*.6)]); fs(c,h('ffc93c'),4)
def lignes(c,t,col,al,x=540,y=820):
    for i in range(26):
        A=i*2*pi/26+.04*sin(int(t*15)*9+i); w=.045+.03*(i%3); poly(c,[(x+560*cos(A),y+640*sin(A)),(x+1700*cos(A-w),y+1700*sin(A-w)),(x+1700*cos(A+w),y+1700*sin(A+w))]); c.set_source_rgba(*h(col),al); c.fill()
def voile(c,k): c.save(); c.identity_matrix(); c.set_source_rgba(.05,.04,.2,k); c.paint(); c.restore()
def B(c,x,y,s,t,mood,arm,look=(0,0),lean=0,**k): vol(c,x,150*s,lambda:bipo(c,x,y,s,t,mood,arm,look=look,lean=lean,**k))
def M(c,x,y,s,t,look,leaf,arm,gros=1.0):
    def f(): c.save(); c.translate(x,y); c.scale(gros,1); c.translate(-x,-y); monstre(c,x,y,s,t,look,leaf,arm); c.restore()
    vol(c,x,210*s*gros,f)
def Ho(c,x,y,s,t,look=(0,0),pt=None,q=-1):
    def f():
        hibou(c,x,y,s,t,look)
        if pt is not None: aile(c,x,y,s,pt,q)
    vol(c,x,140*s,f)
def So(c,x,y,s,t,**k): vol(c,x,150*s,lambda:souris(c,x,y,s,t,**k))
def frame(c,t,kind,name):
    a,b=S[name]; u=(t-a)/(b-a); v=t-a; d=b-a; c.save(); post=[]
    if name=='accuse':
        if v<.8:
            zoom(c,1.0+.12*ez(v/.8),540,960); c.translate(8*sin(t*70)*max(0,1-v*2),0); cantine(c,t,865,False)
            pileass(c,150,1390,12,1.25,-1.2-6*v)
            B(c,480,1410,1.85,t+.3,'oh',('up','up'),(.9*sin(t*22),0),hat=False)
            for i in range(9):
                q=v+.12*i; x=(20,110,200,770,850,930,1010,90,900)[i]; y=300+((i*197)%420)+900*q*q; assiette(c,x+60*sin(i),min(y,1330+(i%3)*30),.95,t*(5+i%3)*(-1)**i)
            table(c,t); post.append(lambda:badge(c,'40 PIZZAS DISPARUES !',185,68,rot=-.035,p=back(v/.12+.45)))
        else:
            w=v-.8; zoom(c,1.0+.10*back(w/.18)+.03*w,540,960); cantine(c,t,190,False); lignes(c,t,'ff4d5e',.55,520,900)
            Ho(c,690,1420,1.9,t,(-.5,.3),-.02+.12*sin(t*26),-1); table(c,t); post.append(lambda:badge(c,'COUPABLE ?!',185,96,rot=.03,p=back(w/.15)))
    elif name=='bouche':
        k=v>d*.42; zoom(c,(1.5 if k else 1.18)+.08*u,540,990 if k else 960); cantine(c,t,865); 
        if not k: Ho(c,170,1330,1.05,t,(.9,.1))
        B(c,540,1400,1.75,t,'oh' if not k else 'sad',('hip','head') if k else ('up','hip'),(0,-.1) if k else (-.8,0),hat=False,lean=0 if k else .05*sin(t*9)); table(c,t)
        if k:
            r=(t*1.6)%1; ell(c,540,955,70+26*r,46+20*r); c.set_source_rgba(1,.3,.36,1-r*.7); c.set_line_width(13); c.stroke()
    elif name=='pizzas':
        w=t-CH; zoom(c,1.0+.04*u,540,950); c.translate(0,14*sin(t*80)*max(0,1-w*2.5) if w>.2 else 0); cantine(c,t,890,False)
        B(c,810,1420,1.05,t,'oh',('head','head'),(-.7,-.8),hat=False)
        f=cl(w/.34)**2; n=19
        for i in range(n):
            x0=600+20*sin(i*1.9+t*2)*(i/n); y0=1420-i*43; r0=.05*sin(i*2.7)
            tx=560+((i*137)%560)*.8-40; ty=1450-((i*83)%300)
            carton(c,x0+(tx-x0)*f,y0+(ty-y0)*f-120*sin(pi*f)*(i/n),1.12,r0+f*(.5*sin(i*5)))
        Ho(c,235,1420,1.55,t,(.7,-.2),-.35-.1*sin(t*5),1); table(c,t); post.append(lambda:badge(c,'40 PIZZAS !',190,92,'ff8a2b',p=back(v/.2)))
    elif name=='heros':
        p=back(v/.28); zoom(c,1.1+.1*u,540,960); cantine(c,t,900); lignes(c,t,'fff3b0',.35)
        for i in range(6): carton(c,250+(i*173)%640,1290-((i*61)%110),1.1,.35*sin(i*4))
        c.save(); c.rectangle(-900,-900,3000,2340); c.clip(); B(c,500,1880-470*p,1.85,t,'det',('hip','up'),(.6,-.2),lou=True); c.restore()
        for i in range(5):
            q=cl(v/.7); x=140+i*200; carton(c,x+(x-540)*q*1.3,1230-700*q+1000*q*q+(i%2)*90,.95,(i-2)*2.2*q)
        for i in range(6): carton(c,110+i*175,1505-(i%2)*46,1.1,.22*sin(i*3))
        table(c,t)
    elif name=='miettes':
        g=ez((v-.15)/1.0); zoom(c,1.22+.1*u,520,1060); cantine(c,t,840); cartable(c,770,1440,1.0,0,t,1 if v>.7 else 0)
        miettes(c,[(300+i*46,1475+18*sin(i*2),13+5*(i%3)) for i in range(8)]); B(c,250,1410,1.15,t,'oh',('down','hip'),(.8,.7),lean=.16)
        x=290+400*g; y=1330-20*g
        c.move_to(x-60,y+110); c.line_to(x-150,y+190); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(52); c.stroke_preserve(); c.set_source_rgb(*h('8a5a34')); c.set_line_width(32); c.stroke()
        c.save(); ell(c,x,y,140,140); c.clip(); c.set_source_rgb(*h('f6dcae')); c.paint(); miettes(c,[(x-70+i*70-(g*160)%70,y+26*sin(i*2.2+3*g),34+8*(i%2)) for i in range(4)]); c.set_source_rgba(.7,.93,1,.22); c.paint(); c.restore()
        ell(c,x,y,140,140); c.set_source_rgb(*INK); c.set_line_width(38); c.stroke_preserve(); c.set_source_rgb(*YL); c.set_line_width(20); c.stroke(); c.new_path(); c.arc(x,y,105,pi*1.05,pi*1.4); c.set_source_rgba(1,1,1,.9); c.set_line_width(12); c.stroke()
        table(c,t)
    elif name=='souris':
        p=back((v-.02)/.3); zoom(c,1.06+.08*u,520,960); cantine(c,t,890,False); lignes(c,t,'fff3b0',.3*max(0,1-v)); cartable(c,480,1440,1.35,1,t,.4,False,True)
        c.save(); c.rectangle(-900,-900,3000,2230); c.clip(); So(c,480,1650-420*p-14*abs(sin(t*9)),1.55,t,scared=1); c.restore()
        cartable(c,480,1440,1.35,1,t,.4,True,False); gruyere(c,300+6*sin(t*20),1170-10*abs(sin(t*9)),.95,-.25)
        if v>d*.62: q=(v-d*.62); pizzac(c,770,730,1.1*back(q/.2),.2*sin(t*8)); c.set_source_rgb(*h('ff2f45')); c.set_line_width(24); c.set_line_cap(1); c.move_to(690,650); c.line_to(850,815); c.move_to(850,650); c.line_to(690,815); c.stroke()
        table(c,t); post.append(lambda:v<d*.6 and badge(c,'GRUYÈRE : OUI',180,84,'ff9f1c',p=back((v-.3)/.2)) if v>.3 else None); post.append(lambda:v>=d*.6 and badge(c,'PIZZAS : NON !',180,84,p=back((v-d*.6)/.2)))
    elif name=='monstre':
        dx=900*(1-ez(v/.3)); zoom(c,1.04+.05*u,540,960); c.translate(dx,0); cantine(c,t,560)
        M(c,730,1410,1.45,t,(.7 if sin(t*5)>0 else -.7,-.5),False,'down',1.16)
        plateau(c,545,1190,370,84); c.translate(-dx*.6,0)  # plateau devant le ventre
        B(c,235,1420,1.45,t,'det',('hip','point'),(.9,-.2),lean=.07); table(c,t)
        for i in range(3): q=(v*1.4+i/3)%1; X_=700+90*i+20*sin(q*7); Y_=770-150*q; c.rectangle(X_+13,Y_-62,9,62); fs(c,INK,4); ell(c,X_,Y_,22,16); fs(c,h('ff6f7d'),6)
    elif name=='ventre':
        z=max(0,t-lines['o1'][1]); zoom(c,1.12+.12*u,560,960); c.translate(9*sin(t*60)*(0<z<.4),0); cantine(c,t,200,False); gl=1.2+.05*sin(z*50)*(z>0)
        M(c,600,1420,1.75,t,(-.6 if v<d*.6 else .8,-.3),True,'up',gl)
        plateau(c,375,1190+6*sin(t*11),450,100); table(c,t)
        for i in range(3): q=(v*.9+i/3)%1; ell(c,430-20*i,700+260*q,13,19); fs(c,(.6,.88,1,1-q),4)
        if z>0: post.append(lambda:txt(c,'GROUIK !',540,185,120*back(z/.15),h('ffe066'),22))
    elif name=='indice':
        L0,L1=lines['b5']; m=L0+(L1-L0)*.42; k=(t-m)/((L1-m)/3); zoom(c,.98+.1*u,540,940); cantine(c,t,560,False); voile(c,.28)
        Ho(c,165,1410,1.15,t,(.5,-.1)); So(c,425,1420,1.1,t,scared=1); M(c,760,1410,1.2,t,(-.7*sin(t*4),-.2),False,'down',1.1); plateau(c,620,1235,280,66)
        table(c,t)
        if k<0: post.append(lambda:badge(c,'TROUVE L\'INDICE !',190,88,'7a4fe0',p=back(v/.2)))
        else:
            n=3-min(2,int(k)); w=k%1; r=C.PI if hasattr(C,'PI') else pi
            def g():
                ell(c,540,190,118,118); fs(c,h('14184a'),14); c.new_path(); c.arc(540,190,95,-pi/2,-pi/2+2*pi*(1-w)); c.set_source_rgb(*h('ffd24d')); c.set_line_width(22); c.stroke(); txt(c,str(n),540,190+54*(1.25-.25*ez(w*4)),150*(1.25-.25*ez(w*4)),(1,1,1),16)
            post.append(g)
    elif name=='revele':
        z=ez(v/.35); zoom(c,1.0+.55*z,540,940-60*z); cantine(c,t,600); c.save(); c.translate(600,800); c.rotate(t*.4)
        for i in range(14): c.rotate(pi/7); poly(c,[(0,0),(2600,-240),(2600,240)]); c.set_source_rgba(1,1,.6,.30); c.fill()
        c.restore(); glow(c,600,800,620,(1,1,.7),.7); ell(c,600,927,190,14); fs(c,(.1,.05,.3,.3),0); saladier(c,600,922,1.5+.05*sin(t*14),t)
        for i in range(7): spark(c,600+330*cos(i*.9+t),760+260*sin(i*.9+t),26+12*sin(t*7+i))
        B(c,350,1330,1.0,t,'happy',('hip','up'),(.8,-.6)); 
    elif name=='dessert':
        zoom(c,1.02+.42*ez((v-.1)/d),560,960); cantine(c,t,170); M(c,590,1420,1.75,t,(0,-.1) if v>.5 else (.8,-.2),False,'down',1.38)
        c.save(); c.translate(590,705); c.rotate(-.12+.02*sin(t*3)); carton(c,0,0,1.15); c.restore()
        for x,y,r in((440,1225,.5),(745,1240,-.6),(595,1290,.1)): pizzac(c,x,y,.5,r)
        table(c,t)
    elif name=='compte':
        zoom(c,1.12+.08*u,500,960); cantine(c,t,865); pileass(c,150,1390,6,1.1); Ho(c,500,1420,2.0,t,(.3,.1)); table(c,t)
        for i in range(5): carton(c,860,1420-i*44,.95,.04*sin(i*3))
    elif name=='petits':
        zoom(c,1.2+.06*u,540,960); cantine(c,t,170); x=560; M(c,x,1420,1.75,t,(-.5,.2) if v<d*.55 else (.5,-.6),False,'down',1.38); pizzac(c,x,1215+8*sin(t*9),.55,.2*sin(t*7)); table(c,t)
    elif name=='suite':
        k=ez(v/.8); zoom(c,1.06+.05*u,540,940); cantine(c,t,890,False); rr(c,150,760,150,150,28); fs(c,(1,1,1),9)
        x=560-60*k; pr=cl((v-d+.42)/.3); 
        fx=290+(225-290)*ez(pr); fy=1190+(835-1190)*ez(pr)
        for q in(-1,1): ell(c,225+q*24,838,9,9); fs(c,INK,0)
        limb(c,[(x-30,1260),(x-200,1420),(260,1330),(fx,fy+30)],h('3d3f6b'),15,6); c.save(); c.translate(fx,fy); rr(c,-46,-34,92,70,18); fs(c,YL,8); c.restore()
        B(c,x+40,1410-22*abs(sin(t*8)),1.65,t,'happy' if (t*2)%2<1.2 else 'ok',('hip','up'),(.5,-.2)); table(c,t)
        def g():
            q=back((v-.9)/.25)
            if q>0:
                c.save(); c.translate(880,490); c.scale(.95*q,.95*q)
                for i in(2,1,0): c.save(); c.rotate(.13*(i-1)+.03*sin(t*6)); rr(c,-125,-165,250,320,10); fs(c,(1,1,1),8); [(c.rectangle(-95,-120+j*44,190,6),fs(c,h('b9cdf0'),0)) for j in range(6)]; c.restore()
                c.save(); c.rotate(-.13+.03*sin(t*6)); txt(c,'0/20',0,30,112,h('ff2f45'),14); c.restore(); c.restore()
            badge(c,'ABONNE-TOI !' if v<1.0 else 'Et toi, tu finis ta salade ?',185,96 if v<1.0 else 62,'ff4d5e' if v<1 else '3f9b4b',p=back(v/.2) if v<1 else back((v-1)/.2))
        post.append(g)
    else:
        w=t-CL; grad(c,-400,2400,h('0b0d2b'),h('171a4a'),-600,2300); zoom(c,1+.05*u+.05*back((w-.5)/.12)*(w>.5),540,960)
        c.save(); c.translate(0,0); saladier(c,865,922,1.0,t); c.restore(); c.set_source_rgba(.05,.06,.2,.72); c.paint()
        ouv=ez((w-.3)/.1)
        if ouv>0:
            m=[mouth(n,t) for n in('hibou','souris','monstre')]
            for x,y,g_,r,col in((225,850,92,78,'ffc23c'),(540,640,70,56,'ffffff'),(850,830,98,82,'b8f27c')):
                for q in(-1,1): ell(c,x+q*g_,y,r,r*1.1*ouv); fs(c,h(col),0); ell(c,x+q*g_+(540-x)*.05,y+10,r*.45,r*.5*ouv); fs(c,INK,0)
            for (x,y,W_),o in zip(((225,1010,110),(540,765,90),(850,1000,150)),m): ell(c,x,y,W_*.5,6+44*o); fs(c,h('c23a55'),0)
        glow(c,540,1330,330,(.3,.85,1),.3); c.push_group(); bipo(c,540,1420,1.05,t,'oh',('up','up'),hat=False,charge=.8,look=(0,-.6)); c.pop_group_to_source(); c.paint_with_alpha(.85)
        if w<.42: p=back(w/.12); post.append(lambda:(c.save(),c.translate(540,800),c.rotate(-.08),c.scale(p,p),txt(c,'CLAC !',0,0,240,h('ffe066'),30),c.restore()))
    c.restore(); [f() for f in post]; caps(c,t)
    if name in('pizzas','monstre','revele') and v<.07: c.set_source_rgba(1,1,1,.55*(1-v/.07)); c.paint()
if __name__=='__main__': main(frame)
