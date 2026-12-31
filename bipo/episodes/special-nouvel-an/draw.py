import sys; sys.path.append('../..')
from moteur import *
ST=X['stop']; POP=X['pop']; MI=X['minuit']; ROUGE=h('ff2f45'); OR=h('ffc93c')
MOIS=(('JANVIER','bfe6ff','5aa2e8'),('AVRIL','ffd3e6','6fce7a'),('JUILLET','ffe27a','ff9a3c'),('OCTOBRE','ffb070','a4532c'))
def vol(c,x,w,f):
    """personnage avec volume : reflet à gauche, ombre à droite"""
    c.push_group(); f(); g=C.LinearGradient(x-w,0,x+w,0)
    for p,a in((0,(1,.9,.6,.12)),(.3,(1,1,.9,0)),(.6,(.1,.05,.3,0)),(1,(.1,.05,.3,.38))): g.add_color_stop_rgba(p,*a)
    c.set_operator(C.OPERATOR_ATOP); c.set_source(g); c.paint(); c.set_operator(C.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
def cone(c,x,y,s,col,r=0):
    """chapeau de fête, base en (x,y)"""
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); poly(c,[(-52,0),(52,0),(0,-135)]); c.set_line_join(1); fs(c,h(col),7)
    for a,b in((-18,-22),(20,-30),(0,-62),(2,-92)): ell(c,a,b,8,8); fs(c,(1,1,1),0)
    for k in range(-2,3): ell(c,k*24,2,15,13); fs(c,h('fff3c0'),5)
    spark(c,0,-142,34,1,h('ffe45c')); c.restore()
def B(c,x,y,s,t,mood,arm,look=(0,0),lean=0,chap='5cc8ff',**k):
    def f():
        bipo(c,x,y,s,t,mood,arm,look=look,lean=lean,hat=False,**k)
        if chap: c.save(); c.translate(x,y); c.rotate(lean); cone(c,18*s,-366*s,1.0*s,chap,.06); c.restore()
    vol(c,x,150*s,f)
def M(c,x,y,s,t,look=(0,0),leaf=False,arm='up'): vol(c,x,210*s,lambda:(monstre(c,x,y,s,t,look,leaf,arm),cone(c,x,y-392*s,1.0*s,'ff6f7d')))
def Ho(c,x,y,s,t,look=(0,0)): vol(c,x,140*s,lambda:(hibou(c,x,y,s,t,look),cone(c,x,y-392*s,.95*s,'a259e6')))
def So(c,x,y,s,t,**k): vol(c,x,150*s,lambda:(cone(c,x,y-272*s,.95*s,'58d18a'),souris(c,x,y,s,t,**k)))
def voile(c,k): c.save(); c.identity_matrix(); c.set_source_rgba(.05,.03,.2,k); c.paint(); c.restore()
def lignes(c,t,col,al,x=540,y=820,r=560):
    for i in range(26):
        A=i*2*pi/26+.04*sin(int(t*15)*9+i); w=.045+.03*(i%3); poly(c,[(x+r*cos(A),y+r*sin(A)),(x+1900*cos(A-w),y+1900*sin(A-w)),(x+1900*cos(A+w),y+1900*sin(A+w))]); c.set_source_rgba(*h(col),al); c.fill()
def confetti(c,t,v,n=60):
    for i in range(n):
        x=(i*211)%1080; y=((i*137)%900-900)+v*(620+(i*53)%420); c.save(); c.translate(x+40*sin(t*5+i),y); c.rotate(t*5+i); c.scale(1,cos(t*8+i)); rr(c,-15,-9,30,18,3); c.set_source_rgb(*h(('ff5f6d','ffd24d','5cc8ff','a259e6','58d18a')[i%5])); c.fill(); c.restore()
def feu(c,x,y,R,k,col):
    """feu d'artifice, k 0..1"""
    if not 0<k<1: return
    q=1-(1-k)**3; glow(c,x,y,R*1.3,h(col),.5*(1-k))
    c.set_line_cap(1)
    for i in range(18):
        a=i*pi/9; r1=R*q*(1 if i%2 else .72); r0=r1*max(0,k*1.25-.25); yy=90*k*k
        c.move_to(x+r0*cos(a),y+r0*sin(a)+yy); c.line_to(x+r1*cos(a),y+r1*sin(a)+yy); c.set_source_rgba(*h(col),1-k*k); c.set_line_width(13*(1-k)+3); c.stroke(); ell(c,x+r1*cos(a),y+r1*sin(a)+yy,9*(1-k)+3,9*(1-k)+3); fs(c,(1,1,1,1-k*k),0)
def feux(c,t):
    for i,(x,y,R,col) in enumerate(((190,330,300,'ff6f9d'),(880,260,330,'ffe066'),(540,180,280,'7fe3f7'),(100,760,240,'58d18a'),(980,700,260,'c58bff'))): feu(c,x,y,R,((t*.85+i*.23)%1),col)
def neige(c,t,n=45):
    for i in range(n): y=(i*197+t*(120+i%5*30))%1960-20; ell(c,(i*263+30*sin(t+i))%1080,y,4+i%4*2,4+i%4*2); fs(c,(1,1,1,.75),0)
def gruyere(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); poly(c,[(-75,40),(75,40),(75,-8),(-60,-46)]); c.set_line_join(1); fs(c,h('ffb81f'),9); poly(c,[(-75,40),(75,40),(75,-2),(-75,10)]); fs(c,h('ffdf5e'),7)
    for a,b,q in((-38,24,11),(18,16,13),(52,28,7),(-6,34,6)): ell(c,a,b,q,q*.9); fs(c,h('dd8f16'),4)
    c.restore()
def aig(c,a,l,w,col,q=.16):
    c.save(); c.rotate(a); poly(c,[(-w,l*q),(-w*.8,-l*.8),(0,-l),(w*.8,-l*.8),(w,l*q)]); c.set_line_join(1); fs(c,col,.022); c.restore()
def angsec(t):
    """grande aiguille rouge (radians, 0 = midi)"""
    a0,b0=lines['s1']; d=(b0-a0)/3
    if t<ST:
        k=max(0,(t-a0)/d); n=int(k); f=back((k-n)/.35); return (-30+7*min(3,(n-1+f) if k>0 else 0))*pi/180
    if t<POP: return (-9+1.1*sin(t*42)*(1 if (t*1.0)%1<.35 else .15))*pi/180
    if t<MI: return (-9+9*ez((t-POP)/.3))*pi/180
    return 0
def horloge(c,x,y,R,t,a=None,fro=True,halo=True,tour=False,am=None):
    a=angsec(t) if a is None else a
    if halo: glow(c,x,y,R*1.7,(1,.85,.45),.45)
    c.save(); c.translate(x,y); c.scale(R,R)
    ell(c,.03,.05,1.06,1.06); fs(c,(.05,.03,.2,.4),0)
    ell(c,0,0,1.06,1.06); g=C.LinearGradient(-1,-1,1,1); g.add_color_stop_rgb(0,*h('ffd86b')); g.add_color_stop_rgb(1,*h('c9812a')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(.03); c.stroke()
    for i in range(24):
        q=i*pi/12; ell(c,.975*cos(q),.975*sin(q),.036,.036); fs(c,(1,1,.85) if (int(t*4)+i)%2 else h('ff8a5c'),.01)
    ell(c,0,0,.89,.89); g=C.RadialGradient(-.2,-.3,.1,0,0,.9); g.add_color_stop_rgb(0,*h('fffdf2')); g.add_color_stop_rgb(1,*h('f6e2b8')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(.025); c.stroke()
    for i in range(60):
        c.save(); c.rotate(i*pi/30); c.rectangle(-.007,-.86,.014,.05); c.set_source_rgb(*h('7a5a9a')); c.fill(); c.restore()
    for i in range(1,13):
        q=i*pi/6; c.save(); c.translate(.67*sin(q),-.67*cos(q)); c.scale(1/500,1/500); txt(c,str(i),0,30,88 if i!=12 else 104,h('4a2f8a') if i!=12 else ROUGE,0); c.restore()
    if am is None: am=min(a*.3,-.0) if t<MI else 0
    aig(c,am*.35-.02,.45,.038,h('3a2a78')); aig(c,am,.66,.028,h('3a2a78')); aig(c,a,.84,.021,ROUGE,.2); ell(c,0,0,.07,.07); fs(c,OR,.02)
    c.restore()
    if fro: gruyere(c,x+R*.025,y-R*.80,R*.0015,.12)   # l'indice : coincé devant l'aiguille
def place(c,t,cx=540,cy=640,R=0,kw={},feu_=False,ciel=('1a0f4d','7a3f9e')):
    grad(c,-900,1250,h(ciel[0]),h(ciel[1]),-900,2900); stars(c,t)
    if feu_: feux(c,t)
    for i,(x,w,hh,col) in enumerate(((-260,250,560,'5a3a8c'),(-20,230,470,'74418f'),(760,240,500,'6a3b90'),(985,270,600,'553785'),(1240,260,480,'74418f'))):
        y=1270-hh; c.rectangle(x,y,w,hh+60); fs(c,h(col),7); poly(c,[(x-26,y+4),(x+w/2,y-150),(x+w+26,y+4)]); c.set_line_join(1); fs(c,h('f2f6ff'),7)
        for a in range(2):
            for b in range(3): rr(c,x+38+a*(w-130),y+52+b*132,56,76,8); fs(c,h('ffd76a' if (i+a+b)%4 else '3c2a6b'),6); c.rectangle(x+64+a*(w-130),y+52+b*132,5,76); fs(c,INK,0)
    if R:
        tw=R*.92; c.rectangle(cx-tw,cy,tw*2,1400-cy); fs(c,h('8d5a4a'),9)
        for j in range(int((1300-cy)/64)):
            for k in range(-3,4): rr(c,cx+k*tw*.3+(j%2)*tw*.12-22,cy+R+20+j*64,tw*.2,26,5); fs(c,h('a86f57'),0)
        poly(c,[(cx-tw-50,cy-R*.62),(cx,cy-R*2.0),(cx+tw+50,cy-R*.62)]); c.set_line_join(1); fs(c,h('4b3aa8'),9); poly(c,[(cx-tw*.42,cy-R*1.5),(cx,cy-R*2.0),(cx+tw*.42,cy-R*1.5),(cx+tw*.15,cy-R*1.42),(cx-tw*.1,cy-R*1.53)]); fs(c,(1,1,1),7)
    for q in range(3):   # guirlandes
        y0=250+q*30; pts=[(-300+i*70,y0+130*abs(sin((i*70)/330+q))) for i in range(26)]
        if q==1: c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); [(ell(c,a,b+12,13,17),fs(c,h(('ff6f7d','ffe066','5cc8ff','58d18a')[i%4]) if (int(t*3)+i)%3 else h('fffbe0'),4)) for i,(a,b) in enumerate(pts)]
    if R: horloge(c,cx,cy,R,t,**kw)
    c.move_to(-900,1290); c.curve_to(-100,1220,500,1310,1100,1240); c.curve_to(1400,1220,1700,1270,2000,1280); c.line_to(2000,2800); c.line_to(-900,2800); c.close_path(); fs(c,h('cfdcff'),8)
    c.move_to(-900,1420); c.curve_to(100,1370,700,1450,2000,1380); c.line_to(2000,2800); c.line_to(-900,2800); c.close_path(); fs(c,h('b4c5f5'),0)
def avant(c,t):
    """premier plan : muret enneigé, cadeaux, lanterne"""
    rr(c,-600,1640,2400,900,20); fs(c,h('7a4a86'),9)
    for j in range(5):
        for k in range(-3,10): rr(c,k*170+(j%2)*85-40,1716+j*76,150,56,10); fs(c,h('915a9c'),0)
    c.move_to(-600,1690); c.line_to(-600,1610)
    for k in range(-5,16): c.curve_to(k*120+20,1580,k*120+90,1580,k*120+110,1612+8*(k%2))
    c.line_to(1800,1700); 
    for k in range(15,-6,-1): c.curve_to(k*120+90,1730+18*(k%3),k*120+40,1730,k*120,1692)
    c.close_path(); fs(c,(1,1,1),8)
    for x,w,hh,a,b in((70,150,110,'ff5f6d','ffe066'),(205,100,150,'5cc8ff','ffffff'),(905,150,120,'58d18a','ff5f6d')):
        rr(c,x-w/2,1604-hh,w,hh,10); fs(c,h(a),7); c.rectangle(x-13,1606-hh,26,hh-4); fs(c,h(b),0); [(ell(c,x+q*24,1592-hh,26,15),fs(c,h(b),6)) for q in(-1,1)]
def retard(c,t,val=None,y=205):
    """compteur permanent : le retard grandit tant que l'horloge est bloquée"""
    n=t-ST if val is None else val
    if n<.3: return
    p=back((n-.3)/.25) if val is None else 1; k=1+.09*max(0,1-(n%1)*5); c.save(); c.translate(540,y); c.scale(p*k,p*k); rr(c,-265,-70,530,140,46); fs(c,h('ff2f45'),12); txt(c,'RETARD',-235,17,56,(1,1,1),0,'l')
    rr(c,40,-52,205,104,30); fs(c,h('14184a'),0); txt(c,'%d s'%max(0,int(n)),142,28,78,h('ffe066'),0); c.restore()
def etiq(c,s,v,play=True,y=215):
    p=ez(v/.25); c.save(); c.translate(540,y-60*(1-p)); c.push_group(); c.select_font_face('Poppins',0,1); c.set_font_size(42); w=c.text_extents(s)[4]+130; rr(c,-w/2,-50,w,100,50); fs(c,(1,1,1),7); ell(c,-w/2+54,0,31,31); fs(c,ROUGE,5); poly(c,[(-w/2+44,-15),(-w/2+44,15),(-w/2+70,0)]); fs(c,(1,1,1),0); txt(c,s,-w/2+100,15,42,INK,0,'l'); c.pop_group_to_source(); c.paint_with_alpha(p); c.restore()
def annee(c,y,z,on,t):
    """panneau lumineux 2027 : éteint avant minuit, allumé après"""
    c.save(); c.translate(540,y); c.scale(z,z); rr(c,-300,-105,600,190,34); fs(c,h('241552'),12)
    for i in range(18): x=-280+i*33; [(ell(c,x,q,8,8),fs(c,h(('ffe066','ff6f7d','5cc8ff')[(i+int(t*6))%3]) if on else h('4a3a7a'),0)) for q in(-88,68)]
    if on: glow(c,0,-10,420,(1,.85,.3),.55)
    txt(c,'2027',0,52,190,h('ffe066') if on else h('8f7fc4'),14); c.restore()
def cle(c,x,y,s,r):
    """fausse piste : la clé à molette de Bipo"""
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-17,-20,34,190,14); fs(c,h('9fb0d8'),7); c.new_path(); c.arc(0,-58,56,-.95,pi+.95); c.line_to(-20,-62); c.line_to(20,-62); c.close_path(); c.set_line_join(1); fs(c,h('c4d2f2'),7); c.restore()
def frame(c,t,kind,name):
    a,b=S[name]; u=(t-a)/(b-a); v=t-a; d=b-a; c.save(); post=[]
    if name=='compte':
        a0,b0=lines['s1']; k=(t-a0)/((b0-a0)/3); n=max(0,min(2,int(k))); w=k-n; z=(1.0,1.07,1.14)[n]+.03*w; zoom(c,z+.04*max(0,1-w*4),540,240,540,250); place(c,t,540,690,455); c.restore(); c.save()
        So(c,205,1500,1.15,t,bond=.6); M(c,860,1500,1.02,t,(-.3,-.9),False,'up'); B(c,530,1540,.95,t,'happy',('up','up'),(0,-1)); avant(c,t)
        post.append(lambda:(txt(c,str(3-n),540,985,440*(1.25-.25*ez(w*5)),h('ffe066') if n<2 else ROUGE,40),annee(c,122,.62,False,t)))
    elif name=='clang':
        sh=max(0,1-v*2.4); zoom(c,1.62-.12*ez(u),560,470,540,760); c.translate(30*sin(t*95)*sh,24*sin(t*83)*sh); place(c,t,540,690,455)
        for i in range(10): A=i*.63; z=cl(v/.4); spark(c,530+(60+330*z)*cos(A),335+(60+330*z)*sin(A),60*(1-z)+2)
        c.restore(); c.save(); post.append(lambda:v<.6 and txt(c,'CLANG !',540,1300,190*back(v/.12),(1,1,1),30))
    elif name=='unun':
        zoom(c,1.05+.09*u,560,1000); place(c,t,250,560,235); M(c,610,1480,1.75,t,(-.8,-.8),False,'up'); avant(c,t); q=int(v/.45); txt(c,'?',900,640-20*abs(sin(t*9)),210,h('ffe066'),24)
    elif name=='casse':
        zoom(c,1.03+.09*u,540,950); place(c,t,800,600,235); lignes(c,t,'ff2f45',.45,440,1000); Ho(c,400,1500,1.9,t,(.7,-.4)); avant(c,t); post.append(lambda:badge(c,'MINUIT EST CASSÉ !',400,84,rot=-.03,p=back(v/.18)))
    elif name=='accuse':
        g_=v>d*.5; zoom(c,(1.45 if g_ else 1.0)+.07*u,540,1150 if g_ else 960); place(c,t,540,560,240); voile(c,.55); poly(c,[(440,-600),(640,-600),(860,1540),(220,1540)]); c.set_source_rgba(1,.97,.7,.38); c.fill(); B(c,540,1480,1.3,t,'oh',('down','up'),(.8*sin(t*10),0)); cle(c,700,1070,.95,.25)
        So(c,170,1520,1.15,t); M(c,930,1530,1.0,t,(-.9,-.1),False,'up'); avant(c,t); post.append(lambda:badge(c,'COUPABLE ?',400,100,rot=.03,p=back(v/.16)))
    elif name=='moi':
        zoom(c,1.18+.12*u,540,1010); place(c,t,220,540,215); B(c,560,1500,1.8,t,'oh' if v<d*.4 else 'sad',('head','up'),(-.7*(1 if v<d*.5 else -1),0)); cle(c,775+8*sin(t*25),930,1.15,.25+.08*sin(t*25)); avant(c,t); z=(t*1.6)%1; ell(c,370,780+170*z,18,27); fs(c,(.55,.85,1,1-z),5)
    elif name=='sans':
        g_=v>d*.5; zoom(c,(1.1 if g_ else 1.0)+.04*u,560 if g_ else 540,1000); place(c,t,800,500,200); Ho(c,310,1500,1.7,t,(.8,.1)); c.save(); c.translate(760,1080+14*sin(t*7)); c.rotate(.05*sin(t*7)); rr(c,-205,-235,410,470,26); fs(c,(1,1,1),10); rr(c,-205,-235,410,125,26); fs(c,ROUGE,9); txt(c,'DÉC.',0,-143,84,(1,1,1),0); txt(c,'31',0,130,250,INK,0); c.restore()
        c.save(); p=back((v-d*.5)/.18); c.translate(760,1080); c.rotate(-.2); c.scale(max(p,.01),max(p,.01)); g_ and (rr(c,-215,-58,430,116,18),c.set_source_rgba(1,1,1,.93),c.fill_preserve(),c.set_source_rgb(*ROUGE),c.set_line_width(14),c.stroke(),txt(c,'BLOQUÉ',0,33,94,ROUGE,0)); c.restore(); avant(c,t)
    elif name=='salade':
        zoom(c,1.14+.12*u,540,960); place(c,t,830,500,190); M(c,470,1500,1.75,t,(.7,-.8),True,'up'); avant(c,t)
        for q_ in(-1,1):
            for i in range(3): z=(v*1.7+i/3)%1; ell(c,470+q_*(120+110*z),1010+260*z*z-60*z,17,24); fs(c,(.55,.85,1,1-z),4)
    elif name=='pousse':
        f=sin(t*30)*6; g_=v>d*.45; zoom(c,(1.35 if g_ else 1.0)+.05*u,520,640 if g_ else 850); c.translate(f*.5,0); place(c,t,540,690,455,dict(a=(-9+1.3*sin(t*30))*pi/180)); B(c,362+f,1085,1.3,t,'det',('hip','point'),(.8,-.6),lean=.1+.02*f/6)
        c.set_line_cap(1); 
        for i in range(5): A=-2.6+i*.42; c.move_to(330+190*cos(A),640+190*sin(A)); c.line_to(330+(235+20*sin(t*20))*cos(A),640+(235+20*sin(t*20))*sin(A)); c.set_source_rgb(1,1,1); c.set_line_width(12); c.stroke()
        avant(c,t)
    elif name=='indice':
        zoom(c,.98+.22*ez(u),540,690+30*(1-u),540,760); place(c,t,540,740,430); c.restore(); c.save(); So(c,180,1530,1.05,t,scared=1); M(c,900,1520,.95,t,(-.3,-.9),False,'down'); B(c,540,1550,.95,t,'ok',('hip','up'),(0,-1)); avant(c,t)
        L1=lines['b3'][1]; k=(t-L1)/((b-L1)/3); n=3-min(2,int(max(k,0))); w=k%1
        if k>=0: post.append(lambda:txt(c,str(n),930,560,210*(1.35-.35*ez(w*4)),h('ffe066'),28))
    elif name=='gruyere':
        z=ez(v/.35); zoom(c,1.1+2.3*z,540+10*z,690-335*z,540,760-40*z); place(c,t,540,690,455); c.restore(); c.save()
        c.new_path(); c.arc(550,770,300+14*sin(t*12),0,2*pi); c.set_source_rgba(*ROUGE,z); c.set_line_width(20); c.stroke(); B(c,190,1680,1.15,t,'happy',('hip','up'),(.8,-.8)); 
    elif name=='gouter':
        zoom(c,1.12+.28*ez(u),540,1010); place(c,t,200,520,200); So(c,540,1500,1.95,t,scared=1); z=(v*.9)%1; ell(c,790,930+190*z,20,30); fs(c,(.55,.85,1,1-z*.6),5); avant(c,t)
    elif name=='pop':
        w=t-POP; zoom(c,1.5 if w<0 else 1.5-.45*ez(w/.3),540,520 if w<0 else 640,540,760); c.translate(5*sin(t*70)*(w<0),0); place(c,t,540,690,455,dict(fro=w<0))
        if w<0: B(c,760+16*sin(t*26),760,1.15,t,'det',('head','point'),(-.9,-.6),lean=.1)
        c.restore(); c.save()
        if w>=0:
            q=w/.4; gruyere(c,540+260*q,560-700*q+900*q*q,.75+1.8*q,q*7); glow(c,540,420,500,(1,1,.8),.8*(1-cl(q))); post.append(lambda:txt(c,'POP !',540,1230,230*back(w/.1),h('ffe066'),32))
    elif name=='fete':
        j=lambda k:80*abs(sin(t*10+k)); g_=v>d*.5; zoom(c,(1.18 if g_ else 1.0)+.06*u,540,1050); place(c,t,540,560,250,dict(fro=False),True); So(c,185,1510-j(0),1.3,t,bond=.9); M(c,860,1510-j(1),1.25,t,(0,-.6),True,'up'); B(c,520,1540-j(2),1.35,t,'happy',('up','up'),chap='ffd24d'); avant(c,t)
        post.append(lambda:confetti(c,t,v+.4,70)); post.append(lambda:annee(c,330,1.65*back(v/.2),True,t))
    elif name=='attention':
        w=v+.2; zoom(c,1.05+.1*u,540,960); c.translate(9*sin(t*60)*u,0); place(c,t,740,620,300,dict(fro=False,a=w*w*14,am=w*w*4)); lignes(c,t,'7fe3f7',.35,740,620,400); Ho(c,320,1500,1.75,t,(.8,-.6)); avant(c,t)
    elif name=='mois':
        i=min(3,int(u*4)); w=u*4-i; n,c1,c2=MOIS[i]; grad(c,0,1920,h(c1),h(c2)); lignes(c,t,'ffffff',.35,540,760,430)
        if i==0: neige(c,t*6,60)
        elif i==2: [ (c.save(),c.translate(540,760),c.rotate(k*pi/8+t),poly(c,[(-60,-640),(60,-640),(0,-820)]),fs(c,h('fff3a0'),8),c.restore()) for k in range(16)]
        else:
            for k in range(34):
                y=(k*197+t*900)%2000-40; X_=(k*263+60*sin(t*6+k))%1080; c.save(); c.translate(X_,y); c.rotate(t*6+k); ell(c,0,0,26,14); fs(c,h('ff7fae' if i==1 else ('ff7a2f','d94a2a','ffc13c')[k%3]),5); c.restore()
        horloge(c,540,720,400,t,a=t*38,fro=False,halo=False,am=t*13)
        rot=4*sin(t*20)*.02; B(c,540+20*sin(t*30),1640,1.15,t,'oh',('up','up'),(sin(t*25),cos(t*25)),lean=rot); post.append(lambda:badge(c,n+' 2027',280,112,'ff2f45',rot=-.04+.03*i,p=.6+.4*back(w/.3)))
    elif name=='noel':
        zoom(c,1.06+.1*u,540,1010); place(c,t,200,500,190,dict(fro=False,a=t*30,am=t*10))
        for k in range(4): W_=290-50*k; y=1430-k*170; poly(c,[(800-W_,y),(800+W_,y),(800,y-300)]); c.set_line_join(1); fs(c,h('2f9e5f' if k%2 else '3db573'),9)
        for k in range(14): y=1400-k*52; X_=800+(200-k*13)*sin(k*2.3); ell(c,X_,y,20,20); fs(c,h(('ff5f6d','ffe066','5cc8ff')[k%3]) if (int(t*5)+k)%4 else (1,1,1),5)
        spark(c,800,610,95,1,h('ffe45c')); B(c,360,1500,1.6,t,'oh',('head','head'),(.8,-.3),chap=None)
        c.save(); c.translate(360,1500-352*1.6); c.scale(1.6,1.6); c.move_to(-92,0); c.curve_to(-70,-120,40,-130,120,-40); c.curve_to(90,-60,80,-30,92,0); c.close_path(); fs(c,ROUGE,6); rr(c,-104,-16,208,36,18); fs(c,(1,1,1),6); ell(c,122,-36,22,22); fs(c,(1,1,1),6); c.restore()
        avant(c,t); neige(c,t); v>.5 and post.append(lambda:etiq(c,'Demain : le bus sans chauffeur',v-.5))
    else:
        q=1-(1-cl(v/.9))**3; ang=(-30-360*3*(1-q))*pi/180; zoom(c,1.0,540,660,540,700); place(c,t,540,690,455,dict(a=ang,am=min(0,-.16-6*(1-q)))); c.restore(); c.save(); So(c,205,1500,1.15,t,scared=1); M(c,860,1500,1.02,t,(-.3,-.9),False,'up'); B(c,530,1540,.95,t,'oh' if v<.9 else 'happy',('up','up'),(0,-1)); avant(c,t)
        post.append(lambda:etiq(c,'Abonne-toi ?',v+.3)); v>.5 and post.append(lambda:txt(c,'2028 ?',540,900,210*back((v-.5)/.18),h('ffe066'),30))
    c.restore()
    if ST<t<POP and name not in('clang',): retard(c,t)
    if name=='attention': retard(c,ST+5,val=(POP-ST)*(1-u))
    [f() for f in post]; caps(c,t)
    if name in('clang','fete') and v<.1: c.set_source_rgba(1,1,1,.7*(1-v/.1)); c.paint()
    if name=='mois' and (u*4)%1<.18: c.set_source_rgba(1,1,1,.4); c.paint()
if __name__=='__main__': main(frame)
