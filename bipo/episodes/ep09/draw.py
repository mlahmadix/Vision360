import sys; sys.path.append('../..')
from moteur import *
GO=X['go']; DR=X['dring']; TA=X['tamp']; ROUGE=h('ff2f45')
def vol(c,x,w,f):
    """personnage avec volume : reflet à gauche, ombre à droite"""
    c.push_group(); f(); g=C.LinearGradient(x-w,0,x+w,0)
    for p,a in((0,(1,1,.85,.09)),(.3,(1,1,.9,0)),(.6,(.1,.05,.3,0)),(1,(.1,.05,.3,.36))): g.add_color_stop_rgba(p,*a)
    c.set_operator(C.OPERATOR_ATOP); c.set_source(g); c.paint(); c.set_operator(C.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
def aile(c,x,y,s,a,q=-1):  # aile tendue
    c.save(); c.translate(x+q*105*s,y-225*s); c.scale(q*s,s); c.rotate(a); c.move_to(0,-34); c.curve_to(80,-60,170,-34,235,-6); c.curve_to(180,2,190,18,160,20); c.curve_to(150,38,120,34,110,40); c.curve_to(70,50,20,44,0,30); c.close_path(); fs(c,h('7a4f33'),7); c.restore()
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
def feuille(c,x,y,w,hh,r=0,lig=0):
    c.save(); c.translate(x,y); c.rotate(r); rr(c,-w/2+10,-hh/2+12,w,hh,12); fs(c,(.05,.04,.2,.25),0); rr(c,-w/2,-hh/2,w,hh,12); fs(c,(1,1,1),8)
    c.rectangle(-w/2+4,-hh/2+hh*.0+22,w-8,3); fs(c,h('ffb3bd'),0)
    for i in range(lig): c.rectangle(-w/2+22,-hh/2+60+i*(hh-80)/lig,w-44,5); fs(c,h('bcd3f5'),0)
def fin(c): c.restore()
def corrige(c,x,y,s,r=pi):  # LE corrigé : à l'envers jusqu'à la révélation
    feuille(c,x,y,230*s,290*s,r); c.scale(s,s); rr(c,-104,-134,208,58,8); fs(c,h('3fae5a'),0); txt(c,'CORRIGÉ',0,-90,42,(1,1,1),0); txt(c,'6',0,96,190,h('2a57c9'),0); c.restore()
    ell(c,x,y-126*s,13*s,13*s); fs(c,h('ffd24d'),5)
ABC=[True]
def classe(c,t,cor=850,r=pi,s=1.0,eq=True):
    grad(c,-700,930,h('8fd0ff'),h('c9ecff'),-700,2600)
    for i in range(-5,14): ell(c,i*150+60,210+90*(i%2),13,13); fs(c,(1,1,1,.5),0)
    c.rectangle(-700,900,2600,330); fs(c,h('5b7be0'),7); c.set_source_rgba(1,1,1,.16); c.set_line_width(6)
    for i in range(-7,18): c.move_to(i*110,905); c.line_to(i*110,1225)
    c.stroke()
    for i,(q,col) in enumerate(zip('ABCDEFGHIJ' if ABC[0] else '',['ff6f7d','ffb03a','3fae5a','2a57c9','a259e6']*2)): x=-35+i*128; rr(c,x-38,352,76,76,12); fs(c,(1,1,1),5); txt(c,q,x,408,52,h(col),0)
    rr(c,150,462,560,372,14); fs(c,h('1f5a4a'),20,h('9a6236')); rr(c,150,462,560,372,14); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    ell(c,300,760,120,30); fs(c,(1,1,1,.07),0); ell(c,560,520,130,30); fs(c,(1,1,1,.07),0)
    if eq: txt(c,'5 + 1 = ?',430,600,108,(1,1,1),0)
    rr(c,210,836,440,20,6); fs(c,h('9a6236'),6); [(rr(c,250+k*70,824,46,13,5),fs(c,q,4)) for k,q in enumerate(((1,1,1),h('ffe066'),h('ff9fb0')))]
    rr(c,-60,470,150,330,12); fs(c,h('9a6236'),7); c.rectangle(-46,484,122,300); fs(c,h('fff3c0'),0); c.rectangle(10,484,9,300); fs(c,h('9a6236'),0); c.rectangle(-46,630,122,9); fs(c,h('9a6236'),0)
    poly(c,[(-46,484),(76,484),(420,1700),(40,1700)]); c.set_source_rgba(1,1,.8,.14); c.fill()
    for x,w,col in((960,60,'ff6f7d'),(1022,40,'ffb03a'),(1064,52,'3fae5a'),(1118,44,'a259e6')): rr(c,x,760,w,140,6); fs(c,h(col),6)
    c.rectangle(930,900,400,18); fs(c,h('9a6236'),6)
    c.rectangle(-700,1226,2600,1700); fs(c,h('e8b87c'),0); c.set_source_rgba(.45,.22,.08,.35); c.set_line_width(6)
    for i in range(-14,26): c.move_to(540+(i*110-540)*.9,1230); c.line_to(540+(i*110-540)*2.6,2300)
    for y in(1300,1420,1600,1850): c.move_to(-700,y); c.line_to(1900,y)
    c.stroke(); c.rectangle(-700,1220,2600,16); fs(c,h('f4e3c5'),6)
    corrige(c,cor,630,s,r)
def bureau(c,t):
    rr(c,-600,1635,2400,66,18); fs(c,h('ffcf8a'),9); c.rectangle(-600,1698,2400,900); fs(c,h('d98d4a'),8)
    for x in(150,700): rr(c,x-60,1760,420,120,16); fs(c,h('b96f35'),7)
    for k,(x,col) in enumerate(((140,'ff6f7d'),(165,'3fae5a'),(192,'2a57c9'))): c.save(); c.translate(x,1560); c.rotate(.12*(k-1)); rr(c,-10,-30,20,80,4); fs(c,h(col),5); poly(c,[(-10,-30),(10,-30),(0,-56)]); fs(c,h('ffe0b0'),5); c.restore()
    rr(c,112,1560,108,84,12); fs(c,h('a259e6'),7)
    ell(c,930,1592,50,46); fs(c,h('ff4f4f'),8); c.move_to(930,1548); c.line_to(938,1518); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); ell(c,914,1576,10,8); fs(c,(1,1,1,.8),0)
    c.save(); c.translate(560,1645); rr(c,-150,-26,300,26,6); fs(c,h('ff6f7d'),7); rr(c,-135,-50,280,26,6); fs(c,h('5cc8ff'),7); c.restore()
def note(c,x,y,s,n,r,col=ROUGE,cadre=True):
    """tampon rouge"""
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
    if cadre: rr(c,-235,-130,470,235,36); c.set_source_rgb(*col); c.set_line_width(22); c.stroke()
    z=140 if len(n)>4 else 185; txt(c,n,0,58*z/185,z,col,0); c.restore()
def copie(c,x,y,s,r,n,col=ROUGE,rep=None):
    feuille(c,x,y,300*s,380*s,r,6); c.scale(s,s)
    if rep: txt(c,rep,0,112,130,h('2a57c9'),0); note(c,0,-85,.5,n,-.12,col)
    else: note(c,0,0,.56,n,-.2,col)
    c.restore()
def confetti(c,t,v,n=46):
    for i in range(n):
        x=(i*211)%1080; y=((i*137)%900-900)+v*(620+(i*53)%420); c.save(); c.translate(x+40*sin(t*5+i),y); c.rotate(t*5+i); c.scale(1,cos(t*8+i)); rr(c,-15,-9,30,18,3); c.set_source_rgb(*h(('ff5f6d','ffd24d','5cc8ff','a259e6','58d18a')[i%5])); c.fill(); c.restore()
def papiers(c,t,v,n=9,k=1.0):
    for i in range(n): copie(c,(i*263+80)%1080+60*sin(t*3+i),(-300+((i*331)%900))+v*900*k,.42,.7*sin(t*4+i*2),'0')
def eclair(c,x,y,r0,r1,n,col,rot):
    c.new_path()
    for k in range(n*2): q=r0 if k%2 else r1; a=k*pi/n+rot; c.line_to(x+q*cos(a),y+q*sin(a))
    c.close_path(); fs(c,h(col),12)
def chrono(c,t):
    r=DR-t
    if t<GO or r<-.02: return
    p=back((t-GO)/.25); k=1+.10*max(0,1-(1-r%1)*5) if r<6 else 1; hot=r<6
    c.save(); c.translate(540,185); c.scale(p*k,p*k)
    if hot: c.rotate(.05*sin(t*50)*(r<4))
    for q in(-1,1): ell(c,q*120-20*0,-62,34,26); fs(c,h('ffd24d'),8)
    rr(c,-190,-62,380,132,44); fs(c,h('ff2f45' if hot else '14184a'),12); txt(c,'0:%02d'%math.ceil(max(r,0)),0,44,112,(1,1,1),0); c.restore()
def cri(c,x,y,t):
    for i in range(3): q=(t*2.2+i/3)%1; c.new_path(); c.arc(x,y,130+240*q,0,2*pi); c.set_source_rgba(1,1,1,.55*(1-q)); c.set_line_width(12); c.stroke()
def frame(c,t,kind,name):
    a,b=S[name]; u=(t-a)/(b-a); v=t-a; d=b-a; c.save(); post=[]; ABC[0]=name in('slam2','oups')
    if name=='slam1':
        q=ez(v/.13); k=1+.75*(1-q); sh=max(0,1-abs(v-.13)*2.6) if v>.1 else 0
        g_=v>d*.52; zoom(c,(1.42 if g_ else 1.0)+.07*u+.05*sh,540,1010 if g_ else 900); c.translate(26*sin(t*95)*sh,20*sin(t*83)*sh); classe(c,t,975,pi,.8); lignes(c,t,'ff2f45',.75,540,640); So(c,540,1440,2.0,t,scared=1)
        feuille(c,540,520,840,560,-.05+.015*sin(t*22),7); note(c,0,20,1.25*k,'0/20',-.13); c.restore()
        if v>.1:
            for i in range(12): A=i*.52; z=cl((v-.1)/.35); ell(c,540+(360+260*z)*cos(A),530+(210+230*z)*sin(A),20*(1-z)+3,20*(1-z)+3); fs(c,ROUGE,0)
        bureau(c,t)
        for q_ in(-1,1): z=(v*2+(q_>0)*.5)%1; ell(c,540+q_*(150+60*z),1060+200*z,16,24); fs(c,(.55,.85,1,1-z),4)
    elif name=='slam2':
        sh=max(0,1-v*3); g_=v>d*.5; zoom(c,(1.42 if g_ else 1.08)+.10*sh+.06*u,(590 if g_ else 560),1010 if g_ else 960); c.translate(18*sin(t*90)*sh,0); classe(c,t,915); lignes(c,t,'7a4fe0',.6,560,900)
        M(c,610,1430,1.75,t,(-.6,-.7),False,'up'); copie(c,250,900+12*sin(t*20),1.15,-.16+.04*sin(t*17),'0/20',rep='6'); bureau(c,t)
        for q_ in(-1,1):
            for i in range(3): z=(v*1.7+i/3)%1; ell(c,610+q_*(120+110*z),940+260*z*z-60*z,17,24); fs(c,(.55,.85,1,1-z),4)
    elif name=='verdict':
        k=d*.66
        if v<k:
            zoom(c,1.03+.08*u,540,960); classe(c,t,885); papiers(c,t,v,8,1.0); Ho(c,470,1420,2.0,t,(.2,.4),-.35+.3*sin(t*13),1); bureau(c,t); post.append(lambda:badge(c,'TOUS ZÉRO !',190,104,rot=-.03,p=back(v/.18)))
        else:
            w=v-k; zoom(c,1.0+.32*ez(w/.2),540,980); classe(c,t,850); voile(c,.62); c.save(); poly(c,[(430,-600),(650,-600),(860,1470),(220,1470)]); c.set_source_rgba(1,.97,.7,.38); c.fill(); c.restore(); glow(c,540,1150,480,(1,.95,.6),.4); B(c,540,1420,1.6,t,'oh',('down','head'),(.8*sin(t*8),0),hat=False)
            txt(c,'?',745,790-20*abs(sin(t*9)),190,h('ffe066'),22); bureau(c,t)
    elif name=='genie':
        p=back(v/.22); zoom(c,1.05+.09*u,540,960); classe(c,t,905); lignes(c,t,'ffe066',.8,540,900); B(c,470,1420-60*abs(sin(t*9)),1.75,t,'happy',('hip','up'),hat=False)
        j=60*abs(sin(t*9)); poly(c,[(395,760-j),(385,655-j),(432,700-j),(470,630-j),(508,700-j),(555,655-j),(545,760-j)]); fs(c,YL,9)
        copie(c,800,690-j,1.05*p,.12+.05*sin(t*11),'20/20',h('2fae55'),'9'); bureau(c,t); post.append(lambda:confetti(c,t,v+.4)); post.append(lambda:badge(c,'20/20 !',190,110,'2fae55',p=p))
    elif name=='triche':
        g_=v>d*.55; zoom(c,(1.55 if g_ else 1.02)+.07*u,540,1080 if g_ else 960); c.translate(8*sin(t*60),0); classe(c,t,850); B(c,540,1390,1.25,t,'oh',('head','head'),(.8*sin(t*12),0),hat=False)
        So(c,190,1450,1.45,t); M(c,900,1450,1.35,t,(-.9,-.1),False,'up')
        for i in range(12):
            q=(v*1.5+i*.137)%1; s_=1 if i%2 else -1; x=540+s_*560*(1-q); y=1100-360*sin(pi*q)+((i*61)%160); c.save(); c.translate(x,y); c.rotate(t*9+i); poly(c,[(38*(1 if k%2 else .74)*cos(k*pi/5),38*(1 if k%2 else .74)*sin(k*pi/5)) for k in range(10)]); fs(c,(1,1,1),6); c.restore()
        bureau(c,t); post.append(lambda:badge(c,'TRICHEUR !',190,112,rot=.03,p=back(v/.16)))
    elif name=='menace':
        zoom(c,1.12+.16*u,540,930); classe(c,t,905); voile(c,.18); Ho(c,500,1430,2.2,t,(0,.3),-.55+.25*sin(t*15),1); bureau(c,t); post.append(lambda:chrono(c,t))
    elif name=='anti':
        k=ez(v/.3); zoom(c,1.03+.08*u,560,960); classe(c,t,850); B(c,250,1420,1.45,t,'oh',('up','up'),(.9,-.2),hat=False); M(c,770,1430,1.5,t,(-.8,-.4),False,'up')
        feuille(c,560,1010-150*k,260,330,.1*sin(t*13),0); [ (c.rectangle(-95,-110+i*44,190-40*(i%2),14),fs(c,INK,0)) for i in range(5)]; c.restore(); bureau(c,t); post.append(lambda:chrono(c,t))
    elif name=='liste':
        zoom(c,1.1+.06*u,540,960); classe(c,t,905); B(c,330,1430,1.6,t,'sad',('hip','point'),(.8,-.2),hat=False); feuille(c,775,985,440,600,.05+.012*sin(t*8),0); txt(c,'COURSES',0,-205,72,ROUGE,0)
        for i,q in enumerate(('piles','piles','piles','chapeau')): p=back((v-.15-i*.16)/.15); p>0 and txt(c,'- '+q,-170,-100+i*98,66*p,h('2a57c9'),0,'l')
        c.restore(); bureau(c,t); post.append(lambda:chrono(c,t))
    elif name=='facile':
        k=v>d*.62; zoom(c,(1.3 if k else 1.02)+.06*u,440 if k else 540,840 if k else 940); classe(c,t,850,eq=False)
        txt(c,'5 + 1 =',360,600,108,(1,1,1),0); p=back((v-d*.62)/.18); p>0 and txt(c,'9',625,612,170*p,h('ffe066'),0)
        B(c,360 if not k else 300,1420,1.45,t,'happy' if k else 'det',('hip','up'),(.4,-.8),hat=False); bureau(c,t); post.append(lambda:chrono(c,t))
    elif name=='six':
        zoom(c,1.0+.05*u,540,960); classe(c,t,850); g=v>d*.35
        So(c,270,1430,1.5,t,scared=1); M(c,800,1430,1.35,t,(-.5,-.7),False,'down')
        copie(c,250,850+10*sin(t*15),.98*back(v/.2),-.08,'0/20',rep='6'); 
        if g: copie(c,650,820-10*sin(t*15),.98*back((v-d*.35)/.2),.07,'0/20',rep='6')
        bureau(c,t); post.append(lambda:chrono(c,t))
    elif name=='indice':
        L0,L1=lines['b4']; m=L0+(L1-L0)*.45; k=(t-m)/((L1-m)/3); zoom(c,.98+.16*u,560,900); classe(c,t,850); voile(c,.2)
        Ho(c,170,1410,1.15,t,(.5,-.1)); So(c,430,1425,1.1,t,scared=1); M(c,770,1410,1.15,t,(.1,-.8),False,'down',1.0); bureau(c,t)
        if k>=0:
            n=3-min(2,int(k)); w=k%1; post.append(lambda:txt(c,str(n),440,790,330*(1.35-.35*ez(w*4)),h('ffe066'),30))
        else: post.append(lambda:txt(c,'OÙ EST L\'ERREUR ?',420,770,56*back(v/.2),h('ffe066'),12))
        post.append(lambda:chrono(c,t))
    elif name=='envers':
        z=ez(v/.35); r=pi*(1-ez((v-d*.5)/.38)); zoom(c,1+.25*z,540,900); classe(c,t,1500); c.save(); c.translate(540,760); c.rotate(t*.5)
        for i in range(14): c.rotate(pi/7); poly(c,[(0,0),(2600,-240),(2600,240)]); c.set_source_rgba(1,.95,.5,.4); c.fill()
        c.restore(); glow(c,540,760,620,(1,1,.8),.8); corrige(c,570,770,1.95,r); B(c,215,1420,1.15,t,'happy',('hip','up'),(.8,-.6),hat=False); bureau(c,t)
        if d*.5<v<d*.5+.38:
            for q_ in(0,pi): c.new_path(); c.arc(570,770,400,t*14+q_,t*14+q_+1.5); c.set_source_rgba(1,1,1,.85); c.set_line_width(20); c.stroke()
        if v<.45: post.append(lambda:txt(c,'DRIIING !',540,330,170*back(v/.12),h('ffe066'),28))
    elif name=='oups':
        zoom(c,1.15+.3*ez(u),520,930); classe(c,t,880,0); Ho(c,500,1430,2.15,t,(.0,-.1) if v<.45 else (-.8,.5)); z=(v*.9)%1; ell(c,700,770+190*z,20,30); fs(c,(.55,.85,1,1-z*.6),5); bureau(c,t)
    elif name=='vingt':
        zoom(c,1.02+.08*u,540,960); classe(c,t,540,0,eq=False); lignes(c,t,'58d18a',.55); j=lambda k:90*abs(sin(t*10+k)); So(c,240,1430-j(0),1.5,t); M(c,790,1430-j(1),1.4,t,(0,-.6),False,'up')
        copie(c,250,770-j(0),.8,-.1,'20/20',h('2fae55'),'6'); copie(c,840,730-j(1),.8,.12,'20/20',h('2fae55'),'6'); bureau(c,t); post.append(lambda:confetti(c,t,v+.3,60)); post.append(lambda:badge(c,'20 POUR TOUS !',190,92,'2fae55',p=back(v/.18)))
    elif name=='moi':
        k=v>d*.5; zoom(c,(1.35 if k else 1.08)+.06*u,540,1010 if k else 960); classe(c,t,1400,0,eq=False); B(c,620,1420-(0 if k else 40*abs(sin(t*10))),1.6,t,'oh' if k else 'happy',('up','up') if not k else ('down','head'),(.7,-.3) if k else (0,0),hat=False)
        copie(c,285,960,.85,-.14,'20/20',h('2fae55'),'9'); bureau(c,t)
        def g():  # invitation discrète
            p=ez(v/.3); c.save(); c.translate(540,215-90*(1-p)); c.push_group(); rr(c,-395,-52,790,104,52); fs(c,(1,1,1),7); ell(c,-338,0,34,34); fs(c,ROUGE,5); poly(c,[(-349,-17),(-349,17),(-320,0)]); fs(c,(1,1,1),0); txt(c,'Demain : le bus sans chauffeur',-286,17,41,INK,0,'l'); c.pop_group_to_source(); c.paint_with_alpha(p); c.restore()
        post.append(g)
    elif name=='zero':
        zoom(c,1.12+.12*u,520,940); classe(c,t,890,0); k=ez((v-.1)/.3); Ho(c,470,1430,2.0,t,(.5,.2),-.75*k-.05,1)
        x=780; y=800-90*k; c.save(); c.translate(x,y); c.rotate(.12*sin(t*9)); rr(c,-26,-150,52,120,24); fs(c,h('b96f35'),8); rr(c,-90,-45,180,56,14); fs(c,h('9a6236'),8); rr(c,-104,8,208,30,8); fs(c,ROUGE,7); c.restore(); bureau(c,t)
        def g():
            c.save(); c.translate(540,215); rr(c,-250,-46,500,92,46); fs(c,(1,1,1),7); ell(c,-200,0,30,30); fs(c,ROUGE,5); poly(c,[(-210,-15),(-210,15),(-184,0)]); fs(c,(1,1,1),0); txt(c,'Abonne-toi ?',-150,17,48,INK,0,'l'); c.restore()
        post.append(g)
    else:
        q=ez(v/d); classe(c,t,975,0,.8); B(c,540,1420,1.6,t,'sad',('head','head'),(0,-.9),hat=False); feuille(c,540,540,840*(.85+.15*q),560*(.85+.15*q),-.05,7); c.restore(); bureau(c,t)
        s_=.4+2.6*q*q; c.save(); c.translate(540,-250+790*q); c.scale(s_,s_); rr(c,-40,-330,80,240,34); fs(c,h('b96f35'),7); rr(c,-190,-110,380,90,20); fs(c,h('9a6236'),7); rr(c,-215,-26,430,60,12); fs(c,ROUGE,7); c.restore()
    c.restore(); [f() for f in post]; caps(c,t)
    if name in('slam1','slam2') and .10<=v<.17: c.set_source_rgba(1,1,1,.45); c.paint()
    if name in('triche','anti','envers','vingt') and v<.07: c.set_source_rgba(1,1,1,.55*(1-v/.07)); c.paint()
if __name__=='__main__': main(frame)
