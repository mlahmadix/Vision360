import sherpa_onnx as so, soundfile as sf, subprocess, json, glob, numpy as np
import os
T=os.path.expanduser('~/bipo-tts/'); os.makedirs('v',exist_ok=True)
def mk(n):
    d=T+'vits-piper-fr_FR-%s-medium/'%n
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=glob.glob(d+'*.onnx')[0],tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',noise_scale=.75,noise_scale_w=.9),num_threads=2)))
M={n:mk(n) for n in('upmc','siwis')}
# id: who,model,sid,pitch,tempo,text
C={'narr':('upmc',1,.93,.84),'bipo':('upmc',0,1.3,.92),'lune':('siwis',0,1.0,.88),'souris':('siwis',0,1.5,1.0),'hibou':('upmc',0,.86,.8),'monstre':('upmc',1,.74,.82)}
L=[('n1','narr',"Cette nuit, quelqu'un a croqué la Lune."),
('l1','lune',"Aïe ! Il me manque un morceau !"),
('b1','bipo',"Personne ne sort ! L'inspecteur Bipo mène l'enquête !"),
('n2','narr',"Trois suspects. Un coupable. Et un indice, caché dans l'image."),
('n3','narr',"Suspect numéro un. La souris."),
('b2','bipo',"Tu as des miettes jaunes !"),
('s1','souris',"C'est du gruyère ! Je le jure !"),
('n4','narr',"Suspect numéro deux. Le hibou."),
('b3','bipo',"Toi, tu dors jamais la nuit !"),
('h1','hibou',"J'ai tout vu. Mais la réponse va pas te plaire."),
('n5','narr',"Suspect numéro trois. Le monstre."),
('b4','bipo',"Et ce gros ventre, alors ?"),
('o1','monstre',"Moi ? Je mange que de la salade !"),
('n6','narr',"Alors, c'est qui, à ton avis ? Tu as trois secondes."),
('n7','narr',"Regarde bien la trace. Des dents carrées. Comme les dents d'un robot !"),
('b5','bipo',"Euh... Moi ?"),
('n8','narr',"Bipo ! Encore toi !"),
('b6','bipo',"J'avais plus de batterie ! Et la Lune, ça recharge !"),
('n9','narr',"Alors Bipo a réparé la Lune. Avec du gruyère."),
('s2','souris',"Du gruyère ? Miam !"),
('n0','narr',"Oh non.")]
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
import sys
if len(sys.argv)>1: out=json.load(open('v/lines.json'))
for i,w,t in L:
    if len(sys.argv)>1 and i not in sys.argv[1:]: continue
    best=None
    for _ in range(8):
        k=take(i,w,t)
        if best is None or k[2]>best[2]: best=k
        if k[2]>.96: break
    y,tx,sc=best; sf.write(f'v/{i}.wav',y,48000)
    out[i]=dict(who=w,text=t,dur=len(y)/48000); print(i,w,round(len(y)/48000,2),round(sc,2),'|',tx)
json.dump(out,open('v/lines.json','w'))
