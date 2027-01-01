import sys; sys.path.append('../..')
from moteur import *
RED='ff4d5e'; GR='5fd06a'
# ---------- objets
def wifi(c,x,y,s,n,t=0):
    """n = 0 (coupé) à 3 arcs"""
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_cap(1); on=h(GR if n==3 else 'ffd24d')
    for k in(1,2,3):
        c.new_path(); c.arc(0,0,k*25,-.77*pi,-.23*pi); c.set_line_width(13); c.set_source_rgb(*(on if k<=n else h('59608f'))); c.stroke()
    ell(c,0,0,10,10); fs(c,on if n else h('59608f'),0)
    if n==0:
        for lw,cc in((24,INK),(13,h(RED))):
            c.move_to(28,-22); c.line_to(66,16); c.move_to(66,-22); c.line_to(28,16); c.set_source_rgb(*cc); c.set_line_width(lw); c.stroke()
    c.restore()
def hud(c,t,n,pop=1):
    c.save(); c.translate(540,235); k=.9+.1*back(pop); c.scale(k,k); rr(c,-190,-72,380,144,40); fs(c,h('1b2050'),11); wifi(c,-95,44,1.05,n)
    txt(c,'%d / 3'%n,70,26,72,h(RED) if n==0 and sin(t*12)>-.2 else h(GR) if n==3 else (1,1,1),0); c.restore()
def roue(c,x,y,r,t,pc,col=(1,1,1),size=None):
    for k in range(12):
        a=k*pi/6; q=((t*12-k)%12)/12; ell(c,x+r*cos(a),y+r*sin(a),r*.13,r*.13); fs(c,tuple(col)+(1-.85*q,),0)
    txt(c,'%d %%'%pc,x,y+(size or r*.5)*.36,size or r*.5,col,0)
def film(c,t,etat,u=1):
    """centré en 0,0 ; environ 1000 x 960. etat : ombre | revele | fin"""
    grad(c,-600,600,h('5a1230'),h('9c2040'),-800,1600)
    for i in range(-9,10): c.rectangle(i*88-18,-600,36,1200); fs(c,(0,0,0,.16),0)
    c.rectangle(-800,300,1600,500); fs(c,h('3a1a2c'),0)
    poly(c,[(-70,-620),(70,-620),(330,330),(-330,330)]); fs(c,(1,.95,.7,.30),0); ell(c,0,330,330,55); fs(c,(1,.95,.7,.45),0)
    c.push_group(); chat(c,0,335,1.25,t if etat!='ombre' else .9,.15,(0,0),u if etat=='revele' else 0,True)
    c.move_to(-120,-120); c.curve_to(-60,-150,60,-150,120,-120); c.line_to(78,-150); c.curve_to(74,-262,-74,-262,-78,-150); c.close_path(); fs(c,h('e8b55c'),9)
    c.rectangle(-77,-170,154,24); fs(c,h(RED),0)
    p=c.pop_group()
    if etat=='ombre': c.set_source_rgb(.07,.03,.12); c.mask(p)
    else: c.set_source(p); c.paint()
def tele(c,x,y,w,hh,t,etat,texte,u=1,z=1,roue_=None,fin=0,col=(1,1,1),ty=.40):
    rr(c,x-w/2-34,y-hh/2-34,w+68,hh+68,44); fs(c,h('23264f'),12); rr(c,x-w/2,y-hh/2,w,hh,26); c.save(); c.clip()
    c.save(); c.translate(x,y+hh*.02); c.scale(z,z); film(c,t,etat,u); c.restore()
    if texte: txt(c,texte,x,y+hh*ty,w*.078,col,w*.02)
    if roue_ is not None:
        c.set_source_rgba(.02,.02,.1,.52); c.paint(); roue(c,x,y-hh*.03,w*.20,t,99,(1,1,1),w*.13)
    if fin>0: c.set_source_rgba(.03,.02,.1,min(1,fin*1.6)); c.paint(); c.save(); c.translate(x,y); k=back(fin); c.scale(k,k); txt(c,'FIN',0,w*.1,w*.3,h('ffe9a8'),0); c.restore()
    poly(c,[(x-w*.5,y-hh*.5),(x-w*.28,y-hh*.5),(x-w*.5,y-hh*.1)]); fs(c,(1,1,1,.10),0); c.restore(); rr(c,x-w/2,y-hh/2,w,hh,26); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
def popcorn(c,x,y,s,t,agite=0):
    c.save(); c.translate(x,y); c.scale(s,s); rnd=random.Random(2)
    for i in range(22): a,b=rnd.uniform(-105,105),-175-rnd.uniform(0,48); ell(c,a,b+agite*6*sin(t*20+i),25,23); fs(c,h(('fff4cf','ffe28a','fffaf0')[i%3]),5)
    poly(c,[(-125,-170),(125,-170),(92,0),(-92,0)]); fs(c,(1,1,1),0)
    for k in(-2,0,2): poly(c,[((k-.5)*50,-170),((k+.5)*50,-170),((k+.5)*37,0),((k-.5)*37,0)]); fs(c,h(RED),0)
    poly(c,[(-125,-170),(125,-170),(92,0),(-92,0)]); c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_join(1); c.stroke(); c.restore()
def grain(c,x,y,s=1): ell(c,x-9*s,y,20*s,18*s); fs(c,h('ffe28a'),5); ell(c,x+10*s,y-7*s,18*s,17*s); fs(c,h('fffaf0'),5)
def tel(c,x,y,s,n,r=.1):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-62,-150,124,180,20); fs(c,h('23264f'),8); rr(c,-48,-134,96,148,10); fs(c,h('2f5d4c' if n==3 else '3a4a8c' if n else '6d2338'),0); wifi(c,0 if n else -14,-36,.55,n); c.restore()
def notif(c,x,y,s,t,k=1):  # l'indice : la mise à jour en attente depuis le début
    p=(1+.14*max(0,sin(t*5)))*k; ell(c,x-100*s,y-352*s,31*s*p,31*s*p); fs(c,h('ff2d45'),6*s); txt(c,'1',x-100*s,y-352*s+14*s*p,42*s*p,(1,1,1),0)
def robot(c,x,y,s,t,mood,arm,look=(0,0),lean=0,n=None,charge=0,ind=True):
    bipo(c,x,y,s,t,mood,arm,hat=False,look=look,lean=lean,charge=charge)
    if n is not None:
        a=sin(t*9)*2.4; px,py=(122,-285+a) if arm[1]=='up' else (172,-205+a); cs,sn=cos(lean),sin(lean); X_,Y_=x+s*(px*cs-py*sn),y+s*(px*sn+py*cs); tel(c,X_,Y_-6*s,.8*s,n,.12+lean); ell(c,X_,Y_+6*s,20*s,20*s); fs(c,YL,6*s)
    if ind: notif(c,x-lean*-330*s,y,s,t)
def ecran(c,x,y,s,t,pc,gros=True):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-90,-342,180,118,46); fs(c,h('1a3fb0'),6)
    for k in range(10):
        a=k*pi/5; q=((t*10-k)%10)/10; ell(c,-44+21*cos(a),-284+21*sin(a),4.4,4.4); fs(c,(1,1,1,1-.85*q),0)
    txt(c,'%d %%'%pc,32,-270,38,(1,1,1),0); rr(c,-62,-249,124,13,6.5); fs(c,(1,1,1,.3),0); rr(c,-62,-249,max(13,124*pc/100),13,6.5); fs(c,(1,1,1),0); c.restore()
def boxi(c,x,y,s,on,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-1,1): c.move_to(q*165,-60); c.line_to(q*205,-215); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(30); c.stroke_preserve(); c.set_source_rgb(*h('3d4378')); c.set_line_width(15); c.stroke(); ell(c,q*205,-218,15,15); fs(c,h(GR if on else RED),6)
    rr(c,-215,-92,430,92,26); fs(c,h('f3f4ff'),10); rr(c,-196,-34,392,20,8); fs(c,h('c9cdea'),0)
    for k in range(4): ell(c,-168+k*36,-58,11,11); fs(c,h(GR if on else RED) if (on or sin(t*9+k)>0) else h('8a8fb5'),4)
    txt(c,'BOX',140,-44,40,h('3d4378'),0); c.restore()
def chaton(c,x,y,s,t,lid=.5,look=(0,0),sur=0): chat(c,x,y-360*s,.62*s,t,lid,look,sur)
# ---------- maison : salon 0-1500, cuisine 1500-3000, bureau 3000-4500
def maison(c,t,ouvert=False):
    F=1330
    for x0,a,b in((0,'352f78','6b55ad'),(1500,'1f8f8a','7ad3bd'),(3000,'b23a6b','f08a94')): grad(c,-700,F,h(a),h(b),x0,1500)
    for i in range(10): c.rectangle(i*150+30,-700,64,2030); fs(c,(1,1,1,.045),0)
    for i in range(13):
        for j in range(5): rr(c,1512+i*115,700+j*115,105,105,10); fs(c,(1,1,1,.13),0)
    for i in range(12):
        for j in range(12): c.save(); c.translate(3080+i*130,-150+j*120+(i%2)*60); c.rotate(pi/4); c.rectangle(-9,-9,18,18); fs(c,(1,1,1,.13),0); c.restore()
    for x0,a in((0,'7a4a5c'),(1500,'3f6c86'),(3000,'8f4a3f')):
        c.rectangle(x0,F,1500,1400); fs(c,h(a),0); c.set_source_rgba(.05,.02,.15,.28); c.set_line_width(6)
        for y in(1400,1490,1605,1750): c.move_to(x0,y); c.line_to(x0+1500,y)
        c.stroke()
    c.rectangle(-900,F-18,6400,26); fs(c,h('f5eee2'),6)
    # salon
    rr(c,70,380,330,400,24); fs(c,h('12153f'),14); ell(c,290,500,48,48); fs(c,h('fdeb9a'),0); [(ell(c,a,b,5,5),fs(c,(1,1,.9),0)) for a,b in((130,450),(180,600),(330,660),(120,720))]; c.rectangle(230,380,10,400); fs(c,INK,0); c.rectangle(70,575,330,10); fs(c,INK,0)
    rr(c,640,430,250,190,14); fs(c,h('ffd98a'),12); ell(c,765,530,52,52); fs(c,h('ff8f7a'),0); c.rectangle(640,575,250,44); fs(c,h('4cae8f'),0)
    c.rectangle(1130,610,290,720); fs(c,h('6b4229'),10)
    for j in range(4):
        c.rectangle(1148,630+j*172,254,150); fs(c,h('3c2233'),5)
        for k in range(6): c.rectangle(1156+k*40,664+j*172+(k*j%3)*12,32,116-(k*j%3)*12); fs(c,h(('ff8f7a','ffd24d','7fe3f7','b9ee95','f2a0b5','9aa3e8')[(k+j)%6]),4)
    # cuisine : étagère, plan de travail, frigo
    rr(c,1640,640,620,24,8); fs(c,h('8a5a34'),7)
    for i,(x,cc) in enumerate(((1690,'ff8f7a'),(1790,'ffd24d'),(1890,'9aa3e8'),(2060,'f2a0b5'),(2170,'b9ee95'))): rr(c,x-34,550-(i%2)*18,68,90+(i%2)*18,14); fs(c,h(cc),7)
    rr(c,1560,960,760,370,10); fs(c,h('e9f6f2'),10); rr(c,1540,930,800,44,12); fs(c,h('8a5a34'),9)
    for k in range(3): rr(c,1590+k*245,1000,220,290,12); fs(c,h('bfe6dc'),7); ell(c,1700+k*245,1040,12,12); fs(c,h('3d4378'),4)
    c.save(); c.translate(1720,930); rr(c,-90,-110,180,110,22); fs(c,h('e0475c'),9); rr(c,-104,-128,208,26,12); fs(c,h('ff7f8d'),8); c.restore()
    frigo(c,2640,ouvert,t)
    # bureau : meuble, plante, tableau
    rr(c,3560,1040,760,290,14); fs(c,h('7b4a35'),11); rr(c,3530,1005,820,46,14); fs(c,h('a8694a'),10)
    for k in(0,1): rr(c,3590+k*360,1078,330,220,12); fs(c,h('935a40'),7); ell(c,3755+k*360,1120,14,14); fs(c,YL,5)
    rr(c,3250,420,230,290,14); fs(c,h('fff4cf'),12); ell(c,3365,560,70,70); fs(c,h('7fe3f7'),6); spark(c,3365,560,56)
    for a in(-.7,-.25,.25,.7): c.save(); c.translate(3180,1170); c.rotate(a); c.move_to(0,0); c.curve_to(-60,-110,-34,-250,0,-300); c.curve_to(34,-250,60,-110,0,0); fs(c,h('3fa86b'),8); c.restore()
    poly(c,[(3100,1160),(3260,1160),(3235,1330),(3125,1330)]); fs(c,h('ffd24d'),9)
    for x in(1500,3000): c.rectangle(x-38,-700,76,2034); fs(c,h('f5eee2'),9)
def frigo(c,x,ouvert,t):
    rr(c,x-250,470,500,860,40); fs(c,h('dff1ff') if ouvert else h('f6f8ff'),11)
    if not ouvert: c.rectangle(x-250,800,500,9); fs(c,INK,0); rr(c,x-205,640,26,120,10); fs(c,h('9aa3c8'),6); rr(c,x-205,850,26,150,10); fs(c,h('9aa3c8'),6); rr(c,x+10,560,120,120,8); fs(c,h('ffe98a'),6)
    else:
        rr(c,x-215,505,430,790,20); fs(c,h('a9dcff'),8); glow(c,x,620,420,(1,1,.9),.7)
def frigo_porte(c,x,t):
    poly(c,[(x-250,475),(x-250,1326),(x-430,1400),(x-430,420)]); fs(c,h('f6f8ff'),11); rr(c,x-405,800,20,160,9); fs(c,h('9aa3c8'),6)
def canape(c,x,av):
    if not av:
        rr(c,x-470,880,940,520,90); fs(c,h('c2452f'),12); rr(c,x-430,920,420,420,60); fs(c,h('e25f45'),9); rr(c,x+10,920,420,420,60); fs(c,h('e25f45'),9)
    else:
        rr(c,x-440,1335,880,210,44); fs(c,h('e9694d'),11); rr(c,x-430,1352,860,26,13); fs(c,(1,1,1,.2),0)
        for q in(-1,1): rr(c,x+q*470-85,1120,170,450,70); fs(c,h('c2452f'),11)
def tablebasse(c):
    rr(c,-60,1690,1200,70,20); fs(c,h('8a5a34'),11); c.rectangle(-60,1760,1200,400); fs(c,h('4a2c3a'),0)
def cam(c,x,z=1,y=960): c.translate(540,960); c.scale(z,z); c.translate(-x,-y)
def lueur(c,t,a=.10): c.set_source_rgba(.55,.75,1,a*(.6+.4*sin(t*13)*sin(t*5))); c.paint()
def vign(c,a=.35):
    g=C.RadialGradient(540,900,500,540,960,1250); g.add_color_stop_rgba(0,0,0,.1,0); g.add_color_stop_rgba(1,0,0,.1,a); c.set_source(g); c.paint()
def frame(c,t,kind,name):
    a,b=S[name]; v=t-a; u=v/(b-a); post=[]; c.save(); P=lambda x0,d=.22: back((t-x0)/d) if t>x0 else 0
    def lab(s,y,size,col,x0,fg=(1,1,1),rot=-.03): post.append(lambda:P(x0)>0 and badge(c,s,y,size,col,fg,rot,P(x0)))
    if name=='tele':
        gel=v>=X['gel']; grad(c,0,H,h('1d1a4c'),h('3a2f74')); glow(c,540,800,1100,(1,.5,.5),.35)
        z=1.0+.03*ez(v/X['gel'])+.05*max(0,v-X['gel']); zoom(c,z,540,780,540,780); k=7*sin(t*80)*max(0,1-(v-X['gel'])*5) if gel else 0; c.translate(k,0)
        rr(c,90,1420,900,120,20); fs(c,h('6b4229'),11); rr(c,420,1340,240,90,14); fs(c,h('23264f'),9)
        tele(c,540,800,920,1030,t if not gel else X['gel'],'ombre',"LE COUPABLE, C'EST…",z=1.12,roue_=1 if gel else None); c.restore(); c.save()
        popcorn(c,250,1880,1.75,t,0 if gel else .6); c.save(); c.translate(760,1740); c.rotate(-.25); rr(c,-150,-44,300,92,34); fs(c,h('3d4378'),10); ell(c,-95,0,24,24); fs(c,h(RED),6); [(ell(c,-30+k*48,0,15,15),fs(c,h('c9cdea'),4)) for k in range(4)]; c.restore()
    elif name in('canape','film'):
        ok=name=='film'; cam(c,620,1.06+.10*ez(u) if not ok else 1.05+.05*u,1000); maison(c,t); canape(c,620,0)
        m='happy' if ok else ('oh' if v<1.0 else 'det'); tr=0 if ok or v>1 else 4*sin(t*70)
        robot(c,620+tr,1400,1.5,t,m,('down','down') if v<1.0 and not ok else ('up','up'),(0,-.1))
        if ok: chaton(c,620,1400,1.5,t,.75,(0,.2))
        canape(c,620,1); popcorn(c,620,1440,1.15,t,1 if ok else 0)
        for i in range(9):
            q=(v*1.1+i/9)%1 if ok else v*1.3-.05*i
            if 0<q<1: A=(i-4)*85; grain(c,620+A*(.5+q),1210-(900*q-1000*q*q)*(.5 if ok else .65),1.15)
        c.restore(); c.save(); tablebasse(c); lueur(c,t,.16); post.append(lambda:hud(c,t,3 if ok else 0))
        if not ok: lab('NON, NON, NON !',470,92,RED,a+.95)
        else: lab('ENFIN !',1650,110,GR,a+.15,INK)
    elif name in('cherche','couloir'):
        if name=='cherche': x=700+760*ez(u*.95); n=0 if u<.55 else 1; m='oh'; s=1.5
        else: x=2760+620*ez(u); n=1 if u<.5 else 2; m='det'; s=1.5
        cam(c,x+90,1.04,980); maison(c,t); 
        if name=='cherche': canape(c,420,0); canape(c,420,1)
        j=abs(sin(v*11)); robot(c,x,1450-46*j,s,t,m,('down','up'),(.5,-.6),.07+.03*sin(v*11),n)
        for i in range(3): q=(v*2.6+i/3)%1; ell(c,x-130-150*q,1450-30*q,30*(1-q)+8,24*(1-q)+6); fs(c,(1,1,1,.5*(1-q)),0)
        c0=a+(b-a)*(.55 if name=='cherche' else .5); post.append(lambda:hud(c,t,n,(t-c0)/.25 if t>c0 else 1))
        if name=='cherche': lab('UNE BARRE !',470,100,'ffd24d',c0,INK)
        else: lab('ÇA CHAUFFE…',470,100,'ff9a3c',c0,INK)
    elif name=='chaise':
        cam(c,2060,1.12-.05*ez(v*4),930); maison(c,t); x=2060
        for q in(-1,1): c.rectangle(x+q*110-15,1180,30,310); fs(c,h('8a5a34'),8)
        rr(c,x-160,1150,320,46,16); fs(c,h('d49a5f'),9); robot(c,x,1154,1.25,t,'oh',('up','up'),(.5,-.9),.06*sin(t*9),1); post.append(lambda:hud(c,t,1)); lab('ICI ?',1640,110,'7a5fe0',a+.1)
    elif name=='envers':
        cam(c,1900,1.12-.05*ez(v*4),1010); maison(c,t); c.save(); c.translate(1900,845+6*sin(t*16)); c.rotate(pi+.07*sin(t*8)); bipo(c,0,0,1.4,t,'oh',('up','down'),hat=False,look=(0,-.5)); notif(c,0,0,1.4,t); c.restore()
        ell(c,1900,1465,190,20); fs(c,(0,0,.08,.3),0); tel(c,1900-165,1235,1.25,1,-.2); ell(c,1900-170,1238,27,27); fs(c,YL,8); post.append(lambda:hud(c,t,1)); lab('LÀ ?',1640,110,'7a5fe0',a+.1,rot=.03)
    elif name=='frigo':
        AT=X['atchoum']; z=t-AT; e=max(0,1-z*3) if z>0 else 0; cam(c,2600,1.10+.08*ez(u)+.1*e,960); c.translate(22*e*sin(t*90),0); maison(c,t,True); f=3*sin(t*75) if z<0 else 0
        for y in(560,): c.rectangle(2430,y+60,420,12); fs(c,h('e9f6ff'),5)
        for x_,cc in((2480,'ffd24d'),(2560,'ff8f7a'),(2800,'b9ee95')): rr(c,x_-30,540,60,80,12); fs(c,h(cc),6)
        robot(c,2640+f,1300,1.2,t,'oh' if z<0 else 'sad',('hip','up'),(.3,-.7) if z<0 else (0,.3),0,2 if z<0 else 0)
        for q in(-1,1): poly(c,[(2640+q*90-16,1060),(2640+q*90+16,1060),(2640+q*90,1115)]); fs(c,h('dff6ff'),5)
        frigo_porte(c,2640,t)
        for i in range(10): q=(t*.5+i*.1)%1; ell(c,2440+(i*137)%420,560+720*q,9,9); fs(c,(1,1,1,.8*(1-q)),0)
        if 0<z<.5:
            for i in range(14): A=i*.45; q=z/.5; ell(c,2640+520*q*cos(A),980+420*q*sin(A),16*(1-q)+4,16*(1-q)+4); fs(c,(.85,.95,1,1-q),0)
        post.append(lambda:hud(c,t,2 if z<0 else 0,(t-a)/.25 if z<0 else z/.2))
        if z<0: lab('NE BOUGE PLUS…',1640,92,'2f7fd6',a+.25)
        else: lab('ATCHOUM !',1640,130,RED,AT,rot=-.06)
    elif name in('chat','pousse','chaleur'):
        n=2 if name!='chat' else (2 if v<.35 else 1)
        if name=='chat': cam(c,3900,1.28+.22*ez((v-.9)/1.0),815-10*ez((v-.9)/1.0))
        elif name=='pousse': cam(c,3790,1.0+.06*u,960)
        else: cam(c,3790,1.05,950)
        maison(c,t); SA=X['saut']; q=cl((t-SA)/.42) if name=='chaleur' else 0; libre=q>.1
        boxi(c,3940,1008,1.15,libre,t); cx,cy=3940,925
        if name=='chat': chat(c,cx,cy,1.25,t,.5,(-.1,.1))
        elif name=='pousse':
            r=abs(sin(v*5)); robot(c,3530+14*r,1470,1.45,t,'det',('point','point'),(.9,-.2),.16+.05*r,None)
            c.save(); c.translate(cx,cy); c.transform(C.Matrix(1-.05*r,0,-.16*r,1+.05*r,0,0)); chat(c,0,0,1.15,t,.6,(-.7,.2)); c.restore()
            for q_ in(0,.33,.66): w=(v*1.5+q_)%1; ell(c,3440-90*w,830-120*w+200*w*w,12,17); fs(c,(.6,.87,1,1-w),4)
        else:
            ch=ez(v/.5); bx=3510; robot(c,bx,1470,1.45,t,'happy' if v<1.3 or q>=1 else 'oh',('hip','hip'),(.6,-.5),0,None,ch*(1-.5*q))
            for i in range(3): w=(v*.9+i/3)%1; c.set_source_rgba(1,.75,.3,ch*(1-w)*.7); c.set_line_width(12); c.new_path(); c.arc(bx,1470-122*1.45,130+330*w,-.35*pi,.1*pi); c.stroke()
            hx,hy=bx,1470-360*1.45; s_=1.15+(.9-1.15)*q; X_=cx+(hx-cx)*q; Y_=cy+(hy-cy)*q-60*sin(pi*q); sq=max(0,1-(t-SA-.42)*5) if q>=1 else 0
            c.save(); c.translate(X_,Y_); c.scale(1+.12*sq,1-.14*sq); chat(c,0,0,s_,t,.55 if v<.7 else .1 if q<1 else .8,(-.9,.3) if q<1 else (0,.2),1 if 0<q<1 else 0); c.restore()
            if q>=1: n=3
            elif 0<q: n=2
        if name=='chat':
            lab('IL EST ASSIS SUR LA BOX',1560,66,'1b2050',a+.95); 
        elif name=='pousse': lab('HNNNG !',1640,110,'ff9a3c',a+.25,INK)
        else: lab('BIEN CHAUD…',1640,96,'ff9a3c',a+.35,INK)
        post.append(lambda:hud(c,t,n,(t-a-.35)/.25 if name=='chat' and v>.35 else 1))
    elif name=='wifi':
        cam(c,3790,1.10+.05*u,950); maison(c,t); c.save(); c.translate(3940,900); c.rotate(t*.5)
        for i in range(12): c.rotate(pi/6); poly(c,[(0,0),(1800,-150),(1800,150)]); c.set_source_rgba(.75,1,.6,.17); c.fill()
        c.restore(); boxi(c,3940,1008,1.15,True,t); glow(c,3940,920,420,(.6,1,.5),.4); 
        for k in range(3): w=(v*1.2+k/3)%1; c.set_source_rgba(.85,1,.7,1-w); c.set_line_width(20); c.set_line_cap(1); c.new_path(); c.arc(3940,900,90+330*w,-.77*pi,-.23*pi); c.stroke()
        j=70*abs(sin(v*8)); robot(c,3510,1470-j,1.45,t,'happy',('up','up')); chaton(c,3510,1470-j-6,1.45,t,.8)
        for i in range(10): A=i*.63+t; spark(c,3790+430*cos(A),960+430*sin(A),26+12*sin(t*8+i),.9)
        post.append(lambda:hud(c,t,3,v/.3)); lab('WIFI !!!',1650,140,GR,a+.05,INK)
    elif name in('maj','boucle'):
        bo=name=='boucle'; z=t-X['maj']; on=bo or z>=0
        cam(c,620,1.5+(.10*ez(v/.5) if not bo else .12+.5*ez((v-.9)/1.1)),890 if not bo else 890+10*ez((v-.9)/1.1)); maison(c,t); canape(c,620,0)
        robot(c,620,1400,1.5,0 if on else t,'happy' if v<.3 and not bo else 'oh',('down','down'),(.8,-.9),0,ind=False)
        if not bo: chaton(c,620,1400,1.5,t,.7 if not on else .25,(0,.9) if on else (0,0))
        if on: ecran(c,620,1400,1.5,t,99 if bo else 1)
        else: notif(c,620,1400,1.5,t,1+1.1*back((v-.1)/.3))
        canape(c,620,1); popcorn(c,620,1440,1.15,t); c.restore(); c.save()
        if bo: c.set_source_rgba(.03,.03,.2,.28); c.paint()
        else: lueur(c,t,.14)
        if not bo and on: lab('MISE À JOUR DE BIPO',1640,76,'1a3fb0',X['maj'])
        if bo:
            def tag():
                p=back((v-.25)/.25)
                if p<=0 or v>1.75: return
                c.save(); c.translate(540,1640); c.scale(p,p); rr(c,-210,-46,420,92,40); fs(c,h('ffffff'),8); txt(c,'Abonne-toi ?',0,19,54,h('d8263c'),0); c.restore()
            post.append(tag)
    elif name=='fin':
        R=X['coupable']; Fi=X['fin']; grad(c,0,1330,h('352f78'),h('6b55ad')); [(c.rectangle(i*150,0,64,1330),fs(c,(1,1,1,.045),0)) for i in range(8)]; c.rectangle(0,1330,1080,700); fs(c,h('7a4a5c'),0); c.rectangle(-9,1312,1100,26); fs(c,h('f5eee2'),6)
        glow(c,540,560,900,(1,.5,.5),.35); rr(c,70,990,940,250,20); fs(c,h('6b4229'),11); rr(c,440,930,200,70,10); fs(c,h('23264f'),9)
        for q in(-1,1): rr(c,540+q*235-205,1030,410,170,14); fs(c,h('8a5a3c'),7)
        e=max(0,1-(t-R)*3) if t>R else 0; c.save(); c.translate(540,560); k=1+.05*e; c.scale(k,k); c.translate(-540,-560)
        tele(c,540,560,930,660,t,'revele' if t>=R else 'ombre',"LE COUPABLE, C'EST…" if t<R else 'LE CHAT !',ez((t-R)/.15)*(1-ez((t-R-.6)/.2)),z=.74,fin=max(0,(t-Fi)/.35) if t>Fi else 0,col=h('ffe066') if t>=R else (1,1,1),ty=.43); c.restore()
        robot(c,540,1730,1.2,0,'ok',('down','down'),ind=False); ecran(c,540,1730,1.2,t,1 if v<1.9 else 2); s_=ez((t-R-.15)/.12)*(1-ez((t-R-.9)/.2)); chaton(c,540,1730,1.2,t,.6 if t<R else .2,(.9,-.2) if t>R+.9 else (0,-.1),s_); lueur(c,t,.10)
    elif name=='retour':
        cam(c,3880,1.15+.06*u,900); maison(c,t); A=X['assis']; q=cl((t-A+.35)/.35); pose=q>=1; boxi(c,3940,1008,1.15,not pose,t); glow(c,3940,920,380,(.6,1,.5),0 if pose else .35)
        x=3420+180*ez(v/.4); X_=x+(3940-x)*q; Y_=1470+(925-1470)*q-240*sin(pi*q); sq=max(0,1-(t-A)*4) if pose else 0
        c.save(); c.translate(X_,Y_); c.scale(1+.14*sq,1-.18*sq); chat(c,0,0,1.15,t,.15 if not pose else .62,(.8,-.3) if not pose else (0,0),0); c.restore(); post.append(lambda:hud(c,t,0 if pose else 3,(t-A)/.25 if pose else 1))
        lab('POUF',1560,110,'6f7fb5',A)
    c.restore(); c.save(); vign(c); c.restore(); [f() for f in post]
    if name in('chaise','envers','frigo','pousse','wifi') and v<.07: c.set_source_rgba(1,1,1,.45*(1-v/.07)); c.paint()
if __name__=='__main__': main(frame)
