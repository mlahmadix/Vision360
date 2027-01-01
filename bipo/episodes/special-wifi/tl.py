# Épisode presque muet : aucune réplique, tout passe par l'image, la musique et les bruitages
V={};FPS=30;lines={};shots=[];X={};t=0
def plan(name,d):
    global t
    shots.append((name,name,round(t*FPS),round((t+d)*FPS))); t+=d
for n,d in (('tele',1.7),('canape',1.8),('cherche',1.8),('chaise',1.1),('envers',1.1),('frigo',2.5),('couloir',1.9),('chat',2.2),('pousse',2.0),('chaleur',2.2),('wifi',1.6),('film',1.7),('maj',1.8),('fin',3.3),('retour',1.7),('boucle',2.0)): plan(n,d)
END=shots[-1][3]/FPS
S={n:(a/FPS,b/FPS) for _,n,a,b in shots}
X=dict(gel=.5,atchoum=S['frigo'][0]+1.65,saut=S['chaleur'][0]+1.35,maj=S['maj'][0]+.65,coupable=S['fin'][0]+1.15,fin=S['fin'][0]+2.3,assis=S['retour'][0]+.75)
def mouth(w,t): return 0
def talking(w,t): return False
if __name__=='__main__': print(END,S,X)
