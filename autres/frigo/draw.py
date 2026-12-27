import cairocffi as C, math, cv2, numpy as np, sys, subprocess, os, random
from tl import *
W,H=1080,1920; INK=(.10,.07,.19); sin,cos,pi=math.sin,math.cos,math.pi
def h(s): return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
def cl(x,a=0,b=1): return max(a,min(b,x))
def ez(x): x=cl(x); return x*x*(3-2*x)
def back(x): x=cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def fs(c,f,lw=8,s=INK):
    c.set_source_rgba(*f)
    if lw: c.fill_preserve(); c.set_source_rgba(*s); c.set_line_width(lw); c.stroke()
    else: c.fill()
def ell(c,x,y,rx,ry): c.save(); c.translate(x,y); c.scale(max(rx,.1),max(ry,.1)); c.new_sub_path(); c.arc(0,0,1,0,2*pi); c.restore()
def rr(c,x,y,w,hh,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+hh-r,r,0,pi/2); c.arc(x+r,y+hh-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
def poly(c,p):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
def grad(c,y0,y1,a,b,x=0,w=W):
    g=C.LinearGradient(0,y0,0,y1); g.add_color_stop_rgba(0,*a,1); g.add_color_stop_rgba(1,*b,1); c.set_source(g); c.rectangle(x,y0,w,y1-y0); c.fill()
def limb(c,p,col,w,lw=8):
    c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,cc in((w+2*lw,INK),(w,col)):
        c.move_to(*p[0]); c.curve_to(*p[1],*p[2],*p[3]); c.set_line_width(ww); c.set_source_rgba(*cc); c.stroke()
def eyes(c,x,y,r,gap,t,look=(0,0),lid=0,brow=0,pup=.5,seed=0,wet=0,freeze=False):
    """lid 0 ouvert..1 fermé ; brow -1 triste, +1 fâché"""
    if not freeze and (t*1.0+seed*1.7)%3.1<.11: lid=1
    for s in(-1,1):
        ex=x+s*gap
        c.save(); ell(c,ex,y,r,r*1.12); c.clip_preserve(); c.set_source_rgb(1,1,1); c.fill()
        px,py=ex+look[0]*r*.42,y+look[1]*r*.42
        ell(c,px,py,r*pup,r*pup*1.1); fs(c,INK,0)
        ell(c,px-r*pup*.3,py-r*pup*.35,r*pup*.32,r*pup*.32); fs(c,(1,1,1),0)
        if wet: ell(c,px+r*pup*.3,py+r*pup*.4,r*pup*.22,r*pup*.22); fs(c,(1,1,1),0); ell(c,ex,y+r*1.25,r*1.1,r*.55); fs(c,(.6,.85,1,.8),0)
        if lid>0: c.rectangle(ex-r*1.2,y-r*1.3,r*2.4,r*2.6*lid); c.set_source_rgb(*eyes.lidc); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(max(4,r*.1)); c.stroke()
        c.restore(); ell(c,ex,y,r,r*1.12); c.set_source_rgb(*INK); c.set_line_width(max(4,r*.11)); c.stroke()
        if brow:
            c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(max(6,r*.24)); d=brow*r*.35
            c.move_to(ex-s*r*.8,y-r*1.45+d); c.line_to(ex+s*r*.8,y-r*1.45-d); c.stroke()
eyes.lidc=(.5,.5,.5)
def mou(c,x,y,w,o,mood=1):
    """mood 1 sourire, -1 triste, 0 plat"""
    c.set_line_cap(C.LINE_CAP_ROUND)
    if o>.08:
        hh=w*(.18+.75*o); c.save(); 
        c.new_sub_path(); rr(c,x-w*(.5-.1*o),y-hh*.4,w*(1-.2*o),hh,min(hh/2,w*.39)); c.clip_preserve(); c.set_source_rgb(.32,.05,.13); c.fill()
        ell(c,x,y+hh*.62,w*.32,hh*.3); fs(c,(.95,.42,.45),0)
        c.rectangle(x-w*.32,y-hh*.42,w*.64,hh*.17); fs(c,(1,1,1),0); c.restore()
        rr(c,x-w*(.5-.1*o),y-hh*.4,w*(1-.2*o),hh,min(hh/2,w*.39)); c.set_source_rgb(*INK); c.set_line_width(max(4,w*.065)); c.stroke()
    else:
        c.move_to(x-w*.4,y); c.curve_to(x-w*.2,y+mood*w*.28,x+w*.2,y+mood*w*.28,x+w*.4,y); c.set_source_rgb(*INK); c.set_line_width(max(5,w*.08)); c.stroke()
def txt(c,s,x,y,size,col=(1,1,1),out=14,al='c',bold=True):
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else 0); c.set_font_size(size)
    w=c.text_extents(s)[4]; x-= w/2 if al=='c' else 0
    c.set_line_join(C.LINE_JOIN_ROUND); c.move_to(x,y); c.text_path(s)
    if out: c.set_source_rgb(*INK); c.set_line_width(out); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill(); return w
# ---------- cuisine
def kitchen_bg(c,t):
    grad(c,-200,1130,h('1d2352'),h('46397f'),-300,1700)
    c.set_source_rgba(1,1,1,.035)
    for r in range(-1,13):
        for k in range(-3,12): rr(c,k*130+(r%2)*65-60,r*96-10,122,88,10)
    c.fill()
    # fenêtre
    rr(c,730,330,290,350,20); fs(c,h('0d1233'),0); c.save(); rr(c,730,330,290,350,20); c.clip()
    ell(c,915,440,58,58); fs(c,h('ffeeb0'),0); ell(c,942,424,50,50); fs(c,h('0d1233'),0)
    for i,(a,b) in enumerate([(770,400),(800,520),(850,610),(960,560),(980,640),(765,630)]): ell(c,a,b,4+1.5*sin(t*4+i),4+1.5*sin(t*4+i)); fs(c,(1,1,.85),0)
    c.restore(); rr(c,730,330,290,350,20); c.move_to(875,330); c.line_to(875,680); c.move_to(730,505); c.line_to(1020,505); c.set_source_rgb(*h('d9c3a5')); c.set_line_width(18); c.stroke()
    rr(c,712,672,326,28,8); fs(c,h('d9c3a5'),6)
    # sol
    grad(c,1130,2200,h('6a4a78'),h('2d2050'),-300,1700)
    c.set_source_rgba(1,1,1,.06)
    ys=[1130,1180,1260,1390,1600,1920,2300]
    for r in range(6):
        for k in range(-8,9):
            if (k+r)%2: continue
            f=lambda k,y:540+k*(110+(y-1130)*.32)
            poly(c,[(f(k,ys[r]),ys[r]),(f(k+1,ys[r]),ys[r]),(f(k+1,ys[r+1]),ys[r+1]),(f(k,ys[r+1]),ys[r+1])])
    c.fill(); c.rectangle(-300,1108,1700,26); fs(c,h('2b2050'),0)
def fridge(c,t,mood):
    X,Y,FW,FH=110,400,500,840; o=mouth('frigo',t); tk=talking('frigo',t)
    c.save(); ell(c,X+FW/2,Y+FH+22,310,30); fs(c,(0,0,0,.3),0)
    c.translate(X+FW/2,Y+FH); c.rotate(.018*sin(t*7)*(1 if tk else .25)); c.scale(1-.02*o,1+.025*o); c.translate(-X-FW/2,-Y-FH)
    col=h('58c9b9'); dk=h('3aa399')
    for x in(X+60,X+FW-110): rr(c,x,Y+FH-20,50,42,8); fs(c,h('2c3050'))
    # bras arrière
    a=sin(t*9)*(28 if tk else 5)
    up={'scared':-150,'angry':-60,'tired':90}[mood]
    limb(c,[(X+10,820),(X-70,860),(X-85,780+up/2),(X-30 if mood=='scared' else X-50,780+up+a)],col,34)
    ell(c,X-30 if mood=='scared' else X-50,780+up+a,34,34); fs(c,h('fff4d6'))
    rr(c,X,Y,FW,FH,70); fs(c,col,11)
    c.save(); rr(c,X,Y,FW,FH,70); c.clip(); c.rectangle(X+FW-60,Y,60,FH); fs(c,dk+(.7,),0); rr(c,X+34,Y+30,26,150,13); fs(c,(1,1,1,.45),0); rr(c,X+34,Y+270,26,240,13); fs(c,(1,1,1,.3),0)
    c.rectangle(X,Y+236,FW,9); fs(c,INK,0); c.restore()
    for y,l in((Y+130,84),(Y+275,170)): rr(c,X+FW-52,y,26,l,13); fs(c,h('f3f0ff'),7)
    # aimants
    c.save(); c.translate(X+115,Y+640); c.rotate(-.08); c.rectangle(0,0,150,120); fs(c,h('fffbe8'),6); ell(c,40,45,16,16); fs(c,h('ffc93c'),0); c.move_to(10,105); c.line_to(75,55); c.line_to(140,105); c.set_line_width(6); c.set_source_rgb(*h('ff6b6b')); c.stroke(); ell(c,75,4,13,13); fs(c,h('ff5a7a'),5); c.restore()
    ell(c,X+345,Y+660,24,24); fs(c,h('ffc93c'),6); rr(c,X+320,Y+725,56,40,10); fs(c,h('ff8a5c'),6)
    eyes.lidc=dk; cx=X+230
    lk={'scared':(.9,.1+.2*sin(t*20)*.3),'angry':(.95,0),'tired':(.7,.5)}[mood]
    eyes(c,cx,Y+140,66,88,t,lk,{'scared':0,'angry':.18,'tired':.45}[mood],{'scared':-1,'angry':1,'tired':-.5}[mood],{'scared':.34,'angry':.46,'tired':.48}[mood],0,freeze=mood=='scared')
    mou(c,cx,Y+355,170,o,-1)
    if mood=='scared':
        k=(t*1.3)%1; y=Y+70+k*130; c.move_to(X+22,y-26); c.curve_to(X+50,y+12,X+40,y+28,X+22,y+28); c.curve_to(X+4,y+28,X-6,y+12,X+22,y-26); fs(c,h('9be4ff'),5)
    # bras avant
    sx=X+FW-8
    if mood=='angry': P=[(sx,850),(sx+70,880),(sx+80,780+a),(sx+95,720+a)]
    elif mood=='scared': P=[(sx,840),(sx+90,850),(sx+80,740),(sx+25,640+a)]
    else: P=[(sx,850),(sx+50,880),(sx+50,940),(sx+20,1000+a*.4)]
    limb(c,P,col,34); ell(c,*P[3],36,36); fs(c,h('fff4d6')); c.restore()
SK=h('f2b98d')
def hair(c,x,y,s):
    p=[(-150,20),(-172,-60),(-135,-70),(-150,-140),(-90,-125),(-70,-195),(-20,-145),(30,-205),(55,-140),(115,-165),(110,-95),(165,-85),(150,20),(110,-40),(40,-65),(-30,-45),(-100,-50)]
    poly(c,[(x+a*s,y+b*s) for a,b in p]); c.set_line_join(C.LINE_JOIN_ROUND); fs(c,h('5b3420'),9*max(s,.7))
def kface(c,x,y,s,t,o,look=(0,0),lid=.42,mood=0):
    for q in(-1,1): ell(c,x+q*148*s,y+20*s,30*s,40*s); fs(c,SK,9*max(s,.7))
    rr(c,x-145*s,y-140*s,290*s,310*s,130*s); fs(c,SK,9*max(s,.7))
    hair(c,x,y-60*s,s)
    for q in(-1,1): ell(c,x+q*62*s,y+52*s,40*s,20*s); fs(c,h('c98d86')+(.75,),0)
    eyes.lidc=h('dd9f78'); eyes(c,x,y+10*s,42*s,62*s,t,look,lid,-.35,.42,2)
    c.move_to(x-6*s,y+48*s); c.curve_to(x+26*s,y+62*s,x+20*s,y+86*s,x-10*s,y+80*s); c.set_source_rgb(*INK); c.set_line_width(7*max(s,.7)); c.stroke()
    mou(c,x,y+118*s,92*s,o,mood)
    c.set_source_rgba(.35,.2,.15,.5)
    for i in range(9): ell(c,x+(i-4)*20*s,y+(156-abs(i-4)*2.2)*s,3*s,3*s)
    c.fill()
def kevin(c,x,t,walk,face=1):
    """corps entier, pieds à y=1262"""
    b=abs(sin(t*8))*14*walk; y=900-b; st=sin(t*8)*42*walk
    ell(c,x,1268,125,20); fs(c,(0,0,0,.3),0); P=h('4f7fe0')
    for q in(-1,1):
        fx=x+q*42+q*st; fy=1240-max(0,q*sin(t*8+1.3))*30*walk
        limb(c,[(x+q*38,1120-b),(x+q*40,1160),(fx,1180),(fx,fy-14)],P,56); rr(c,fx-58-(8 if face>0 else -8),fy-24,112,46,22); fs(c,h('ff8fa3'))
    rr(c,x-98,1000-b,196,170,46); fs(c,P)
    for a,bb in((-55,1055),(30,1040),(-10,1105),(60,1110),(-62,1135)): txt(c,'z',x+a,bb-b+8,34,(1,1,.75),0)
    c.save(); c.translate(x,y-20); c.scale(face,1); c.translate(-x,-y+20); kface(c,x,y-20,.82,t,0,(-.7,0) if 1 else 0,.42); c.restore()
    for q in(-1,1): limb(c,[(x+q*92,1030-b),(x+q*120,1070-b),(x+q*(118-20*walk)-40*walk,1100-b),(x+q*(118-20*walk)-60*walk,1120-b-20*walk)],P,40); ell(c,x+q*(118-20*walk)-60*walk,1130-b-20*walk,25,25); fs(c,SK)
# ---------- aliments (origine = base au centre)
def carotte(c,t,fz):
    o=mouth('carotte',t); tk=talking('carotte',t); c.save(); 
    if not fz: c.rotate(.04*sin(t*6)*(1.6 if tk else .5)); c.scale(1-.04*o,1+.05*o)
    for a in(-.55,-.2,.2,.55):
        c.save(); c.translate(0,-335); c.rotate(a+.05*sin(t*3+a)*(not fz)); c.move_to(0,20); c.curve_to(-38,-40,-26,-110,0,-135); c.curve_to(26,-110,38,-40,0,20); fs(c,h('4fbf5b')); c.restore()
    for q in(-1,1):
        ar=0 if fz else sin(t*10+q)*30*tk-40*tk
        limb(c,[(q*72,-190),(q*112,-170),(q*118,-140+ar),(q*108,-110+ar*1.6)],h('ff8c2e'),18,6)
    c.move_to(-92,-290); c.curve_to(-92,-380,92,-380,92,-290); c.curve_to(84,-140,50,-20,0,0); c.curve_to(-50,-20,-84,-140,-92,-290); fs(c,h('ff8c2e'),9)
    c.set_source_rgb(*h('d9661a')); c.set_line_width(7); c.set_line_cap(C.LINE_CAP_ROUND)
    for a,b,l in((-66,-150,34),(38,-118,28),(-34,-70,26)): c.move_to(a,b); c.line_to(a+l,b+4)
    c.stroke(); eyes.lidc=h('e87a20')
    eyes(c,0,-268,36,40,t,(0,0) if fz else (.3*sin(t*1.7),.1),0,0 if fz else (1 if tk else .4),.3 if fz else .5,1,freeze=fz); mou(c,0,-196,70,o,.7 if fz else -.4); c.restore()
def yaourt(c,t,fz):
    o=mouth('yaourt',t); tk=talking('yaourt',t); c.save()
    if not fz: c.rotate(.03*sin(t*2.2)); c.scale(1-.03*o,1+.04*o)
    poly(c,[(-112,-250),(112,-250),(88,0),(-88,0)]); c.set_line_join(C.LINE_JOIN_ROUND); fs(c,h('f7f3ff'),9)
    c.save(); poly(c,[(-112,-250),(112,-250),(88,0),(-88,0)]); c.clip(); c.rectangle(-120,-66,240,42); fs(c,h('ff7fa8'),0); c.restore()
    txt(c,'MARS',0,-34,30,(1,1,1),0)
    c.save(); c.translate(0,-252); c.rotate(-.05); rr(c,-128,-22,256,30,10); fs(c,h('c9ccd8'),8); c.move_to(108,-10); c.curve_to(150,-20,160,-60,130,-66); c.line_to(96,-20); fs(c,h('e4e6ee'),7); c.restore()
    # moisissure
    for a,b,r in((-78,-225,15),(-58,-236,11),(-92,-205,9),(66,-90,12)): ell(c,a,b,r,r); fs(c,h('7fb069'),5)
    if not fz:
        for i in(0,1,2):
            k=(t*.4+i/3)%1; c.move_to(-60+i*60,-290-k*90); c.curve_to(-40+i*60,-310-k*90,-80+i*60,-330-k*90,-60+i*60,-350-k*90); c.set_source_rgba(.6,.85,.4,.7*(1-k)); c.set_line_width(8); c.stroke()
    eyes.lidc=h('cfc6e0'); eyes(c,0,-178,34,46,t,(0,0) if fz else (0,.1),0 if fz else .4,0 if fz else -.7,.3 if fz else .42,2,freeze=fz)
    for q in(-1,1): c.move_to(q*46-24,-132); c.curve_to(q*46-10,-122,q*46+10,-122,q*46+24,-132); c.set_source_rgba(*INK,.5); c.set_line_width(5); c.stroke()
    mou(c,0,-100,66,o,.7 if fz else -.6); c.restore()
def fromage(c,t,fz,s=1,who='fromage',sad=False):
    o=mouth(who,t); tk=talking(who,t); c.save(); c.scale(s,s)
    if not fz: c.translate(5*sin(t*45)*tk,0); c.rotate(.03*sin(t*5)); c.scale(1-.04*o,1+.05*o)
    for q in(-1,1):
        if s==1 and not fz and tk: limb(c,[(q*110,-110),(q*160,-120),(q*160,-200),(q*120,-240+14*sin(t*22+q))],h('ffd23f'),18,6)
    poly(c,[(-128,0),(128,0),(128,-150),(70,-225),(-128,-175)]); c.set_line_join(C.LINE_JOIN_ROUND); fs(c,h('ffd23f'),9/max(s,.7))
    poly(c,[(-128,-175),(70,-225),(128,-150)]); fs(c,h('ffe68a'),7/max(s,.7))
    for a,b,r in((-98,-28,16),(98,-36,20),(100,-118,11),(-100,-132,12)): ell(c,a,b,r,r*.95); fs(c,h('e8ae1c'),4)
    eyes.lidc=h('eebb2a')
    if sad: eyes(c,0,-108,42,48,t,(-.2,-.35),0,-1,.66,5,wet=1,freeze=True)
    else: eyes(c,0,-108,36,44,t,(0,0) if fz else (.2*sin(t*2),0),0,0 if fz else -.9,.3 if (fz or tk) else .5,3 if s==1 else 4,freeze=fz)
    mou(c,0,-42,64,o,.7 if fz else (-.8 if (sad or tk or S['i3'][0]<t<doors[4][0]) else .4)); c.restore()
def pizza(c,t,fz,gloom=0):
    o=mouth('pizza',t); tk=talking('pizza',t); c.save()
    if not fz: c.rotate(.05*sin(t*7)*(1-gloom)); c.scale(1-.04*o,1+.05*o)
    c.move_to(-125,-285); c.line_to(0,0); c.line_to(125,-285); c.close_path(); c.set_line_join(C.LINE_JOIN_ROUND); fs(c,h('ffcf4d'),9)
    for a,b in((-70,-215),(-20,-95)): c.move_to(a,b); c.curve_to(a,b+50,a+26,b+50,a+26,b); fs(c,h('ffe08a'),0)
    for a,b,r in((-72,-248,22),(70,-250,24),(8,-60,17)): ell(c,a,b,r,r); fs(c,h('e2503f'),6)
    rr(c,-150,-335,300,62,31); fs(c,h('d98f45'),9); rr(c,-120,-322,120,14,7); fs(c,(1,1,1,.3),0)
    eyes.lidc=h('e8b63a'); eyes(c,0,-205,36,40,t,(-.6*gloom,0),0,-gloom,.5-.18*gloom,6,freeze=fz); mou(c,0,-135,72,o,1-1.8*gloom); c.restore()
# ---------- intérieur du frigo
def inside(c,t,name):
    op=door(t)
    c.set_source_rgb(*[(a+(b-a)*op)*.92 for a,b in zip(h('5877ad'),h('d8ecfb'))]); c.paint()
    # fond : porte fermée ou cuisine
    bx,by,bw,bh=120,200,840,1000
    c.save(); rr(c,bx,by,bw,bh,40); c.clip()
    grad(c,by,by+bh,h('2a2a66'),h('5a4690'),bx,bw)
    if op>0:
        n=[k for k,(a,b) in enumerate(doors) if a-.01<=t<=b+.01]; n=n[0] if n else 0
        s=1.25+(.22*(n) if 1<=n<=3 else 0)+.03*sin(t*2); o=mouth('kevin',t)
        a0=doors[n][0]; yy=555+ (1-back((t-a0)/.3))*120
        rr(c,540-230*s,yy+190*s,460*s,600,90); fs(c,h('4f7fe0'),11)
        lk=(.8*sin((t-a0)*3.2),.35) if not talking('kevin',t) else (0,.3)
        if name=='i4': lk=(.2,.6)
        kface(c,540,yy,s,t,o,lk,.42,1 if name=='i4' else -.3)
    # porte qui pivote
    w=bw*(1-op)
    if w>2:
        c.save(); c.translate(bx,0); c.scale(max(w/bw,.001),1); c.rectangle(0,by,bw,bh); fs(c,h('3f5c94'),0)
        rr(c,50,by+50,bw-100,bh-100,40); fs(c,h('4a6aa6'),8,h('2b4377'))
        for y in(by+290,by+620):
            for x,ww,hh,cc in((150,80,170,'5d8f7a'),(300,100,120,'8a6a9a'),(520,76,190,'8f5c66'),(660,96,130,'6b86a8')): rr(c,x,y-hh,ww,hh+20,18); fs(c,h(cc),6,h('2b4377'))
            rr(c,80,y-30,bw-160,80,18); fs(c,h('5d7fbd')+(.93,),7,h('2b4377'))
        c.restore()
    c.restore(); rr(c,bx,by,bw,bh,40); c.set_source_rgb(*h('dfeaf8')); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*h('8fb0d8')); c.set_line_width(8); c.stroke()
    # parois et clayettes
    lit=tuple(a+(b-a)*op for a,b in zip(h('5877ad'),h('d8ecfb')))
    for q in(0,1):
        X=lambda v:v if q==0 else W-v
        poly(c,[(X(-300),-200),(X(bx-14),by-14),(X(bx-14),1290),(X(-300),2100)]); fs(c,lit,0)
    poly(c,[(-300,-200),(W+300,-200),(W-bx+14,by-14),(bx-14,by-14)]); fs(c,tuple(v*.92 for v in lit),0)
    ell(c,540,120,90,24); fs(c,(1,1,.8) if op>.3 else h('54659a'),7)
    poly(c,[(bx-60,1150),(W-bx+60,1150),(W+300,1330),(-300,1330)]); fs(c,tuple(.75*v+.2 for v in lit)+(1,),0)
    c.rectangle(-300,1330,1700,34); fs(c,tuple(v*.75 for v in lit),0); c.rectangle(-300,1364,1700,900); fs(c,tuple(v*.5 for v in lit),0)
    dr=lambda f:tuple(v*f for v in lit)
    for x in(40,560):
        rr(c,x,1392,480,700,46); fs(c,dr(.66),8,h('2b3b6b')); rr(c,x+30,1590,420,500,40); fs(c,dr(.8),6,h('2b3b6b'))
        for i,(a,b,q) in enumerate(((110,1720,60),(235,1700,68),(360,1725,58),(170,1840,62),(300,1840,64))): ell(c,x+a,b,q,q); fs(c,h(('e2604f','7cc05a')[x>500])+(.55,),0)
        rr(c,x+150,1545,180,34,17); fs(c,h('f3f6ff'),7)
    # personnages
    fz=op>.02; k=.92
    if name=='i4': pos=dict(ca=(120,.8),ya=(330,.85),pz=(575,.95),pe=(765,1),fr=(940,.8))
    else: pos=dict(ca=(165,k),ya=(420,.98),fr=(715,k),pe=(945,1))
    def put(key,f,y=1262,rot=0):
        x,s=pos[key]; ell(c,x,1264,115*s*(.55 if key=='pe' else 1),16); fs(c,(0,0,.1,.25),0)
        c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); f(); c.restore()
    jump=lambda i:0 if fz else -abs(sin(t*14+i))*16*(name in('i1',) and t<doors[0][0])
    put('ca',lambda:carotte(c,t,fz),1262+jump(0)); put('ya',lambda:yaourt(c,t,fz),1262+jump(1))
    put('fr',lambda:fromage(c,t,fz),1262+jump(2))
    sadp=name=='i3' and t>lines['m1'][1]+.1 and not fz
    if name=='i4':
        l=land; tt=t-l; y=1262 if tt>0 else 1262-900*(1-ez((t-l+.35)/.35))
        if t>l-.35:
            sq=.25*math.exp(-6*tt)*cos(tt*22) if tt>0 else -.1; g=ez((t-lines['y2'][1]+.6)/.5)
            put('pz',lambda:(c.scale(1+sq,1-sq),pizza(c,t,False if tt>.8 or 1 else fz,g)),y)
    put('pe',lambda:fromage(c,t,fz,.5,'petit',sadp),1262+jump(3))
    # ombre / lumière
    if op<1: c.set_source_rgba(.05,.05,.25,.13*(1-op)); c.paint()
    if op>0:
        g=C.RadialGradient(540,120,30,540,300,1300); g.add_color_stop_rgba(0,1,1,.85,.17*op); g.add_color_stop_rgba(1,1,1,.8,0); c.set_source(g); c.paint()
def cam(c,z,fx,fy,dx=0,dy=0):
    # place (fx,fy) vers le centre-haut selon le zoom
    k=(z-1); tx=540; ty=820
    c.translate(tx*(1 if z>1 else 0)+ (0 if z>1 else 0)+dx,ty*(1 if z>1 else 0)+dy)
    if z>1: 
        m=min(1,k/.35); c.scale(z,z); c.translate(-(tx+(fx-tx)*m),-(ty+(fy-ty)*m))
def camera(c,t,name):
    a,b=S[name]; z,fx,fy=1,540,820; sh=0
    def foc(i,Z,x,y,pre=.12,push=.0,hold=0):
        nonlocal z,fx,fy
        s,e=lines[i]
        if s-pre<=t<e+hold: z=1+(Z-1)*ez((t-s+pre)/.22)+push*(t-s+pre)/(e-s); fx,fy=x,y
    if name=='i1':
        foc('c2',1.45,300,1010,.3,.08); foc('y1',1.4,430,1080,.25,.45,.65)
        if t<doors[0][0]: sh=5
    if name=='i2':
        if t<doors[3][1]+.1: pass
    if name=='i3':
        foc('m1',1.3,700,1080,.1,.12,.15); foc('p1',2.0,880,1120,.2,.2,.7)
        if t>doors[4][1]+.25: z=1+.1*(t-doors[4][1]-.25); fx,fy=540,900
    if name=='i4':
        foc('z1',1.3,575,1040,.15,.05); foc('y2',1.35,470,1080,.25,.08,0)
        if t>lines['y2'][1]: z=1.35+.35*ez((t-lines['y2'][1])/.5); fx,fy=575,1060
        if 0<t-land<.3: sh=14*(1-(t-land)/.3)
    if name[0]=='k': z=1+.05*(t-a)/(b-a); fx,fy=560,800
    for q,e in enumerate(doors):
        if 0<t-e[1]<.2: sh=16*(1-(t-e[1])/.2)
    cam(c,max(z,1.0001),fx,fy,sh*sin(t*97),sh*cos(t*83))
WC=dict(frigo='7df0dd',kevin='9cc4ff',carotte='ffb36b',yaourt='ffb3d0',fromage='ffe066',petit='ffe066',pizza='ff9d80')
def caps(c,t):
    for i,(a,b) in lines.items():
        if not a-.02<=t<b+.12: continue
        ws=V[i]['text'].replace(' ?','\u00a0?').replace(' !','\u00a0!').split(' ')
        wt=[len(w)+1.5+(3 if w[-1] in '.!?' else 0) for w in ws]; tot=sum(wt); g=[];cur=[];acc=0
        for w,k in zip(ws,wt):
            cur.append((w,a+(b-a)*acc/tot)); acc+=k
            if w[-1] in '.!?' or sum(len(q[0])+1 for q in cur)>=17: g.append(cur); cur=[]
        if cur: g.append(cur)
        now=[q for q in g if q[0][1]<=t+.03] or [g[0]]; q=now[-1]; size=78
        c.select_font_face('Poppins',0,1); c.set_font_size(size); sp=22
        w=[c.text_extents(x[0])[4] for x in q]; T=sum(w)+sp*(len(w)-1)
        c.save(); c.translate(540,1450); p=.85+.15*back((t-q[0][1])/.16); p*=min(1,960/T); c.scale(p,p); x=-T/2
        last=max([k for k,x_ in enumerate(q) if x_[1]<=t+.03] or [0])
        for k,(ww,_) in enumerate(q): txt(c,ww,x,0,size,h(WC[V[i]['who']]) if k==last else (1,1,1),20,'l'); x+=w[k]+sp
        c.restore(); return
def frame(c,t,kind,name):
    a,b=S[name]; u=(t-a)/(b-a); c.save()
    if kind=='K':
        camera(c,t,name); kitchen_bg(c,t)
        mood={'k1':'scared','k2':'angry','k3':'tired','k4':'scared'}[name]
        kx={'k1':1230-400*ez(u*1.05),'k2':830+ (80*ez(u*2.2) if u<.45 else 80-80*ez((u-.45)*2.4)),'k3':830,'k4':1420-190*u}[name]
        w={'k1':1 if u<.93 else 0,'k2':1 if u<.86 else 0,'k3':0,'k4':1}[name]
        kevin(c,kx,t,w,-1 if name=='k2' and u<.42 else 1); fridge(c,t,mood)
    elif kind=='I': camera(c,t,name); inside(c,t,name)
    else:
        grad(c,0,H,h('ffcf4d'),h('ff8a5c'))
        c.set_source_rgba(1,1,1,.16)
        for k in range(12):
            an=k*pi/6+t*.25; c.move_to(540,860); c.line_to(540+1500*cos(an),860+1500*sin(an)); c.line_to(540+1500*cos(an+.26),860+1500*sin(an+.26)); c.close_path()
        c.fill(); p=back((t-a)/.3); c.translate(540,860); c.rotate(-.05); c.scale(p,p)
        txt(c,'20 MINUTES',0,-20,140,(1,1,1),30); txt(c,'PLUS TARD...',0,120,116,h('fff1a8'),28)
    c.restore()
    if name=='k1':
        s=1; c.save(); c.translate(540,262); c.rotate(-.025); c.scale(s,s); c.set_font_size(72); rr(c,-455,-72,910,122,34); fs(c,h('ffd23f'),10); txt(c,'TON FRIGO À 3H DU MAT',0,14,68,INK,0); c.restore()
    caps(c,t)
def img(t,kind,name):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); frame(c,t,kind,name); s.flush()
    return cv2.cvtColor(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
if __name__=='__main__':
    if sys.argv[1]=='still':
        L=[]
        for x in sys.argv[3:]:
            t=float(x); k=[s for s in shots if s[2]/FPS<=t<s[3]/FPS][0]; L.append(cv2.resize(img(t,k[0],k[1]),(540,960),interpolation=cv2.INTER_AREA))
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.hstack(L),cv2.COLOR_RGB2BGR))
    else:
        for kind,name,a,b in shots:
            if name not in sys.argv[2:]: continue
            p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p out/{name}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
            for f in range(a,b): p.stdin.write(img(f/FPS,kind,name).tobytes())
            p.stdin.close(); assert p.wait()==0; os.rename(f'out/{name}.tmp.mp4',f'out/{name}.mp4')
