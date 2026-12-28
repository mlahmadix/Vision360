"""Moteur Bipo : personnages, décors, sous-titres, rendu. API résumée dans GUIDE.md : inutile de relire ce fichier."""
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

YL=h('ffd24d'); CY=h('7fe3f7'); NV=h('14183f'); BL=h('5b6aa8')
def spark(c,x,y,r,a=1,col=(1,.95,.6)):
    c.save(); c.translate(x,y); 
    for k in range(8):
        q=r if k%2==0 else r*.28; (c.move_to if k==0 else c.line_to)(q*cos(k*pi/4),q*sin(k*pi/4))
    c.close_path(); c.set_source_rgba(*col,a); c.fill(); c.restore()
def glow(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.arc(x,y,r,0,2*pi); c.fill()
# ---- Bipo : pieds en y=0
def bipo(c,x,y,s,t,mood='ok',arm=('down','down'),hat=True,lou=False,charge=0,look=(.2,-.1),lean=0,dust=False):
    o=mouth('bipo',t); tk=talking('bipo',t)
    ell(c,x,y+2,105*s,14*s); fs(c,(0,0,.08,.35),0)
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(lean+.02*sin(t*6)*(1.5 if tk else .5)); L=6
    for q in(-1,1):
        c.rectangle(q*38-11,-58,22,44); fs(c,BL,L); c.new_path(); c.arc(q*40,-4,34,pi,2*pi); c.close_path(); fs(c,YL,L)
    def armd(q,k):
        a=sin(t*9)*8*(1 if tk else .3)
        P={'down':[(q*74,-165),(q*110,-150),(q*118,-120),(q*108,-85+a)],'up':[(q*74,-165),(q*105,-190),(q*118,-240),(q*122,-285+a)],
           'point':[(q*74,-165),(q*110,-160),(q*140,-190),(q*172,-205+a)],'hip':[(q*74,-165),(q*125,-160),(q*115,-115),(q*70,-105)],'head':[(q*74,-165),(q*125,-180),(q*135,-240),(q*108,-280+a)]}[k]
        limb(c,P,BL,17,L); return P[3]
    hands=[armd(-1,arm[0]),armd(1,arm[1])]
    rr(c,-82,-198,164,150,46); g=C.LinearGradient(-60,-198,70,-50); g.add_color_stop_rgb(0,*h('f57c62')); g.add_color_stop_rgb(1,*h('ee4f5e')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(L); c.stroke()
    if charge: glow(c,0,-122,150,(1,.92,.45),.75*charge*(.85+.15*sin(t*10)))
    rr(c,-46,-156,92,68,16); fs(c,tuple(a+(b-a)*charge for a,b in zip(h('fdf0d5'),(1,.96,.5))),L)
    c.move_to(0,-100); c.curve_to(-34,-122,-18,-146,0,-130); c.curve_to(18,-146,34,-122,0,-100); fs(c,h('f7536a'),0)
    # tête
    c.save(); c.translate(0,-205); c.rotate(.03*sin(t*4)); c.translate(0,205)
    if not hat: c.move_to(6,-360); c.line_to(18,-415); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); ell(c,18,-425,19,19); fs(c,h('ffe45c'),L)
    for q in(-1,1): rr(c,q*112-13,-320,26,60,10); fs(c,YL,L)
    rr(c,-109,-365,218,162,56); g=C.LinearGradient(-60,-365,70,-205); g.add_color_stop_rgb(0,*h('f98a6b')); g.add_color_stop_rgb(1,*h('ee5560')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(L); c.stroke()
    rr(c,-66,-358,70,10,5); fs(c,(1,1,1,.35),0)
    rr(c,-90,-342,180,118,46); fs(c,NV,L)
    bl=(t%2.7)<.1
    for q in(-1,1):
        ex=q*37; ey=-296
        if mood=='happy' or bl:
            c.set_source_rgb(*CY); c.set_line_width(8); c.set_line_cap(C.LINE_CAP_ROUND); c.new_path(); c.arc(ex,ey+10,16,pi*1.1,pi*1.9); c.stroke(); continue
        r=20*(1.25 if mood=='oh' else 1); ell(c,ex,ey,r*.95,r*1.15); fs(c,CY,0)
        pr=.34 if mood=='oh' else .48; ell(c,ex+look[0]*9,ey+look[1]*10,r*pr,r*pr*1.1); fs(c,NV,0); ell(c,ex+look[0]*9-3,ey+look[1]*10-4,3.4,3.4); fs(c,(1,1,1),0)
        if mood=='det':
            poly(c,[(ex-30,ey-40),(ex+30,ey-40),(ex+30,ey-(4 if q>0 else 20)+(-10 if q>0 else 14)),(ex-30,ey-(20 if q>0 else 4)+(14 if q>0 else -10))]); fs(c,NV,0)
        if mood=='sad': poly(c,[(ex-30,ey-40),(ex+30,ey-40),(ex+30,ey+(-2 if q>0 else -20)),(ex-30,ey+(-20 if q>0 else -2))]); fs(c,NV,0)
    c.set_source_rgb(*CY); c.set_line_cap(C.LINE_CAP_ROUND)
    if o>.08: rr(c,-17,-262,34,8+26*o,min(4+13*o,16)); fs(c,CY,0)
    elif mood=='oh': ell(c,0,-250,8,10); fs(c,CY,0)
    else:
        c.move_to(-17,-256); d={'sad':-14,'det':0}.get(mood,14); c.curve_to(-8,-256+d,8,-256+d,17,-256); c.set_line_width(7); c.stroke()
    # indice : poussière de lune
    if dust:
        for i,(a,b,r) in enumerate(((58,-238,9),(74,-250,6),(46,-228,5),(52,-182,7))):
            ell(c,a,b,r,r*.85); fs(c,h('ffeb8a'),2.5)
            if charge: glow(c,a,b,34,(1,.95,.5),.9*charge)
        spark(c,62,-240,9+7*abs(sin(t*2.6)),.9)
    if hat:
        c.move_to(-112,-344); c.curve_to(-60,-366,60,-366,112,-344); c.curve_to(128,-330,60,-338,0,-342); c.curve_to(-60,-338,-128,-330,-112,-344); fs(c,h('8a5a34'),L)
        c.move_to(-82,-352); c.curve_to(-80,-440,80,-440,82,-352); c.curve_to(40,-362,-40,-362,-82,-352); fs(c,h('b27a47'),L)
        c.move_to(-79,-368); c.curve_to(-40,-380,40,-380,79,-368); c.set_source_rgb(*h('5d3a20')); c.set_line_width(12); c.stroke()
        c.move_to(4,-416); c.line_to(12,-446); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); ell(c,14,-456,17,17); fs(c,h('ffe45c'),L)
    c.restore()
    for i,p in enumerate(hands):
        if lou and i==1:
            c.save(); c.translate(*p); c.rotate(.35+.1*sin(t*3)); c.move_to(0,20); c.line_to(0,-46); c.set_source_rgb(*INK); c.set_line_width(22); c.stroke_preserve(); c.set_source_rgb(*h('8a5a34')); c.set_line_width(12); c.stroke()
            ell(c,0,-92,48,48); fs(c,(.7,.93,1,.45),0); ell(c,0,-92,48,48); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*YL); c.set_line_width(9); c.stroke()
            c.new_path(); c.arc(0,-92,32,pi*1.05,pi*1.4); c.set_source_rgba(1,1,1,.9); c.set_line_width(7); c.stroke(); c.restore()
        ell(c,*p,21,21); fs(c,YL,L)
    c.restore()
def lids(col): eyes.lidc=h(col)
def souris(c,x,y,s,t,sil=0,scared=0,bond=0):
    o=mouth('souris',t); tk=talking('souris',t); ell(c,x,y,100*s,13*s); fs(c,(0,0,.08,.3*(1-bond)),0)
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(.03*sin(t*7)*(2 if tk else .6)); g=h('a9a4c9')
    c.move_to(60,-30); c.curve_to(150,-10,150,-120,190,-90+12*sin(t*4)); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*h('f2a0b5')); c.set_line_width(12); c.stroke()
    for q in(-1,1): ell(c,q*40,-10,34,16); fs(c,h('f2a0b5'),6)
    c.move_to(-88,-20); c.curve_to(-100,-150,100,-150,88,-20); c.curve_to(60,4,-60,4,-88,-20); fs(c,g,7); ell(c,0,-50,50,42); fs(c,h('ddd9ef'),0)
    for q in(-1,1):
        ell(c,q*92,-268,58,60); fs(c,g,7); ell(c,q*92,-264,36,38); fs(c,h('f2a0b5'),0)
        a=0 if not tk else 26*sin(t*13+q); limb(c,[(q*70,-98),(q*105,-95),(q*112,-120),(q*90,-140-a*.6 if tk else -90)],g,15,6)
    ell(c,0,-190,108,88); fs(c,g,7)
    lids('8d88b0'); eyes(c,0,-208,30,40,t,(-.5*(1-bond),-.2),0,-1 if not bond else 0,.42 if scared or tk else .55,3,freeze=bool(bond))
    ell(c,0,-168,14,10); fs(c,h('f2708f'),5)
    for q in(-1,1):
        for k in(-1,0,1): c.move_to(q*34,-160+k*6); c.line_to(q*104,-166+k*18); 
    c.set_source_rgba(*INK,.7); c.set_line_width(3.5); c.stroke()
    O=max(o,.9*bond); mou(c,0,-138,54,O,.6)
    for q in(-1,1): rr(c,q*7-7,-148,14,17,4); fs(c,(1,1,1),3.5)
    for a,b,r in((-34,-128,7),(30,-122,6),(-20,-114,5),(22,-104,5)): ell(c,a,b,r,r); fs(c,h('ffc93c'),2.5)
    c.restore()
def hibou(c,x,y,s,t,look=(0,0)):
    o=mouth('hibou',t); tk=talking('hibou',t); ell(c,x,y,110*s,14*s); fs(c,(0,0,.08,.3),0)
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(.015*sin(t*2.5)); b=h('9a6a48')
    for q in(-1,1):
        for k in(-1,0,1): ell(c,q*42+k*15,-8,9,15); fs(c,YL,5)
    c.move_to(-120,-120); c.curve_to(-140,-330,-90,-370,-112,-425); c.curve_to(-60,-385,60,-385,112,-425); c.curve_to(90,-370,140,-330,120,-120); c.curve_to(110,5,-110,5,-120,-120); fs(c,b,7)
    ell(c,0,-105,76,88); fs(c,h('e9cfa6'),0); c.set_source_rgb(*h('b98d5e')); c.set_line_width(6); c.set_line_cap(1)
    for r,n in((-150,3),(-112,4),(-74,3)):
        for k in range(n): X=(k-(n-1)/2)*34; c.move_to(X-10,r); c.line_to(X,r+10); c.line_to(X+10,r)
    c.stroke()
    for q in(-1,1):
        c.save(); c.translate(q*112,-215); c.rotate(q*(-.12-.5*tk*abs(sin(t*4)))); c.move_to(0,0); c.curve_to(q*52,60,q*30,150,-q*4,165); c.curve_to(-q*22,110,-q*20,40,0,0); fs(c,h('7a4f33'),6); c.restore()
        ell(c,q*50,-285,62,62); fs(c,h('e9cfa6'),0)
    lids('b98d5e'); eyes(c,0,-285,46,50,t,look,.22,.3,.46,1)
    for q in(-1,1): ell(c,q*50,-285,46,51.5); c.set_source_rgb(*h('ffc23c')); c.set_line_width(7); c.stroke()
    j=o*20; poly(c,[(-17,-240+j*.4),(17,-240+j*.4),(0,-212+j)]); fs(c,h('d9822b'),5); poly(c,[(-20,-252),(20,-252),(0,-222)]); fs(c,h('ffac3c'),5); c.restore()
def monstre(c,x,y,s,t,look=(-.4,-.1),leaf=True,arm='up'):
    o=mouth('monstre',t); tk=talking('monstre',t); ell(c,x,y,150*s,18*s); fs(c,(0,0,.08,.3),0)
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(.02*sin(t*5)*(1.6 if tk else .6)); g=h('4cc9c0'); d=h('2f9d99')
    for q in(-1,1):
        c.move_to(q*52,-350); c.curve_to(q*70,-400,q*84,-430,q*98,-444); c.curve_to(q*125,-410,q*134,-370,q*128,-310); c.close_path(); fs(c,h('fbdca0'),8)
        ell(c,q*72,-18,54,26); fs(c,d,8)
    pts=[]
    for k in range(44):
        a=k*2*pi/44; r=1 if k%2 else 1.11; pts.append((160*r*cos(a),-195+188*r*sin(a)*(.95 if sin(a)>0 else 1)))
    poly(c,pts); c.set_line_join(0); fs(c,g,8); ell(c,0,-125,100,90); fs(c,h('d7f7ee'),0)
    for q in(-1,1): ell(c,q*112,-182,22,15); fs(c,(.75,.55,.65,.55),0)
    a=14*sin(t*8)*(1 if tk else .3)
    limb(c,[(-140,-175),(-190,-190),(-215,-150),(-185,-125+a)],g,32,8); ell(c,-185,-125+a,30,30); fs(c,d,8)
    ph=(205,-330+a) if arm=='up' else (190,-120-a); limb(c,[(140,-180),(190,-190),(212,-250 if arm=='up' else -150),ph],g,32,8)
    if leaf:
        c.save(); c.translate(ph[0],ph[1]-20); c.rotate(.2); 
        for rr_,cc in((62,'5cb85a'),(44,'86d66f'),(24,'b9ee95')):
            for k in range(7): ell(c,rr_*.55*cos(k*.9),-34+rr_*.55*sin(k*.9),rr_*.55,rr_*.5); fs(c,h(cc),5 if rr_==62 else 0)
        c.restore()
    ell(c,*ph,32,32); fs(c,d,8)
    for q in(-1,1):
        ell(c,q*60,-245,50,55); fs(c,h('b8f27c'),8); X,Y=q*60+look[0]*16,-245+look[1]*16; ell(c,X,Y,28,31); fs(c,INK,0); ell(c,X-9,Y-11,10,10); fs(c,(1,1,1),0)
        if (t+1.1)%3<.1: ell(c,q*60,-245,50,55); fs(c,g,8)
    if o>.08:
        mou(c,0,-172,96,o,1)
    else: c.new_path(); c.move_to(-46,-178); c.line_to(46,-178); c.curve_to(40,-128,-40,-128,-46,-178); fs(c,h('6d2338'),7)
    poly(c,[(14,-172),(34,-172),(25,-150)]); fs(c,(1,1,1),4); c.restore()
# ---- Lune
def ours(c,x,y,s,t,ronfle=0,lid=1,arm='down'):
    """Le narrateur : ours détective endormi. ronfle 0..1 gonfle le ventre et la bulle ; lid 1 = yeux fermés"""
    o=mouth('narr',t); tk=talking('narr',t); g=h('8a5a3c'); d=h('6b4229'); m=h('e3b98a')
    c.save(); c.translate(x,y); c.scale(s,s); b=1+.07*ronfle
    for q in(-1,1): ell(c,q*95,-20,62,36); fs(c,d,8); ell(c,q*95,-16,30,18); fs(c,m,0)
    ell(c,0,-150,165*b,150*b); fs(c,g,8); ell(c,0,-135,108*b,105*b); fs(c,m,0)
    a=12*sin(t*8)*tk
    for q in(-1,1):
        P=[(q*140,-225),(q*205,-200),(q*190,-130),(q*110,-110+a*q)] if arm=='down' or q<0 else [(140,-225),(215,-240),(235,-290),(215,-330+a)]
        limb(c,P,g,46,8); ell(c,*P[3],34,32); fs(c,d,8)
    c.translate(0,-275); c.rotate(.05*sin(t*2)+(.1 if lid>.9 and not tk else 0)); c.translate(0,-85)
    for q in(-1,1): ell(c,q*112,-78,44,44); fs(c,g,8); ell(c,q*112,-74,22,22); fs(c,m,0)
    ell(c,0,0,150,128); fs(c,g,8); ell(c,0,42,86,64); fs(c,m,6)
    if lid>.9:
        c.set_line_cap(1); c.set_line_width(11); c.set_source_rgb(*INK)
        for q in(-1,1): c.new_sub_path(); c.arc(q*62,-28,30,.15*pi,.85*pi)
        c.stroke()
    else: lids('6b4229'); eyes(c,0,-28,32,60,t,(0,.1),lid,.2,.5,3)
    mou(c,0,72,70,max(o,ronfle*.75),1)
    for q in(-1,1): c.move_to(0,34); c.curve_to(q*40,22,q*80,30,q*104,66); c.curve_to(q*70,70,q*24,70,0,46); c.close_path(); fs(c,d,6)
    ell(c,0,14,30,21); fs(c,INK,0); ell(c,-9,7,8,5); fs(c,(1,1,1,.8),0)
    c.move_to(-92,-104); c.curve_to(-88,-215,-30,-212,0,-192); c.curve_to(30,-212,88,-215,92,-104); c.close_path(); fs(c,h('b7834f'),8)
    c.rectangle(-93,-128,186,28); fs(c,h('ff5f6d'),6); ell(c,0,-98,168,24); fs(c,h('b7834f'),8); c.restore()
def chat(c,x,y,s,t,lid=.45,look=(0,0),surpris=0,queue=1):
    """Chat gris-bleu snob, assis. lid 0 ouvert..1 fermé ; surpris 0..1 dresse les oreilles et ouvre grand les yeux"""
    o=mouth('chat',t); g=h('6f7fb5'); d=h('55639a'); m=h('f3ecff'); ell(c,x,y,150*s,17*s); fs(c,(0,0,.08,.3),0)
    c.save(); c.translate(x,y); c.scale(s,s)
    if queue: a=26*sin(t*2.2); limb(c,[(95,-30),(230,-10),(225,-130),(190+a,-185)],g,34,8)
    c.move_to(-128,-14); c.curve_to(-150,-190,-80,-270,0,-270); c.curve_to(80,-270,150,-190,128,-14); c.curve_to(90,8,-90,8,-128,-14); fs(c,g,8); ell(c,0,-95,66,88); fs(c,m,0)
    for q in(-1,1): ell(c,q*48,-14,44,24); fs(c,m,7)
    c.translate(0,-300-14*surpris); c.rotate(.02*sin(t*1.7))
    for q in(-1,1):
        k=18*surpris; poly(c,[(q*142,-30),(q*(128-k*.4),-158-k),(q*38,-98)]); fs(c,g,8); poly(c,[(q*120,-62),(q*(116-k*.4),-128-k),(q*66,-92)]); fs(c,h('f2a0b5'),0)
    ell(c,0,0,152,116); fs(c,g,8)
    for k in(-1,0,1): rr(c,k*30-7,-112,14,40-8*abs(k),7); fs(c,d,0)
    for q in(-1,1): ell(c,q*32,46,46,34); fs(c,m,0)
    lids('55639a'); eyes(c,0,-14,36+10*surpris,64,t,look,lid*(1-surpris),0 if surpris else .15,.45+.28*surpris,5,freeze=surpris>.3)
    c.set_source_rgba(*INK,.6); c.set_line_width(4)
    for q in(-1,1):
        for k in(-1,0,1): c.move_to(q*66,42+k*9); c.line_to(q*172,34+k*24)
    c.stroke(); poly(c,[(-15,18),(15,18),(0,34)]); fs(c,h('f2708f'),5); mou(c,0,54,56,max(o,.55*surpris),-.5); c.restore()
N=[(.643,-.766),(.50,-.62),(.50,-.47),(.63,-.47),(.63,-.33),(.50,-.33),(.50,-.18),(.63,-.18),(.63,-.04),(.76,.087),(.996,.087)]
def lune(c,x,y,R,t,mood='sad',patch=0,face=True):
    glow(c,x,y,R*1.75,(1,.93,.6),.34); c.save(); c.translate(x,y); c.rotate(.02*sin(t*2)); c.scale(R,R); lw=.034
    c.new_path(); c.arc(0,0,1,.0873,2*pi-.8727); [c.line_to(*p) for p in N]; c.close_path()
    g=C.RadialGradient(-.3,-.35,.05,0,0,1.05); g.add_color_stop_rgb(0,*h('fffbe0')); g.add_color_stop_rgb(.6,*h('fdeb9a')); g.add_color_stop_rgb(1,*h('f2c75a')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()
    for a,b,r in((-.55,-.5,.14),(.1,-.75,.08),(-.68,.35,.09),(.45,.62,.15),(-.2,.75,.07)): ell(c,a,b,r,r*.9); fs(c,h('e9bd55')+(.8,),0)
    if patch>0:
        c.save(); k=patch; c.translate(.7,-.3); c.scale(k,k); c.translate(-.7,.3); c.move_to(*N[0]); [c.line_to(*p) for p in N[1:]]; c.arc_negative(0,0,1.03,.0873,-.8727); c.close_path(); c.set_source_rgb(*h('ffb92e')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        for a,b,r in((.74,-.5,.055),(.78,-.2,.07),(.87,-.03,.035)): ell(c,a,b,r,r); c.set_source_rgb(*h('dd8f16')); c.fill()
        c.restore()
        if k>.95:
            c.save(); c.translate(.5,-.42); c.rotate(-.5); rr(c,-.2,-.06,.4,.12,.06); fs(c,h('f7b99a'),0); rr(c,-.2,-.06,.4,.12,.06); c.set_source_rgb(*INK); c.set_line_width(.024); c.stroke(); c.rectangle(-.06,-.05,.12,.1); fs(c,h('fbdcc8'),0); c.restore()
    c.restore()
    if not face: return
    r=R*.13; fx=x-R*.1; fy=y+R*.1; lids('efcf74'); o=mouth('lune',t)
    for q in(-1,1): ell(c,fx+q*R*.42,fy+R*.2,R*.11,R*.07); fs(c,(.98,.6,.5,.6),0)
    if mood=='happy':
        c.set_source_rgb(*INK); c.set_line_width(R*.035); c.set_line_cap(1)
        for q in(-1,1): c.new_path(); c.arc(fx+q*R*.26,fy+R*.03,R*.09,pi*1.05,pi*1.95); c.stroke()
        mou(c,fx,fy+R*.27,R*.32,o,1)
    else:
        eyes(c,fx,fy,r,R*.26,t,(.55,-.3),0,-1,.5,4); mou(c,fx,fy+R*.37,R*.3,o,-1)
        k=(t*.8)%1; X=fx-R*.36; Y=fy+R*(.18+.5*k); w=R*.05; c.move_to(X,Y-w*1.6); c.curve_to(X+w*1.5,Y+w*.8,X+w,Y+w*1.4,X,Y+w*1.4); c.curve_to(X-w,Y+w*1.4,X-w*1.5,Y+w*.8,X,Y-w*1.6); fs(c,h('7cc8f5')+(1-k*.6,),max(3,R*.012))
# ---- décor
def stars(c,t):
    rnd=random.Random(3)
    for i in range(70):
        a,b,r=rnd.uniform(-250,1330),rnd.uniform(-200,1050),rnd.uniform(1.5,4.5); ell(c,a,b,r,r); fs(c,(1,1,.9,.5+.4*sin(t*2+i)),0)
def tree(c,x,y,s,col):
    for k in range(3): poly(c,[(x-90*s*(1-.2*k),y-k*80*s),(x+90*s*(1-.2*k),y-k*80*s),(x,y-(k*80+150)*s)]); fs(c,col,0)
def night(c,t):
    grad(c,-300,1100,h('171445'),h('4a3a86'),-300,1700); stars(c,t)
    for i,(x,s) in enumerate(((-60,1.3),(90,.9),(230,1.25),(400,.8),(560,1.05),(700,1.3),(850,.85),(980,1.2),(1130,1.4))): tree(c,x,1060,s,h('2c3470' if i%2 else '343d7d'))
    c.move_to(-300,1060); c.curve_to(100,960,700,960,1400,1070); c.line_to(1400,2300); c.line_to(-300,2300); c.close_path(); fs(c,h('356a74'),0)
    c.move_to(-300,1300); c.curve_to(200,1220,800,1220,1400,1330); c.line_to(1400,2300); c.line_to(-300,2300); c.close_path(); fs(c,h('28545f'),0)
    rnd=random.Random(5)
    for i in range(14):
        x,y=rnd.uniform(-40,1120),rnd.uniform(1530,1880)
        for k in range(5): ell(c,x+9*cos(k*1.257),y+9*sin(k*1.257),7,7); fs(c,h(('d8d5f5','e79ab5','e8c25f')[i%3]),0)
        ell(c,x,y,5,5); fs(c,h('f08a4b'),0)
def spot(c,x,y,a=.2):
    poly(c,[(x-60,-300),(x+60,-300),(x+300,y+10),(x-300,y+10)]); c.set_source_rgba(1,.95,.7,a*.6); c.fill(); ell(c,x,y+10,300,52); c.set_source_rgba(1,.95,.7,a*1.2); c.fill()
def badge(c,s,y,size,col='ff5f6d',fg=(1,1,1),rot=-.02,p=1):
    c.save(); c.translate(540,y); c.rotate(rot); c.scale(p,p); c.select_font_face('Poppins',0,1); c.set_font_size(size); w=c.text_extents(s)[4]; rr(c,-w/2-44,-size*.98,w+88,size*1.56,34); fs(c,h(col),10); txt(c,s,0,size*.14,size,fg,0); c.restore()
def zoom(c,z,fx,fy,tx=540,ty=820): c.translate(tx,ty); c.scale(z,z); c.translate(-fx,-fy)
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
        for k,(ww,_) in enumerate(q): txt(c,ww,x,0,size,h('ffe066') if k==last else (1,1,1),20,'l'); x+=w[k]+sp
        c.restore(); return

def img(t,kind,name):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); frame(c,t,kind,name); s.flush()
    return cv2.cvtColor(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
def main(f):
    global frame
    frame=f
    os.makedirs('out',exist_ok=True)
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
