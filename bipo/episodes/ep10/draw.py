import sys; sys.path.append('../..')
from moteur import *
GO=X['go']; ROUGE=h('ff2f45'); JA=h('ffc22e'); OR=h('ff8a1f')
P0=S['off'][0]+.25; P1=S['bonjour'][0]+.25            # Bipo éteint entre P0 et P1
def on(t): return t<P0 or t>=P1
def bl(t): return on(t) and (t*2.2)%1<.55              # LE rythme commun : antenne, phares, voyant
DIST=[(GO,300),(S['gauche'][0],238),(S['vire'][1],212),(S['court'][0]+.45,112),(S['indice'][0],78),(S['indice'][1],46),(S['eteins'][1],14),(S['frein'][0]+.95,1),(END,1)]
def dist(t): return float(np.interp(t,*zip(*DIST)))
def vol(c,x,w,f):
    c.push_group(); f(); g=C.LinearGradient(x-w,0,x+w,0)
    for p,a in((0,(1,.95,.7,.12)),(.3,(1,1,.9,0)),(.6,(.25,.05,.2,0)),(1,(.25,.05,.2,.38))): g.add_color_stop_rgba(p,*a)
    c.set_operator(C.OPERATOR_ATOP); c.set_source(g); c.paint(); c.set_operator(C.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
def B(c,x,y,s,t,mood='ok',arm=('down','down'),look=(0,0),lean=0,halo=1):
    def f():
        bipo(c,x,y,s,t,mood,arm,hat=False,look=look,lean=lean)
        if not on(t):
            c.save(); c.translate(x,y); c.scale(s,s); rr(c,-90,-342,180,118,46); fs(c,h('0c0f26'),6); c.set_source_rgb(*h('4a5688')); c.set_line_width(8); c.set_line_cap(1)
            for q in(-1,1): c.move_to(q*37-16,-290); c.line_to(q*37+16,-290); c.stroke()
            c.restore()
    vol(c,x,150*s,f); c.save(); c.translate(x,y); c.scale(s,s); c.rotate(lean+.02*sin(t*6)*(1.5 if talking('bipo',t) else .5)); c.translate(0,-205); c.rotate(.03*sin(t*4)); c.translate(0,205)
    k=bl(t); k and glow(c,18,-425,125*halo,(1,.55,.1),.95); ell(c,18,-425,26,26); fs(c,(1,.93,.45) if k else h('8a4a20'),6); c.restore()
def M(c,x,y,s,t,look=(0,0),arm='up',leaf=False): vol(c,x,210*s,lambda:monstre(c,x,y,s,t,look,leaf,arm))
def Ho(c,x,y,s,t,look=(0,0)): vol(c,x,140*s,lambda:hibou(c,x,y,s,t,look))
def So(c,x,y,s,t,**k): vol(c,x,150*s,lambda:souris(c,x,y,s,t,**k))
def arbre(c,x,y,s,col='c2541f'): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-14,-90,28,95,8); fs(c,h('6b3d1e'),6); ell(c,0,-170,85,100); fs(c,h(col),7); ell(c,-25,-205,30,26); fs(c,(1,.9,.5,.35),0); c.restore()
def route(c,t,x0,y0,w,hh,d=1,hor=.42,v=1.0,ph=True,bend=0):
    """paysage du soir et route ; d=1 on avance, d=-1 on regarde derrière"""
    c.save(); c.rectangle(x0,y0,w,hh); c.clip(); Y=y0+hh*hor; cx=x0+w/2; G=hh*(1-hor); u=w/1080
    grad(c,y0-5,Y+5,h('ff7a3c'),h('ffe08a'),x0,w); sx=cx+w*.2; glow(c,sx,Y-60*u,420*u,(1,1,.7),.9); ell(c,sx,Y-70*u,95*u,95*u); fs(c,h('fff3b0'),0)
    for a,b,r in((.18,.3,60),(.72,.16,75),(.45,.1,45)): xx=x0+w*((a+t*.01)%1); [ (ell(c,xx+q*r*u,y0+hh*hor*b+20*u*abs(q),r*1.1*u,r*.55*u),fs(c,(1,.93,.8,.75),0)) for q in(-1,0,1)]
    for i in range(7): ell(c,x0+w*(i/6),Y+10*u,170*u,(95+45*(i%3))*u); fs(c,h(('c9622f','b5522c','d9793a')[i%3]),6*u)
    c.rectangle(x0,Y,w,G+5); fs(c,h('e0a13a'),6*u)
    P=lambda z,x:(cx+bend*w*.5*(1/z-.12)**2*0+bend*w*.35*(1-min(1,1/z))**2+x*w/z, Y+G/z)
    zs=[30,12,7,4,2.5,1.6,1,.8]; c.new_path(); [c.line_to(*P(z,-.48)) for z in zs]; [c.line_to(*P(z,.48)) for z in zs[::-1]]; c.close_path(); fs(c,h('5b4a63'),7*u)
    for q in(-.43,.43): c.new_path(); [c.line_to(*P(z,q-.012)) for z in zs]; [c.line_to(*P(z,q+.012)) for z in zs[::-1]]; c.close_path(); fs(c,(1,1,1,.85),0)
    for i in range(9):
        q=((i-d*t*3.2*v)%9); z=.85+q*.95; z2=z+.42; poly(c,[P(z,-.022),P(z,.022),P(z2,.022),P(z2,-.022)]); fs(c,h('ffe066'),0)
    if ph and bl(t) and d>0: 
        for q in(-.2,.2): c.new_path(); poly(c,[P(.8,q-.16),P(.8,q+.16),P(5,q*.6+.14),P(5,q*.6-.14)]); c.set_source_rgba(1,.95,.5,.45); c.fill()
    for i in range(11,-1,-1):
        q=((i-d*t*2.0*v)%12); z=1+q*.75; s_=1 if int(i)%2 else -1; x,y=P(z,s_*(.72+.12*(i%3))); arbre(c,x,y,2.1*u/z*(hh/w if hh<w else 1)**.3,('c2541f','e07b24','a8431f')[i%3])
    c.restore()
def volant(c,x,y,r,a,ec=1.0):
    c.save(); c.translate(x,y); c.scale(1,ec); c.rotate(a); c.new_path(); c.arc(0,0,r,0,2*pi); c.set_source_rgb(*INK); c.set_line_width(r*.34); c.stroke_preserve(); c.set_source_rgb(*h('8b3fd1')); c.set_line_width(r*.2); c.stroke()
    for k in range(3): A=k*2*pi/3+pi/2; c.move_to(0,0); c.line_to(r*.9*cos(A),r*.9*sin(A)); c.set_source_rgb(*INK); c.set_line_width(r*.26); c.stroke_preserve(); c.set_source_rgb(*h('8b3fd1')); c.set_line_width(r*.14); c.stroke()
    ell(c,0,0,r*.26,r*.26); fs(c,ROUGE,r*.06); c.restore()
def siege(c,x,y,s,dos=False):
    """siège du chauffeur, VIDE : pieds du siège en y"""
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-62,-470,124,86,34); fs(c,h('1f9e9a'),8); c.rectangle(-30,-388,20,24); fs(c,h('cfd6e6'),5); c.rectangle(10,-388,20,24); fs(c,h('cfd6e6'),5)
    rr(c,-120,-370,240,330,54); fs(c,h('26b8b0'),9); rr(c,-82,-335,164,255,36); fs(c,h('1f9e9a' if dos else '4fd6cc'),5)
    if not dos: c.move_to(100,-350); c.curve_to(60,-260,-40,-180,-95+12*sin(s*9),-90); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*h('3a3f63')); c.set_line_width(14); c.stroke()
    c.restore()
def bus(c,x,y,s,t,rot=0,moods=True,w_=1,peur=1):
    """bus de face ; sol en y ; siège du chauffeur vide à droite de l'image"""
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,0,500,40); fs(c,(.1,0,.1,.4),0); c.rotate(rot)
    for q in(-1,1): rr(c,q*310-75,-170,150,180,36); fs(c,h('2b2540'),10)
    for q in(-1,1): limb(c,[(q*420,-900),(q*480,-930),(q*520,-920),(q*525,-850)],h('3a3f63'),16,7); rr(c,q*525-42,-860,84,190,26); fs(c,h('3a3f63'),9); rr(c,q*525-28,-845,56,160,18); fs(c,h('ffd9a0'),0)
    rr(c,-440,-1180,880,1060,90); g=C.LinearGradient(-440,0,440,0); g.add_color_stop_rgb(0,*h('ffdb5c')); g.add_color_stop_rgb(.6,*JA); g.add_color_stop_rgb(1,*h('e8951a')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    rr(c,-330,-1150,660,100,26); fs(c,h('1c1733'),9); txt(c,'SANS ARRÊT',0,-1072,76,OR,0)
    rr(c,-395,-1025,790,560,56); fs(c,h('7a3f52'),14); c.save(); rr(c,-388,-1018,776,546,50); c.clip()
    grad(c,-1030,-460,h('b0604f'),h('5d2f4d'),-400,800)
    for i in range(5): c.rectangle(-390+i*170,-1018,80,150); fs(c,h('ffb765'),6)
    c.rectangle(-400,-850,800,12); fs(c,YL,4)
    M(c,-265,-490,.86,t,(.6,.1),'up'); So(c,-310,-470,.62,t,scared=peur); B(c,-62,-490,1.05,t,'oh' if peur else 'happy',('head','head') if peur else ('up','up'),(.9,-.1))
    glow(c,235,-760,330,(1,.9,.6),.55); siege(c,235,-460,1.12); volant(c,235,-520,118,2.6*sin(t*3.1)*w_,.62)
    poly(c,[(-388,-700),(-388,-1018),(-200,-1018),(-388,-620)]); c.set_source_rgba(1,1,1,.16); c.fill(); poly(c,[(-130,-1018),(-70,-1018),(-388,-500),(-388,-580)]); c.fill(); c.restore()
    for q in(-1,1): A=.5*sin(t*5); c.save(); c.translate(q*150-60,-462); c.rotate(-1.05+A*.35); c.move_to(0,0); c.line_to(0,0); c.line_to(230,0); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); c.restore()
    rr(c,-395,-440,790,110,30); fs(c,h('f0a71f'),8); txt(c,'BUS 10',0,-358,70,INK,0)
    for i in range(4): rr(c,-170,-312+i*30,340,16,8); fs(c,h('7a3f1f'),0)
    k=bl(t)
    for q in(-1,1):
        ell(c,q*310,-255,84,84); fs(c,h('cfd6e6'),12); ell(c,q*310,-255,62,62); fs(c,(1,.96,.6) if k else h('8a6a4a'),7)
        if k: glow(c,q*310,-255,330,(1,.9,.4),.95); ell(c,q*310,-255,50,50); fs(c,(1,1,.9),0)
    rr(c,-460,-170,920,74,30); fs(c,h('e9edf7'),11); c.restore()
def seats(c,t):  # premier plan : dossiers
    for x,col in((150,'e8503a'),(540,'f06a3f'),(930,'e8503a')): rr(c,x-185,1590,370,500,70); fs(c,h(col),10); rr(c,x-140,1560,280,60,30); fs(c,YL,9); ell(c,x-70,1690,60,18); fs(c,(1,1,1,.2),0)
def avant(c,t,v=1.0,bend=0,tilt=0,seat=True,ex=0):
    """intérieur, vers l'avant : pare-brise, tableau de bord, siège vide"""
    c.rectangle(-700,-700,2500,3400); fs(c,h('ffd99a'),0); route(c,t,-60,330,1200,620,1,.45,v,True,bend)
    c.save(); c.rectangle(-700,-700,2500,3400); rr(c,40,350,1000,560,70); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); fs(c,h('ffd99a'),12); c.restore()
    c.rectangle(-700,258,2500,14); fs(c,h('c97a35'),0)
    for i,(x,q) in enumerate(((110,'5cc8ff'),(380,'ff6f7d'),(650,'58d18a'),(910,'a259e6'))): rr(c,x-60+ex,280,170,54,10); fs(c,h(q),5); ell(c,x-25+ex,307,14,14); fs(c,(1,1,1,.8),0); rr(c,x+5+ex,300,85,14,6); fs(c,(1,1,1,.7),0)
    rr(c,-100,900,1280,135,30); fs(c,h('6a3b5e'),11); rr(c,-90,908,1260,30,14); fs(c,(1,1,1,.15),0)
    k=bl(t)
    for i,x in enumerate((520,620)): ell(c,x,972,34,34); fs(c,h('fff3d6'),7); A=t*(5+i)+i; c.move_to(x,972); c.line_to(x+24*cos(A),972+24*sin(A)); c.set_source_rgb(*ROUGE); c.set_line_width(7); c.stroke()
    k and glow(c,790,970,170,(1,.6,.1),.9); ell(c,790,970,40,40); fs(c,(1,.9,.4) if k else h('7a4a30'),8); poly(c,[(772,985),(790,950),(808,985)]); fs(c,INK,0)
    c.rectangle(-700,1035,2500,1700); fs(c,h('c9793f'),9)
    for i in range(7): c.move_to(540+(i-3)*130,1040); c.line_to(540+(i-3)*340,2000); c.set_source_rgba(.4,.15,.1,.3); c.set_line_width(7); c.stroke()
    if seat: volant(c,235,930,135,2.8*sin(t*3.1)+bend*2,.75); ell(c,235,1400,190,26); fs(c,(.2,.05,.1,.35),0); siege(c,235,1400,1.12,True)
    for x in(30,1050): rr(c,x-15,258,30,1400,14); fs(c,YL,8)
    for i in range(3): x=330+i*210; A=.22*sin(t*6+i)+tilt*2; c.save(); c.translate(x,262); c.rotate(A); c.move_to(0,0); c.line_to(0,70); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); c.new_path(); c.arc(0,102,30,0,2*pi); c.set_source_rgb(*INK); c.set_line_width(23); c.stroke_preserve(); c.set_source_rgb(*h('fff3d6')); c.set_line_width(11); c.stroke(); c.restore()
def jauge(c,t):
    if t<GO: return
    d=dist(t); hot=d<50; p=back((t-GO)/.25); q=1+.07*abs(sin(t*9))*hot*(d>1); c.save(); c.translate(540,170); c.scale(p*q,p*q); rr(c,-330,-66,660,132,60); fs(c,ROUGE if hot else h('1c1733'),12)
    c.save(); c.translate(-250,4); c.move_to(0,-46); c.curve_to(14,-14,36,0,30,24); c.curve_to(22,50,-22,50,-30,24); c.curve_to(-36,0,-14,-14,0,-46); c.close_path(); fs(c,h('5cc8ff'),7); c.restore()
    txt(c,'MARE :',-200,26,74,(1,1,1),0,'l'); txt(c,f'{max(1,round(d))} m',75,26,80,h('ffe066'),0,'l'); c.restore()
def panneau(c,x,y,s,l1,l2=None):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-16,-40,32,420,8); fs(c,h('8b8fa8'),8); rr(c,-250,-250,500,230,30); fs(c,(1,1,1),12); rr(c,-234,-234,468,198,22); c.set_source_rgb(*h('2a57c9')); c.set_line_width(10); c.stroke(); txt(c,l1,0,-122 if l2 else -95,92,h('2a57c9'),0); l2 and txt(c,l2,0,-60,54,ROUGE,0); c.restore()
def vitesse(c,t,al=.5,x=540,y=800,col='ffffff'):
    for i in range(24):
        A=i*2*pi/24+.05*sin(int(t*15)*9+i); w=.02+.015*(i%3); poly(c,[(x+620*cos(A),y+760*sin(A)),(x+1700*cos(A-w),y+1800*sin(A-w)),(x+1700*cos(A+w),y+1800*sin(A+w))]); c.set_source_rgba(*h(col),al); c.fill()
def ondes(c,x,y,t,n=4,r=420,col=(1,.75,.2)):
    for i in range(n): q=(t*1.5+i/n)%1; c.new_path(); c.arc(x,y,50+r*q,0,2*pi); c.set_source_rgba(*col,.9*(1-q)); c.set_line_width(16); c.stroke()
def etiq(c,s,w,p):
    c.save(); c.translate(540,330-60*(1-p)); c.push_group(); rr(c,-w/2,-48,w,96,48); fs(c,(1,1,1),7); ell(c,-w/2+54,0,31,31); fs(c,ROUGE,5); poly(c,[(-w/2+44,-15),(-w/2+44,15),(-w/2+70,0)]); fs(c,(1,1,1),0); txt(c,s,-w/2+104,16,44,INK,0,'l'); c.pop_group_to_source(); c.paint_with_alpha(p); c.restore()
def cote(c,x,y,s,t,rot=0,roule=0):
    """bus de profil, avant à droite"""
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,0,470,26); fs(c,(.1,0,.1,.35),0); c.rotate(rot)
    if bl(t): poly(c,[(440,-150),(900,-260),(900,10)]); c.set_source_rgba(1,.95,.5,.5); c.fill()
    rr(c,-450,-490,900,430,70); g=C.LinearGradient(0,-490,0,-60); g.add_color_stop_rgb(0,*h('ffdb5c')); g.add_color_stop_rgb(1,*h('efa31f')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    for i in range(4):
        X_=-410+i*205; c.save(); rr(c,X_,-440,185,190,26); fs(c,h('a8586a'),10); rr(c,X_,-440,185,190,26); c.clip(); q=X_+92; yy=-245
        if i==0: M(c,q,yy+40,.5,t,(.8,0),'up')
        elif i==1: Ho(c,q,yy+10,.5,t,(.8,0))
        elif i==2: So(c,q-50,yy+20,.42,t,scared=1); B(c,q+35,yy+25,.42,t,'oh')
        else: siege(c,q-25,yy+50,.48); volant(c,q+58,yy-20,42,0 if not on(t) else 2*sin(t*3),1)
        c.restore(); rr(c,X_,-440,185,190,26); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    c.rectangle(-444,-215,888,26); fs(c,ROUGE,6); txt(c,'BUS 10',-120,-110,64,INK,0)
    for q in(-270,270):
        ell(c,q,-50,82,82); fs(c,h('2b2540'),10); ell(c,q,-50,38,38); fs(c,h('cfd6e6'),8)
        for k_ in range(4): A=roule+k_*pi/2; ell(c,q+22*cos(A),-50+22*sin(A),6,6); fs(c,INK,0)
    ell(c,430,-150,26,36); fs(c,(1,.96,.6) if bl(t) else h('8a6a4a'),8); bl(t) and glow(c,430,-150,150,(1,.9,.4),.9); c.restore()
def grenouille(c,x,y,s,t,o=0):
    c.save(); c.translate(x,y); c.scale(s,s); g=h('58c44a')
    for q in(-1,1): ell(c,q*62,-18,46,24); fs(c,h('3f9e38'),7)
    ell(c,0,-55,82,62+4*sin(t*4)); fs(c,g,8); ell(c,0,-38,50,36); fs(c,h('d8f2a0'),0)
    for q in(-1,1): ell(c,q*42,-118,30,30); fs(c,g,7)
    lids('58c44a'); eyes(c,0,-118,20,42,t,(-.9,-.2),.25,0,.5,2); mou(c,0,-76,84,o,1); c.restore()
def mare(c,t):
    """bord de la mare, de profil"""
    grad(c,-300,760,h('ff7a3c'),h('ffe08a'),-400,1900); glow(c,700,600,520,(1,1,.7),.9); ell(c,700,610,120,120); fs(c,h('fff3b0'),0)
    for i in range(8): ell(c,-200+i*210,790,190,110+40*(i%3)); fs(c,h(('c9622f','b5522c','d9793a')[i%3]),7)
    for x,s in((60,1.3),(300,.9),(960,1.2)): arbre(c,x,850,s,'c2541f' if s>1 else 'e07b24')
    c.rectangle(-400,800,1900,1700); fs(c,h('e0a13a'),8); c.rectangle(-400,1120,1235,230); fs(c,h('5b4a63'),9)
    for i in range(6): c.rectangle(-380+i*200,1228,110,16); fs(c,h('ffe066'),0)
    c.new_path(); c.move_to(850,1100); c.curve_to(760,1180,800,1300,850,1380); c.curve_to(760,1600,500,1560,300,1640); c.line_to(300,2400); c.line_to(1500,2400); c.line_to(1500,1080); c.close_path(); fs(c,h('3fb6d9'),10)
    for i in range(7): x=880+(i*97)%260; y=1180+i*62; c.move_to(x-60,y+5*sin(t*3+i)); c.curve_to(x-20,y-12,x+20,y+12,x+60,y); c.set_source_rgba(1,1,1,.6); c.set_line_width(8); c.stroke()
def roseaux(c,t):
    for i in range(9):
        x=40+i*128; A=.06*sin(t*2+i); c.save(); c.translate(x,1960); c.rotate(A); c.move_to(0,0); c.curve_to(10,-150,-10,-260,0,-360-40*(i%3)); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*h('3f9e38')); c.set_line_width(12); c.stroke(); rr(c,-20,-440-40*(i%3),40,110,20); fs(c,h('7a4a24'),8); c.restore()
def frame(c,t,kind,name):
    a,b=S[name]; u=(t-a)/(b-a); v=t-a; d=b-a; c.save(); post=[]; sec=lambda k=1:(5*k*sin(t*47),4*k*sin(t*61))
    def conf(x0=540): c.translate(*sec())
    if name=='vide':
        q=ez(v/.16); g_=v>d*.55; c.save()
        if g_: zoom(c,1.75+.12*u,760,900,540,860)
        else: zoom(c,1.0,540,960,540,960)
        c.translate(*sec(2)); route(c,t,-400,-300,1880,2400,-1,.40,1.4); s=1.06*(.86+.14*q)+.12*u; bus(c,540,1600+30*abs(sin(t*19)),s,t,.015*sin(t*17)); c.restore(); vitesse(c,t,.55)
    elif name=='accuse':
        g_=v>d*.5; conf(); zoom(c,(1.38 if g_ else 1.02)+.08*u,640 if g_ else 540,1020 if g_ else 960); avant(c,t); B(c,880,1420,1.1,t,'oh',('up','up'),(-.9,-.2)); M(c,385,1450,1.65,t,(.9,.1),'up'); limb(c,[(510,1150),(600,1120),(640,1120),(690,1130+8*sin(t*20))],h('36b5a8'),44,9); seats(c,t)
    elif name=='moi':
        conf(); g_=v>d*.42; zoom(c,(1.3 if g_ else 1.05)+.07*u,600 if g_ else 540,1000 if g_ else 960); avant(c,t); B(c,640,1440-(40*abs(sin(t*11)) if not g_ else 0),1.75,t,'oh' if not g_ else 'sad',('head','up') if not g_ else ('hip','up'),(-.4,-.2),.05*sin(t*8)); seats(c,t)
    elif name=='mare':
        g_=v>d*.5; conf()
        if g_: zoom(c,1.05+.12*u,540,960); avant(c,t,1.3); Ho(c,730,1440,2.0,t,(-.7,-.2)); seats(c,t)
        else:
            k=.35+.75*ez(v/(d*.5)); zoom(c,1.25+.12*u,540,760,540,800); avant(c,t,1.5,seat=False); panneau(c,700,760-60*k,k,'MARE','tout droit !'); volant(c,300,1080,250,2.4*sin(t*4),.7); seats(c,t)
    elif name=='gauche':
        k=ez((v-.1)/.3); zoom(c,1.22+.08*u,540,960); c.rotate(-.13*k) if 0 else None; c.translate(540,960); c.rotate(.14*k); c.translate(-540,-960); avant(c,t,1.3,-k,.14*k); So(c,900,1440,1.1,t,scared=1); B(c,600-60*k,1440,1.6,t,'det',('up','up'),(-.9,0),-.25*k); seats(c,t)
    elif name=='vire':
        k=ez(v/.35); c.translate(*sec(2)); zoom(c,1.04+.1*u,540,960); route(c,t,-400,-300,1880,2400,-1,.40,1.6,bend=.9); panneau(c,800,640,.82,'MARE','raccourci')
        for i in range(10): q=(v*1.6+i*.1)%1; ell(c,820-60*i*.6-240*q,1580-130*q,60+90*q,50+70*q); fs(c,(1,.95,.85,.8*(1-q)),0)
        bus(c,500-70*k+40*sin(t*9),1560,.74,t,-.24*k+.03*sin(t*18)); vitesse(c,t,.5)
    elif name=='court':
        conf(); g_=v>d*.4; zoom(c,(1.5 if g_ else 1.06)+.08*u,430 if g_ else 540,900 if g_ else 980); avant(c,t,1.3); g_ or B(c,910,1440,1.0,t,'happy',('up','up')); Ho(c,430,1450,1.95,t,(.85,0)); seats(c,t)
    elif name=='bouton':
        conf(); k=(1 if (v*5)%1<.5 else 0) if v<d*.55 else 0; g_=v>d*.55; zoom(c,(1.3 if g_ else 1.03)+.07*u,430 if g_ else 540,1010 if g_ else 960); avant(c,t,1.3,seat=False)
        if not g_: rr(c,235,485,610,150,30); fs(c,h('1c1733'),12); txt(c,'ARRÊT DEMANDÉ',540,582,70,ROUGE if (t*3)%1<.6 else h('ff9a5c'),0)
        M(c,400,1450,1.75,t,(.8,-.2) if not g_ else (.1,-.1),'up' if not g_ else 'down'); 
        if not g_: rr(c,800,800,34,760,14); fs(c,YL,8); rr(c,732,960,170,210,34); fs(c,h('2a57c9'),11); ell(c,817,1065,64-6*k,64-6*k); fs(c,ROUGE,10); txt(c,'STOP',817,1078,36,(1,1,1),0); limb(c,[(560,1230),(640,1240),(700,1200-20*k),(770-20*(1-k),1085)],h('36b5a8'),46,9)
        for i in range(3): q=(v*2+i/3)%1; c.new_path(); c.arc(817,1065,80+150*q,0,2*pi); c.set_source_rgba(1,1,1,.7*(1-q)*(not g_)); c.set_line_width(10); c.stroke()
        g_ or B(c,935,1450,.78,t,'oh',('down','head'),(-.8,0)); seats(c,t)
    elif name=='ours':
        conf(); g_=v>d*.5; zoom(c,(1.38 if g_ else 1.04)+.08*u,540,800 if g_ else 960,540,800 if g_ else 900); c.rectangle(-700,-700,2500,3400); fs(c,h('ffd99a'),0); route(c,t,40,330,1000,800,-1,.33,1.3)
        j=abs(sin(t*10)); c.save(); rr(c,90,370,900,720,80); c.clip(); ell(c,540,1085,230,26); fs(c,(.1,0,.1,.4),0); ours(c,540+40*sin(t*5),1120-60*j,1.12,t,0,.15,'up'); hx,hy=540+40*sin(t*5)+241,1120-60*j-380
        rr(c,hx-40,hy-80,80,96,14); fs(c,(1,1,1),8); rr(c,hx-40,hy-50,80,34,4); fs(c,h('b97a45'),5)
        for i in range(5): q=(v*2+i*.2)%1; ell(c,hx+(i-2)*50*q,hy-90-110*q+190*q*q,13,17); fs(c,h('7a4524'),4)
        for q_ in(-1,1): z=(v*2.3+(q_>0)*.5)%1; ell(c,540+q_*(190+90*z),640+190*z,15,24); fs(c,(.55,.85,1,1-z),5)
        for i in range(6): q=(v*2+i/6)%1; ell(c,540+(i-2.5)*120,1090-60*q,50+40*q,36+30*q); fs(c,(1,.93,.8,.7*(1-q)),0)
        c.restore(); c.save(); c.rectangle(-700,-700,2500,3400); rr(c,90,370,900,720,80); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); fs(c,h('ffd99a'),12); c.restore(); rr(c,-50,1110,1180,60,20); fs(c,h('c97a35'),9); c.rectangle(-700,1170,2500,1500); fs(c,h('c9793f'),8)
        g_ or (B(c,220,1470,1.1,t,'happy',('down','up'),(.6,-.6)),So(c,905,1470,1.05,t,scared=0)); seats(c,t)
    elif name=='indice':
        L0,L1=lines['b3']; m=L0+(L1-L0)*.42; k=(t-m)/((L1-m)/3); zoom(c,.98+.12*u,540,1000,540,1000); c.translate(*sec()); route(c,t,-400,-300,1880,2400,-1,.38,1.4); bus(c,540,1590+20*abs(sin(t*19)),.9,t,.012*sin(t*17))
        if k>=0: n=3-min(2,int(k)); w=k%1; post.append(lambda:txt(c,str(n),540,450,270*(1.3-.3*ez(w*4)),h('ffe066'),30))
        else: post.append(lambda:txt(c,'TROUVE L\'INDICE !',540,385,92*back(v/.2),h('ffe066'),22))
    elif name=='antenne':
        if v<d*.36:
            conf(); zoom(c,1.1+.1*u,540,960); avant(c,t,1.3); Ho(c,770,1440,1.45,t,(-.9,-.3)); B(c,390,1440,1.5,t,'oh',('down','head'),(0,-1)); ondes(c,417,800,t,3,260); seats(c,t)
        else:
            w=v-d*.36; c.save(); c.rectangle(0,0,W,905); c.clip(); c.rectangle(0,0,W,905); fs(c,h('8b3fd1'),0); vitesse(c,t,.25,540,470); B(c,470,1830+500*(1-ez(w/.18)),3.0,t,'oh',('down','down'),(.2,-1),0,1.3); ondes(c,524,556,t,4,420); c.restore()
            c.save(); c.rectangle(0,905,W,1100); c.clip(); c.rectangle(0,900,W,1100); fs(c,h('ff7a3c'),0); bus(c,-120-400*(1-ez(w/.18)),1990,2.1,t); c.restore(); c.rectangle(-20,892,W+40,26); fs(c,(1,1,1),9)
            if bl(t): post.append(lambda:(txt(c,'BIP !',850,690,120,h('ffe066'),22),txt(c,'BIP !',880,1230,120,h('ffe066'),22)))
    elif name=='telec':
        conf(); g_=v>d*.48; zoom(c,(1.62 if g_ else 1.08)+.1*u,620 if g_ else 580,930 if g_ else 960); k=sin(t*6); avant(c,t,1.4,.5*k,.06*k); ondes(c,650,720,t,4,520); B(c,620,1440,1.75,t,'oh',('head','head'),(.9*k,-.2),.14*k); seats(c,t)
    elif name=='eteins':
        conf(); g_=v>d*.42; zoom(c,(1.5 if g_ else 1.05)+.1*u,540,960 if g_ else 980); avant(c,t,1.9); vitesse(c,t,.5); So(c,520,1470,2.35,t,scared=1); seats(c,t)
    elif name=='off':
        zoom(c,1.3+.1*u,600,960); avant(c,t,1.5 if on(t) else .6); B(c,620,1440,1.75,t,'sad',('down','down') if v>.25 else ('down','head'),(0,-.4),0 if on(t) else .05)
        if not on(t): post.append(lambda:txt(c,'CLIC !',290,520,150*back((v-.25)/.12),(1,1,1),26))
        seats(c,t)
    elif name=='frein':
        k=1-(1-cl(v/.95))**2.2; st=v>.95; w=v-.95; zoom(c,1.06+(.22*ez(w/.5) if st else 0),640 if st else 540,1080 if st else 960,540,960); mare(c,t); x=-420+795*k; nez=.07*cl(v/.2)*(1-cl(w/.18)) if st else .07*cl(v/.2)
        if not st:
            for i in range(9): q=(v*2+i/9)%1; ell(c,x-330-170*q-i*20,1290-70*q,40+70*q,34+60*q); fs(c,(1,.95,.85,.8*(1-q)),0)
            for yy in(1290,1310): c.rectangle(x-900,yy,620,9); fs(c,(.15,.1,.2,.7),0)
        cote(c,x,1310,.9,t,nez*.8,v*20*(1-k)); grenouille(c,930,1235,.95,t,.8*(st and .2<w<.6))
        if st: p=back(w/.18); post.append(lambda:(None,)); txt(c,'1 m',800,1420,90*p,h('ffe066'),20)
        if st and .2<w<.75: txt(c,'Croâ.',925,1030,76,(1,1,1),18)
        roseaux(c,t)
    elif name=='sauve':
        j=60*abs(sin(t*9)); zoom(c,1.06+.08*u,540,960); avant(c,S['frein'][1],0); So(c,210,1450-j,1.25,t); M(c,760,1450-.6*j,1.6,t,(-.5,-.2),'up'); B(c,480,1450,1.35,t,'ok',('down','down'),(0,0),.06*sin(t*9)); seats(c,t)
        for i in range(30): x=(i*211)%1080; y=((i*137)%900-500)+v*(620+(i*53)%420); c.save(); c.translate(x,y); c.rotate(t*5+i); rr(c,-15,-9,30,18,3); c.set_source_rgb(*h(('ff5f6d','ffd24d','5cc8ff','a259e6','58d18a')[i%5])); c.fill(); c.restore()
    elif name=='bonjour':
        g_=v>d*.55; zoom(c,(1.4 if g_ else 1.15)+.08*u,600,1000); avant(c,t,0 if v<d-.3 else 1); So(c,870,1450,.85,t,scared=1 if g_ else 0); B(c,560,1440-(70*sin(pi*cl((v-.25)/.3))),1.7,t,'happy' if v<d*.6 else 'ok',('up','up') if v<d*.6 else ('hip','up'),(0,0),0,1.3 if v>.25 else 1); v>.25 and ondes(c,590,720,t,3,360); seats(c,t); post.append(lambda:etiq(c,'Demain : 1 000 € le café ?!',790,ez(v/.25)))
    else:
        q=ez(v/d); c.translate(*sec(1+u)); route(c,t,-400,-300,1880,2400,-1,.40,.2+1.2*u); s=.72+.14*q; bus(c,540,1560+40*q+25*abs(sin(t*21)),s,t,.02*sin(t*19))
        for i in range(8): z=(v*1.5+i/8)%1; x=540+(-1)**i*(330+220*z); ell(c,x,1600-120*z,50+80*z,40+60*z); fs(c,(1,.95,.85,.75*(1-z)),0)
        post.append(lambda:etiq(c,'Abonne-toi ?',470,ez(v/.2)))
    c.restore(); [f() for f in post]
    if name!='non' or v<0: jauge(c,t)
    caps(c,t)
    if name in('vire','antenne','off') and v<.07: c.set_source_rgba(1,1,1,.5*(1-v/.07)); c.paint()
if __name__=='__main__': main(frame)
