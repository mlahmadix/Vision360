"""Voix IA expressives (Qwen3-TTS VoiceDesign, licence Apache 2.0, sur processeur : environ 10 s de calcul par seconde de voix).
Usage, dans le dossier de l'épisode : python3 ../../voix_expressive.py [ids à refaire]
repliques.py : L=[(id, personnage, texte, émotion)]. Écrit v/<id>.wav et v/lines.json, comme voix.py.
3 prises par réplique ; garde la mieux comprise par Whisper, puis la plus proche de la hauteur normale du personnage, puis la plus vivante."""
import sys,os,json,glob,re,difflib; sys.path.insert(0,'.')
import numpy as np,soundfile as sf,torch
from scipy.signal import resample_poly,butter,sosfilt
import repliques
T=os.path.expanduser('~/bipo-tts/'); os.makedirs('v/prises',exist_ok=True)
# personnage : (description de la voix, hauteur visée en Hz)
P={'bipo':("Voix de petit robot de dessin animé, très aiguë, enfantine et mignonne, énergique, très expressive",330),
'souris':("Voix de petite souris de dessin animé, féminine, très aiguë, rapide et malicieuse, très expressive",340),
'monstre':("Voix d'homme très grave et ronde de gros monstre gentil de dessin animé, chaleureuse et comique, très expressive",105),
'chat':("Voix d'homme grave, lente et blasée, de vieux chat snob de dessin animé, ton sec et hautain",115),
'hibou':("Voix de vieil homme sage et blasé, lente, un peu tremblante, dessin animé",120),
'lune':("Voix de femme douce et rêveuse, un peu dramatique, dessin animé, très expressive",220),
'narr':("Voix d'homme grave de bande-annonce de film policier, mystérieuse et amusée, très expressive",105)}
P.update(getattr(repliques,'VOIX',{})); L=repliques.L; NB=int(os.environ.get('PRISES',3))
norm=lambda t:re.sub(r"[^a-zàâéèêîôûç0-9 ]"," ",t.lower().replace("1 %","un pour cent").replace("1%","un pour cent")).split()
def f0(x,sr):
    o=[]; n=int(.045*sr)
    for i in range(0,len(x)-n,n//2):
        w=x[i:i+n]*np.hanning(n)
        if np.sqrt((w**2).mean())<.02: continue
        a=np.correlate(w,w,'full')[n-1:]; lo,hi=int(sr/650),int(sr/70); k=lo+a[lo:hi].argmax()
        if a[k]>.45*a[0]: o.append(sr/k)
    return np.array(o) if o else np.array([1.])
def finir(i,w,t,x):
    """Même timbre partout : ramène la hauteur vers celle du personnage (3 demi-tons au plus, 5 pour le monstre) puis règle le débit. DEBIT={id: 1.1} dans repliques.py."""
    import subprocess
    md=float(np.median(f0(x,48000))); m=5 if w=='monstre' else 3; k=2**(np.clip(12*np.log2(P[w][1]/md),-m,m)/12) if md>60 else 1
    d=getattr(repliques,'DEBIT',{}).get(i,1); sf.write('v/r.wav',x,48000)
    subprocess.run(['ffmpeg','-y','-v','error','-i','v/r.wav','-af',f'asetrate={int(48000*k)},aresample=48000,atempo={d/k:.4f},acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,highshelf=f=5000:g=2','-ar','48000','-ac','1',f'v/{i}.wav'],check=True)
    y,_=sf.read(f'v/{i}.wav'); y=y/np.sqrt(np.mean(y[abs(y)>.03]**2))*.17; y=np.tanh(y*1.1)/1.1; sf.write(f'v/{i}.wav',y,48000)
    return dict(who=w,text=t,dur=len(y)/48000)
def choix(L_):
    """python3 ../../voix_expressive.py choix b1=2 c1=0 : impose une prise, sans refaire de calcul"""
    out=json.load(open('v/lines.json')); c=dict(q.split('=') for q in L_)
    for i,w,t,_ in L:
        if i in c: out[i]=finir(i,w,t,sf.read(f'v/prises/{i}_{c[i]}.wav')[0]); print(i,round(out[i]['dur'],2),round(float(np.median(f0(sf.read(f'v/{i}.wav')[0],48000)))),'Hz')
    json.dump({i:out[i] for i,*_ in L},open('v/lines.json','w'))
def main():
    if sys.argv[1:2]==['choix']: return choix(sys.argv[2:])
    import sherpa_onnx as so
    from qwen_tts import Qwen3TTSModel as Q
    torch.set_num_threads(2); m=Q.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.bfloat16)
    g=lambda k:glob.glob(T+'sherpa-onnx-whisper-small/'+k)[0]
    r=so.OfflineRecognizer.from_whisper(g('*encoder.int8.onnx'),g('*decoder.int8.onnx'),tokens=g('*tokens.txt'),language='fr',num_threads=2)
    ids=sys.argv[1:]; out=json.load(open('v/lines.json')) if ids else {}
    for i,w,t,emo in L:
        if ids and i not in ids: continue
        desc,cible=P[w]; B=[]
        for s in range(NB):
            torch.manual_seed(100*s+len(ids)*7+sum(map(ord,i)))
            a,sr=m.generate_voice_design(text=t,language="French",instruct=f"{desc}. {emo}",max_new_tokens=max(30,len(t)*2))
            x=np.asarray(a[0],float); x=resample_poly(x,48000//sr,1); x=sosfilt(butter(2,75,'highpass',fs=48000,output='sos'),x); x/=abs(x).max()+1e-6
            nz=np.where(abs(x)>.03)[0]; x=x[max(0,nz[0]-500):nz[-1]+2500]; x[-1500:]*=np.linspace(1,0,1500)
            x=x/np.sqrt(np.mean(x[abs(x)>.03]**2))*.17; x=np.tanh(x*1.1)/1.1
            st=r.create_stream(); st.accept_waveform(48000,np.concatenate([np.zeros(12000),x,np.zeros(48000)]).astype('f')); r.decode_stream(st)
            sc=difflib.SequenceMatcher(None,''.join(norm(t)),''.join(norm(st.result.text))).ratio(); p=f0(x,48000); md=float(np.median(p)); vie=float(np.std(12*np.log2(p/md)))
            n=2*min(sc,.93)-.06*abs(12*np.log2(md/cible))+.03*min(vie,6)
            sf.write(f'v/prises/{i}_{s}.wav',x,48000); B.append((n,s,x)); print(' ',i,s,f'{len(x)/48000:.2f}s compris {sc:.2f} {md:.0f}Hz vie {vie:.1f} note {n:.2f} | {st.result.text}',flush=True)
        n,s,x=max(B,key=lambda q:q[0]); out[i]=finir(i,w,t,x); print(i,w,'prise',s,flush=True)
        json.dump(out,open('v/lines.json','w'))
if __name__=='__main__': main()
