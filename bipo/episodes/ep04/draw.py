import sys; sys.path.append('../..')
from moteur import *
from functools import partial
bipo=partial(bipo,dust=True)  # indice caché de cet épisode
SUS={1:('LA SOURIS',lambda c,x,y,s,t:souris(c,x,y,s,t)),2:('LE HIBOU',lambda c,x,y,s,t:hibou(c,x,y,s,t,(0,0))),3:('LE MONSTRE',lambda c,x,y,s,t:monstre(c,x,y,s,t,(0,0),False,'down'))}
def frame(c,t,kind,name):
    a,b=S[name]; u=(t-a)/(b-a); c.save(); post=[]
    P=lambda i:lines[i]
    if kind=='M':
        z=1.12-.12*ez(u*1.5); k=max(0,1-(t-P('l1')[0])/.4) if t>P('l1')[0] else 0
        zoom(c,z,540+10*sin(t*80)*k,820); night(c,t); lune(c,520,800,375,t,'sad')
        for i in range(6): 
            q=(t*.5+i/6)%1; ell(c,830+30*sin(i*2),690+q*420,9-5*q,8-5*q); fs(c,(1,.93,.55,1-q),0)
        post.append(lambda:badge(c,'QUI A CROQUÉ LA LUNE ?',255,64))
    elif kind=='H':
        n=P('n2')[0]; e=back((t-a)/.35)
        if t>n: zoom(c,1+.03*(t-n),540,820)
        night(c,t); lune(c,790,470,190,t,'sad')
        bx=540-(240*ez((t-n+.2)/.35) if t>n-.2 else 0)
        for i,(x,q) in enumerate(((470,.28),(680,.36),(905,.44))):
            p=back((t-n-q*1.2+.25)/.25)
            if p>0:
                c.push_group(); c.save(); c.translate(x,1290); c.scale(p,p); c.translate(-x,-1290)
                [lambda:souris(c,x,1290,.75,t),lambda:hibou(c,x,1290,.7,t),lambda:monstre(c,x,1290,.68,t,(0,0),False,'down')][i](); c.restore(); g=c.pop_group()
                c.set_source_rgb(*h('0e0b2c')); c.mask(g); txt(c,'?',x,1190,130*p,h('ffe066'),16)
        bipo(c,bx if t<=n else 215,1290+(1-e)*500,1.35 if t<n-.2 else 1.35-.35*ez((t-n+.2)/.35),t,'det',('hip','up'),lou=True,look=(.3,0))
    elif kind=='S':
        k=int(name[-1]); grad(c,0,H,h('dcd6f2'),h('b7aee0'))
        for i in range(9): c.rectangle(0,330+i*130,W,6); fs(c,(.3,.25,.5,.35),0); txt(c,str(180-i*20),70,322+i*130,38,(.3,.25,.5),0)
        z=1+.06*u; zoom(c,z,540,820); p=back((t-a)/.25); c.save(); c.translate(0,(1-p)*400)
        ell(c,540,1262,330,34); fs(c,(.2,.15,.4,.25),0); SUS[k][1](c,540,1255,(2.1,1.62,1.5)[k-1],t); c.restore()
        nm=P('n%d'%(k+2)); 
        def f():
            badge(c,'SUSPECT N°%d'%k,250,72,'ffd24d',INK)
            q=back((t-nm[0]-(nm[1]-nm[0])*.6)/.2)
            if q>0: badge(c,SUS[k][0],395,78,rot=.02,p=q)
            fl=1-(t-a)/.2
            if fl>0: c.set_source_rgba(1,1,1,fl); c.paint()
        post.append(f)
    elif kind=='T':
        k=int(name[-1]); q,r={1:('b2','s1'),2:('b3','h1'),3:('b4','o1')}[k]
        if t<P(r)[0]-.1: z=1+.35*ez((t-P(q)[0]-.25)/.3)*(k!=2); fx,fy=(760,(1130 if k==1 else 1080))
        else: z=1.12+.12*(t-P(r)[0])/(P(r)[1]-P(r)[0]); fx,fy=(545,980)
        if k==2 and t>P(r)[0]+1.2: z=1.24+.5*ez((t-P(r)[0]-1.2)/.4); fx,fy=((730-40*u),900)
        zoom(c,z,540+(fx-540)*min(1,(z-1)/.24),820+(fy-820)*min(1,(z-1)/.24)); night(c,t); lune(c,300,430,150,t,'sad'); spot(c,745,1270)
        bipo(c,270,1280,1.12,t,'det',('hip','point'),look=(.6,0),lean=.05*(t<P(r)[0]))
        if k==1: souris(c,760,1280,1.25,t,scared=1)
        if k==2: hibou(c,745,1280,1.12,t,(-.95,.15) if t>P(r)[0]+1.1 else (0,0))
        if k==3: monstre(c,755,1280,1.02,t)
    elif kind=='L':
        cd=t>=CD; zoom(c,1+.05*u,540,820); night(c,t); lune(c,540,520,215,t,'sad')
        ell(c,540,1290,560,70); fs(c,(1,.95,.7,.12),0)
        hibou(c,415,1262,.70,t,(.95,.1) if not cd else (.95,.1)); souris(c,165,1290,.78,t); monstre(c,672,1270,.58,t,(0,0),False,'down'); bipo(c,925,1300,.82,t,'ok',('hip','down'),look=(-.5,0))
        if cd:
            def f():
                x=t-CD; n=3-int(x); fr=x%1; c.set_source_rgba(.05,.03,.2,.18); c.paint()
                c.save(); c.translate(540,560); p=back(fr/.22); c.scale(p,p); ell(c,0,0,190,190); fs(c,h('ff5f6d'),14)
                c.new_path(); c.arc(0,0,162,-pi/2,-pi/2+2*pi*(1-fr)); c.set_source_rgb(1,1,1); c.set_line_width(16); c.stroke(); txt(c,str(max(n,1)),0,82,235,(1,1,1),20); c.restore()
                txt(c,'Écris ton coupable',540,1440,76,(1,1,1),20); txt(c,'en commentaire !',540,1535,76,h('ffe066'),20)
            post.append(f)
    elif kind=='Z':
        z=1+1.25*ez(u*1.5); zoom(c,z,540+190*ez(u*1.5),820-140*ez(u*1.5)); night(c,t); lune(c,520,800,375,t,'sad')
        X=730+18*sin(t*3)+(1-ez(u*2))*300; Y=690+14*cos(t*3)+(1-ez(u*2))*400
        c.move_to(X+105,Y+105); c.line_to(X+210,Y+215); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(46); c.stroke_preserve(); c.set_source_rgb(*h('8a5a34')); c.set_line_width(30); c.stroke()
        ell(c,X,Y,150,150); fs(c,(.75,.95,1,.16),0); ell(c,X,Y,150,150); c.set_source_rgb(*INK); c.set_line_width(32); c.stroke_preserve(); c.set_source_rgb(*YL); c.set_line_width(18); c.stroke()
        c.new_path(); c.arc(X,Y,118,pi*1.05,pi*1.35); c.set_source_rgba(1,1,1,.8); c.set_line_width(10); c.stroke()
    elif kind=='F':
        n=P('n7')[1]; dk=ez((t-n-.05)/.35); z=1.25+.55*u; zoom(c,z,540,960); night(c,t)
        c.set_source_rgba(.02,.01,.1,.86*dk); c.paint()
        bipo(c,540,1280,1.35,t,'oh' if t>n else 'ok',('down','down'),charge=dk,look=(0,0) if t<n+.45 else (.8*sin((t-n)*9),0))
    elif kind=='J':
        n=P('n8')[0]; sh=max(0,1-(t-n)/.5) if t>n else 0; tb=t>P('b6')[0]-.1
        z=1+.22*ez((t-P('b6')[0]+.1)/.3); zoom(c,z,540,820+130*(z-1)/.22,540+18*sin(t*90)*sh,820); night(c,t); lune(c,540,430,170,t,'sad')
        spot(c,540,1285,.35); hibou(c,165,1240,.72,t,(.8,.2)); souris(c,300,1330,.72,t,scared=1); monstre(c,905,1260,.7,t,(-.8,.1),False,'down')
        bipo(c,560,1285,1.12,t,'sad' if tb else 'oh',('head','hip') if tb else ('up','up'),charge=.75)
        fl=1-(t-a)/.25
        if fl>0: post.append(lambda:(c.set_source_rgba(1,1,1,.9*fl),c.paint()))
        if tb: 
            def f():
                p=back((t-P('b6')[0]-.6)/.25)
                if p>0:
                    c.save(); c.translate(820,560); c.rotate(.08); c.scale(p,p); rr(c,-150,-62,280,124,24); fs(c,(1,1,1),10); rr(c,130,-28,24,56,8); fs(c,INK,0); rr(c,-134,-46,248,92,14); fs(c,h('6fd66a'),0); txt(c,'100 %',-10,24,68,(1,1,1),12); c.restore()
            post.append(f)
    else:
        n=P('n9'); pa=back((t-n[0]-1.2)/.3); pa=max(pa,0); jp=cl((t-JP)/(b-JP)); s2=P('s2')[0]
        zz=1+.1*ez((t-s2+.2)/.3); zoom(c,zz,540,820); night(c,t); lune(c,520,800,375,t,'happy' if pa>.9 and t<s2 else 'sad',patch=pa)
        if t<s2-.15:
            yb=1330; 
            c.set_line_cap(1)
            for ww,cc in((26,INK),(14,h('b27a47'))):
                c.set_source_rgb(*cc); c.set_line_width(ww)
                for q in(-52,52): c.move_to(900+q,1400); c.line_to(900+q,830)
                for k in range(6): c.move_to(848,1370-k*95); c.line_to(952,1370-k*95)
                c.stroke()
            bipo(c,900,905,.72,t,'happy' if pa>.9 else 'det',('up','down'))
        else:
            e=back((t-s2+.15)/.25); x=880-90*jp; y=1330+(1-e)*500-520*jp*(1.25-.25*jp); souris(c,x,y,1.25+.9*jp,t,bond=1 if jp>0 else 0)
    c.restore(); [f() for f in post]; caps(c,t)
if __name__=='__main__': main(frame)
