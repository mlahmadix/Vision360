import sys; sys.path.append('../..')
from moteur import *
PR=X['prise']; CL=X['clac']; SA=X['saut']
def jus(t):  # indice caché : la lumière faiblit à chaque appareil en marche
    k=0
    for n in('fondue','brush'):
        a,b=S[n]
        if a<=t<b: k=max(k,.32*(sin(t*47)*sin(t*19)>.25))
    if PR+.1<t<CL: k=.5*(sin(t*61)*sin(t*23)>.1)
    return k
def salon(c,t,dx=0):
    grad(c,-500,1230,h('2f6f86'),h('57a7ac'),-600,2300)
    for i in range(-3,16): c.rectangle(i*150-(dx%300),-500,70,1730); fs(c,(1,1,1,.055),0)
    c.save(); c.translate(-(dx%1500),0)
    for o in(0,1500):
        c.save(); c.translate(o,0)
        rr(c,70,360,300,380,22); fs(c,h('14184a'),14); ell(c,280,470,46,46); fs(c,h('fdeb9a'),0)
        for a,b in((120,430),(170,560),(320,620),(110,690),(230,650)): ell(c,a,b,5,5); fs(c,(1,1,.9),0)
        c.rectangle(70,545,300,10); fs(c,INK,0); c.rectangle(215,360,10,380); fs(c,INK,0)
        rr(c,560,430,200,160,12); fs(c,h('ffd98a'),12); ell(c,660,510,45,45); fs(c,h('ff8f7a'),0)
        c.rectangle(1010,700,16,520); fs(c,h('6b4229'),6); poly(c,[(930,720),(1106,720),(1066,560),(970,560)]); fs(c,h('ffe9a8'),9); glow(c,1018,700,420,(1,.88,.5),.38)
        c.restore()
    c.restore()
    c.rectangle(-600,1215,2900,26); fs(c,h('f3ecdf'),6); c.rectangle(-600,1241,2900,1300); fs(c,h('b9764c'),0)
    c.set_source_rgba(.3,.12,.1,.35); c.set_line_width(6)
    for y in(1300,1390,1510,1660,1840): c.move_to(-600,y); c.line_to(2300,y)
    c.stroke()
def ombre(c,k): 
    if k: c.save(); c.identity_matrix(); c.set_source_rgba(.03,.03,.16,k); c.paint(); c.restore()
def prise(c,x,y,s,libre=True):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-80,-80,160,160,30); fs(c,(1,1,1),9); ell(c,0,0,56,56); fs(c,h('d9dcee'),7)
    if libre:
        for q in(-1,1): ell(c,q*24,4,9,9); fs(c,INK,0)
        ell(c,0,-30,8,8); fs(c,h('9aa3c8'),4)
    c.restore()
def fiche(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
    for q in(-1,1): rr(c,20,q*17-5,36,10,4); fs(c,h('d9dcee'),5)
    rr(c,-38,-34,64,68,18); fs(c,h('ffd24d'),8); c.restore()
def cable(c,p,w=13): limb(c,p,h('3d3f6b'),w,6)
def papier(c,x,y,s,r,plein):  # le mot que le chat garde
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-150,-95,300,190,8); fs(c,h('ffe98a'),8)
    if plein: txt(c,'NE PAS',0,-14,68,h('c22f45'),0); txt(c,'BRANCHER !',0,56,42,h('c22f45'),0)
    c.restore()
def bot(c,x,y,s,t,mood,arm,look=(0,0),lean=0,fil=True):
    if fil: cable(c,[(x-60*s,y-110*s),(x-230*s,y-60*s),(x-250*s,y+40*s),(x-120*s,y+30*s+8*sin(t*12))]); fiche(c,x-105*s,y+30*s+8*sin(t*12),.8*s)
    bipo(c,x,y,s,t,mood,arm,hat=False,look=look,lean=lean)
def pile(c,x,y,s,pc,col,al=1):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-120,-58,240,116,26); fs(c,h('14183f'),11); rr(c,122,-24,20,48,8); fs(c,h('14183f'),6)
    c.set_source_rgba(*h(col),al); rr(c,-104,-42,max(16,208*pc/100),84,min(8,99)); c.fill(); txt(c,'%d %%'%pc,0,24,68,(1,1,1),12); c.restore()
def hud(c,t):
    r=PR-t
    if r<0: return
    b=.5+.5*sin(t*(9 if r>8 else 16)); pile(c,410,235,1.0,1,'ff4d5e',.45+.55*b)
    k=1+.12*max(0,1-(1-r%1)*5) if r<10 else 1
    c.save(); c.translate(690,235); c.scale(k,k); rr(c,-105,-58,210,116,26); fs(c,h('ff4d5e' if r<10 else 'ffd24d'),11); txt(c,'0:%02d'%math.ceil(r),0,27,76,(1,1,1) if r<10 else INK,0); c.restore()
def boite(c,x,y,s,av=True,ar=True):
    c.save(); c.translate(x,y); c.scale(s,s)
    if ar: poly(c,[(-190,-210),(190,-210),(160,-270),(-160,-270)]); fs(c,h('8a5a34'),9)
    if av:
        rr(c,-190,-210,380,210,8); fs(c,h('d49a5f'),9); c.rectangle(-34,-206,68,202); fs(c,h('e9bd8a'),0)
        for q in(-1,1): poly(c,[(q*190,-210),(q*270,-160),(q*262,-130),(q*190,-176)]); fs(c,h('c0854c'),8)
    c.restore()
def frame(c,t,kind,name):
    a,b=S[name]; u=(t-a)/(b-a); v=t-a; c.save(); post=[]
    if name=='alarme':
        f=.5+.5*sin(t*18); zoom(c,1.32-.16*ez(v*3)+.05*u,540,1010); c.translate(7*sin(t*71),5*sin(t*83)); salon(c,t); bot(c,540,1350,1.55,t,'oh',('head','head'),(0,0),0,False)
        def g():
            c.set_source_rgba(1,.08,.15,.10+.24*f); c.paint(); pile(c,540,265,2.2*(1+.05*f),1,'ff4d5e',.5+.5*f)
        post.append(g)
    elif name=='course':
        dx=v*1500; c.translate(0,0); salon(c,t,dx)
        for i in range(12): y=420+i*75; x=1300-((v*2600+i*397)%1700); rr(c,x,y,230,9,4); fs(c,(1,1,1,.4),0)
        j=abs(sin(v*15)); x=430+60*sin(v*3)
        for i in range(3): q=(v*3.2+i/3)%1; ell(c,x-120-170*q,1345-30*q,34*(1-q)+8,26*(1-q)+6); fs(c,(1,1,1,.55*(1-q)),0)
        cable(c,[(x-80,1180-60*j),(x-230,1190),(x-300,1300),(x-400,1290+40*sin(v*14))]); fiche(c,x-400,1290+40*sin(v*14),.9,3+.5*sin(v*14))
        bipo(c,x,1340-70*j,1.35,t,'oh',('up','point'),hat=False,look=(.8*sin(v*5),0),lean=.17); post.append(lambda:hud(c,t))
    elif name=='fondue':
        zoom(c,1.05+.1*u,560,950); salon(c,t); rr(c,330,1090,520,38,12); fs(c,h('8a5a34'),9)
        for x in(380,800): c.rectangle(x-16,1128,32,230); fs(c,h('8a5a34'),8)
        cable(c,[(800,1080),(960,1080),(900,880),(960,800)]); prise(c,960,790,.95,False); fiche(c,955,790,.95,0)
        souris(c,430,1090,1.35,t)
        c.save(); c.translate(690,1088); rr(c,-125,-130,250,130,40); fs(c,h('e0475c'),9); ell(c,0,-130,125,34); fs(c,h('ffc93c'),9)
        for i in range(5): q=(t*1.7+i*.2)%1; ell(c,-80+40*i,-134-8*q,6+15*q,5+11*q); fs(c,(1,.92,.55),4)
        for i in range(3): q=(t*.7+i/3)%1; ell(c,-50+50*i+14*sin(q*9),-190-170*q,20+22*q,20+22*q); fs(c,(1,1,1,.33*(1-q)),0)
        c.restore(); bot(c,150,1390,.95,t,'oh',('head','down'),(.8,-.3),0,False)
        p=back((t-lines['s1'][0]+.08)/.2); post+=[lambda:hud(c,t),lambda:p>0 and badge(c,'OCCUPÉ !',400,100,p=p)]
    elif name=='brush':
        zoom(c,1.05+.1*u,560,950); salon(c,t,700); prise(c,130,760,.95,False); fiche(c,130,760,.95,3.14); cable(c,[(170,760),(330,900),(200,1250),(420,1290)])
        x,y=640,1330; w=22*sin(t*24)
        for i in range(26):  # poils en l'air
            q=i/25; A=-pi*(1.02-1.04*q); poly(c,[(x+215*cos(A)-26,y-260+215*sin(A)),(x+215*cos(A)+26,y-260+215*sin(A)),(x+(330+40*(i%2))*cos(A)+w,y-260+(330+40*(i%2))*sin(A)+8*sin(t*30+i))]); fs(c,h('4cc9c0' if i%2 else '6fe0d6'),7)
        monstre(c,x,y,1.42,t,(-.4,-.2),False,'up')
        c.save(); c.translate(x+295,y-480+8*sin(t*40)); c.rotate(.35); rr(c,-20,0,46,130,18); fs(c,h('ff5f8f'),8); rr(c,-120,-48,190,96,40); fs(c,h('ff7fa8'),9); rr(c,-150,-36,40,72,8); fs(c,h('3d3f6b'),7)
        c.set_line_width(8); c.set_source_rgba(1,1,1,.7)
        for k in(-1,0,1): q=(t*5+k*.3)%1; c.move_to(-170-60*q,k*26); c.line_to(-225-60*q,k*32)
        c.stroke(); c.restore(); bot(c,165,1400,.9,t,'sad',('down','head'),(.8,-.4),0,False)
        p=back((t-lines['o1'][0]+.08)/.2); post+=[lambda:hud(c,t),lambda:p>0 and badge(c,'OCCUPÉ !',400,100,'b06be0',p=p)]
    elif name=='libre':
        zoom(c,1.0+.22*ez(u),700,860); salon(c,t,300); ombre(c,.45); c.save(); c.translate(760,800); c.rotate(t*.35)
        for i in range(12): c.rotate(pi/6); poly(c,[(0,0),(900,-85),(900,85)]); c.set_source_rgba(1,.93,.55,.17); c.fill()
        c.restore(); glow(c,760,800,480,(1,.95,.6),.75); prise(c,760,800,1.5); papier(c,770,615,.62,-.09+.03*sin(t*3),False)
        for i in range(6): spark(c,760+260*cos(i*1.05+t*.6),800+230*sin(i*1.05+t*.6),20+12*sin(t*6+i))
        bot(c,270,1390,1.35,t,'happy' if v<.3 else 'oh',('down','up'),(.8,-.5)); post.append(lambda:hud(c,t))
    elif name in('chat1','chat2'):
        k=ez(v/.22) if name=='chat1' else 1; zoom(c,(1.0 if name=='chat1' else 1.35)+.1*u,560,960 if name=='chat1' else 880); salon(c,t,300); prise(c,760,800,1.1); papier(c,640,650,.95,-.09,True)
        chat(c,590,1330+(1-k)*700,1.75,t,.5 if name=='chat1' else .62,(-.5,.1))
        if name=='chat1': bot(c,150,1410,.85,t,'oh',('down','down'),(.8,-.6))
        post.append(lambda:hud(c,t))
    elif name=='supplie':
        zoom(c,1.12+.16*u,540,1010); c.translate(3*sin(t*60),0); salon(c,t,900); bot(c,540,1370,1.9,t,'sad',('head','head'),(.1,-.7),0,False)
        for q in(-1,1):
            w=(v*1.3+(q>0)*.5)%1; ell(c,540+q*78,860+230*w,15,22); fs(c,(.55,.85,1,.9*(1-w)),4)
        post.append(lambda:hud(c,t))
    elif name=='ruse':
        zoom(c,1.03+.06*u,540,930); salon(c,t,300); prise(c,860,800,1.0); papier(c,760,665,.85,-.09,True); chat(c,800,1310,1.25,t,.55 if v<b-a-.9 else .15,(-.9,.35)); p=ez(v/.7)
        boite(c,-150+610*p,1400,1.0); bot(c,-330+500*p,1370,1.1,t,'det',('hip','point'),(.9,-.2),.06,False); post.append(lambda:hud(c,t))
    elif name=='boite':
        q=cl((t-SA)/.36); salon_z=1.12; zoom(c,salon_z+.05*u,540,950); salon(c,t,300); prise(c,860,800,1.0); papier(c,760,665,.85,-.09,True)
        s=ez((t-lines['c3'][0]+.05)/.15); boite(c,400,1410,1.05,False); x=800-400*q; y=1310-520*sin(pi*q)*.75+20*q
        c.save()
        if q>=1: y=1385+10*sin((t-SA)*20)*max(0,1-(t-SA)*2)
        if q>.6: c.rectangle(-900,-900,3000,2290); c.clip()
        chat(c,x,y,1.25-.15*q,t,.4,(-.9,.4),s if q<1 else .0,q<=0); c.restore(); boite(c,400,1410,1.05,True,False)
        if q>=1:
            for i in range(3): m=((t-SA)*1.2+i/3)%1; c.save(); c.translate(560+70*i,1050-170*m); c.scale(.9,.9); c.move_to(0,24); c.curve_to(-44,-8,-20,-40,0,-16); c.curve_to(20,-40,44,-8,0,24); fs(c,h('ff7fa8'),6); c.restore()
        post.append(lambda:hud(c,t))
    elif name=='branche':
        z=t-PR; zoom(c,1.1+(.10*back(z/.2) if z>0 else 0),600,960); 
        if z>0: c.translate(12*sin(t*90)*max(0,1-z*3),0)
        salon(c,t,300); boite(c,170,1430,.8,False); c.save(); c.rectangle(-900,-900,3000,2305); c.clip(); chat(c,170,1405,.85,t,.7,(.9,0),0,False); c.restore(); boite(c,170,1430,.8,True,False)
        prise(c,870,800,1.15,z<0); papier(c,850,640,.8,-.09,True); k=ez((v)/.5); x=-200+690*k; y=1370-(130*abs(sin(v*13)) if z<0 else 40*abs(sin(t*9)))
        fx_=x+110+(840-x-110)*ez((z+.16)/.16); fy=y-380+(800-y+380)*ez((z+.16)/.16)
        cable(c,[(x-60,y-130),(x+190,y+40),(fx_-190,fy+200),(fx_-40,fy)]); fiche(c,fx_,fy,1.05)
        bipo(c,x,y,1.35,t,'happy' if z>0 else 'det',('up','up'),hat=False,charge=ez(z/.4),look=(.8,-.4),lean=.1 if z<0 else 0)
        if z>0:
            for i in range(14): A=i*.45+.2; q=cl(z/.5); spark(c,870+420*q*cos(A),800+420*q*sin(A),34*(1-q)+4,1-q*.8)
            pc=1+int(cl(z/(CL-PR))*2.99); post.append(lambda:pile(c,450,275,1.6*back(z/.25),min(pc,3),'5fd06a'))
        else: post.append(lambda:hud(c,t))
    else:
        w=t-CL; grad(c,0,H,h('05061a'),h('0b0d2b')); zoom(c,1+.05*u,540,960)
        L=lines['c4'][0]; ouv=ez((w-.62)/.12)
        if name=='noir':
            r=mouth('chat',t)
            if ouv>0:
                glow(c,560,850,560,(1,.9,.4),.28*ouv)
                for q in(-1,1):
                    c.save(); c.translate(560+q*125,830); c.scale(1,ouv*(1 if not .05<(w-1.05)<.14 else .1)); c.new_path(); c.arc(0,0,82,.06*pi,.94*pi); c.curve_to(-60,-28,60,-28,79,14); c.close_path(); fs(c,h('ffd84d'),0); ell(c,0,24,15,46); fs(c,INK,0); c.restore()
                ell(c,560,985,26+10*r,5+34*r); fs(c,h('7a2038') if r>.08 else h('3b3f78'),0)
                p=back((t-L-.1)/.25)
                if p>0: papier(c,560,1190+(1-p)*500,1.45,-.05,True)
            if w<.6: p=back(w/.12); post.append(lambda:(c.save(),c.translate(540,820),c.rotate(-.08),c.scale(p,p),txt(c,'CLAC !',0,0,240,h('ffe066'),30),c.restore()))
        else:
            glow(c,540,1010,560,(.3,.85,1),.20); c.push_group(); bipo(c,540,1360,1.3,t,'sad',('down','down'),hat=False,look=(0,.4)); c.pop_group_to_source(); c.paint_with_alpha(.62)
            pile(c,540,330,2.0,1,'ff4d5e',.5+.5*sin(t*14))
            post.append(lambda:(txt(c,'Et toi, tu paniques',540,545,70,(1,1,1),18),txt(c,'à combien de % ?',540,640,80,h('ffe066'),18)))
    ombre(c,jus(t)); c.restore(); [f() for f in post]; caps(c,t)
    if name in('fondue','brush','chat1') and v<.07: c.set_source_rgba(1,1,1,.5*(1-v/.07)); c.paint()
if __name__=='__main__': main(frame)
