import sherpa_onnx as so, soundfile as sf, subprocess, json, glob, numpy as np
T='/home/claude/tts/'
def mk(n):
    d=T+'vits-piper-fr_FR-%s-medium/'%n
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=glob.glob(d+'*.onnx')[0],tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',noise_scale=.75,noise_scale_w=.9),num_threads=2)))
M={n:mk(n) for n in('upmc','siwis')}
# id: who,model,sid,pitch,tempo,text
C={'frigo':('upmc',1,.88,.88),'kevin':('upmc',1,1.08,.78),'carotte':('siwis',0,1.28,1.12),'yaourt':('upmc',1,.8,.8),'fromage':('upmc',1,1.36,.92),'petit':('upmc',0,1.4,.75),'pizza':('upmc',0,1.12,.95)}
L=[('f1','frigo','Oh non ! Trois heures du matin... Il revient !'),
('c1','carotte','Il arrive ! Personne ne bouge !'),
('k1','kevin',"Bon... Il y a rien à manger."),
('c2','carotte','Comment ça, rien ? Et moi, je suis quoi ? Une décoration ?'),
('y1','yaourt',"Moi, je suis périmé depuis mars. J'ai vu des choses."),
('f2','frigo','Mais ça fait dix secondes, frérot ! Tu crois que j\'ai fait les courses ?'),
('k2','kevin','Rien.'),('k3','kevin','Rien !'),('k4','kevin','Toujours rien.'),
('f3','frigo','Bon ! Prends le fromage, et va dormir !'),
('m1','fromage',"Quoi ? Non ! Pas moi ! J'ai une famille !"),
('p1','petit','Papa ?'),
('k5','kevin','Bof. Je vais commander une pizza.'),
('z1','pizza','Salut la famille !'),
('y2','yaourt',"T'attache pas, petit. Demain matin, elle est plus là."),
('f4','frigo','Oh non... Il revient !')]
r=so.OfflineRecognizer.from_whisper(*[glob.glob(T+'sherpa-onnx-whisper-small/*%s.int8.onnx'%k)[0] for k in('encoder','decoder')],tokens=glob.glob(T+'sherpa-onnx-whisper-small/*tokens.txt')[0],language='fr',num_threads=2)
import re,difflib
norm=lambda t:re.sub(r"[^a-zàâéèêîôûç0-9 ]"," ",t.lower().replace("trois","3").replace("dix","10")).split()
def take(i,w,t):
    m,s,p,sp=C[w]; parts=re.findall(r"[^.!?]+[.!?]+",t); X=[]
    for q in parts:
        a=M[m].generate(q.strip(),sid=s,speed=sp/p); x=np.array(a.samples); x/=abs(x).max()+1e-6
        nz=np.where(abs(x)>.02)[0]; x=x[max(0,nz[0]-300):nz[-1]+900]; X+=[x*.9,np.zeros(int(a.sample_rate*.16*p))]
    sf.write('v/r.wav',np.concatenate(X[:-1]),a.sample_rate)
    subprocess.run(['ffmpeg','-y','-v','error','-i','v/r.wav','-af',f'asetrate={int(a.sample_rate*p)},aresample=48000,highpass=f=70,acompressor=threshold=-18dB:ratio=3','-ar','48000','-ac','1','v/t.wav'],check=True)
    y,sr=sf.read('v/t.wav'); y=y/np.sqrt(np.mean(y[abs(y)>.02]**2))*.16; y=np.tanh(y*1.1)/1.1
    st=r.create_stream(); st.accept_waveform(sr,np.concatenate([np.zeros(sr//4),y,np.zeros(sr)]).astype('f')); r.decode_stream(st)
    return y,st.result.text,difflib.SequenceMatcher(None,' '.join(norm(t)),' '.join(norm(st.result.text))).ratio()
out={}
for i,w,t in L:
    best=None
    for _ in range(6):
        k=take(i,w,t)
        if best is None or k[2]>best[2]: best=k
        if k[2]>.96: break
    y,tx,sc=best; sf.write(f'v/{i}.wav',y,48000)
    out[i]=dict(who=w,text=t,dur=len(y)/48000); print(i,w,round(len(y)/48000,2),round(sc,2),'|',tx)
json.dump(out,open('v/lines.json','w'))
