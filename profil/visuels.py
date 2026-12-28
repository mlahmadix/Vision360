"""Photo de profil et bannière : python3 profil/visuels.py"""
import sys,os,types
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R+'/../bipo')
tl=types.ModuleType('tl'); tl.lines={}; tl.shots=[]; tl.FPS=30; tl.mouth=lambda *a,**k:0; tl.END=1; tl.talking=lambda *a,**k:0; sys.modules['tl']=tl  # pas de son ici
from moteur import *
def save(n,w,hh,f):
    s=C.ImageSurface(C.FORMAT_RGB24,w,hh); c=C.Context(s); f(c); s.flush(); s.write_to_png(f'{R}/{n}')
def ciel(c,w,hh):
    g=C.LinearGradient(0,0,0,hh); g.add_color_stop_rgb(0,*h('171445')); g.add_color_stop_rgb(1,*h('6a4fb0')); c.set_source(g); c.paint()
    rnd=random.Random(8)
    for i in range(int(w*hh/16000)):
        r=rnd.uniform(1.5,4.5); ell(c,rnd.uniform(0,w),rnd.uniform(0,hh),r,r); fs(c,(1,1,.9,rnd.uniform(.3,.9)),0)
def avatar(c):
    ciel(c,1024,1024); glow(c,512,540,520,(1,.85,.45),.55)
    bipo(c,512,1330,2.6,.6,mood='happy',arm=('down','down'),hat=False,look=(0,0))
def banniere(c):
    ciel(c,2560,1440)
    ell(c,1280,1560,2100,680); fs(c,h('356a74'),0)
    glow(c,740,740,330,(1,.85,.45),.4)
    bipo(c,700,915,.78,.6,mood='happy',arm=('up','down'),hat=False,look=(.3,0))
    chat(c,1870,915,.62,.6,lid=.45)
    txt(c,'BIPO',1300,690,170,YL,22)
    txt(c,'Le petit robot qui rate tout',1300,775,50,(1,1,1),12)
    txt(c,'Un épisode chaque jour à 18h',1300,860,50,CY,12)
save('bipo-photo-profil.png',1024,1024,avatar); save('bipo-banniere-youtube.png',2560,1440,banniere)
