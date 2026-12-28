"""Musique avec de vrais instruments échantillonnés (FluidSynth + banque FluidR3, licence MIT).
o=Orch(); o.n(instrument, note midi, début s, durée s, force 0-127, pan 0-127) ; o.dr(percussion, début, force) ; o.wav(N) rend un tableau stéréo 48 kHz.
Instruments : tuba contrebasse pizz violons harpe xylo marimba celesta clarinette basson flute trompettes cuivres choeur orgue timbales"""
import mido,subprocess,soundfile as sf,numpy as np,os,glob
I=dict(tuba=58,contrebasse=32,pizz=45,violons=48,violon=40,harpe=46,xylo=13,marimba=12,celesta=8,clarinette=71,basson=70,flute=73,trompettes=56,cuivres=61,choeur=52,orgue=16,timbales=47,tremolo=44)
D=dict(kick=36,caisse=38,rim=37,hat=42,ouvert=46,crash=49,shaker=70,bois=76,bois2=77,triangle=81,cloche=56,clap=39,roulement=38)
class Orch:
    def __init__(s): s.e=[]; s.c={}
    def n(s,i,m,t,d,v=80,p=64):
        if i not in s.c: k=len(s.c); s.c[i]=k//15*16+k%15+(k%15>=9); s.e+=[(0,0,('program_change',dict(channel=s.c[i],program=I[i]))),(0,1,('control_change',dict(channel=s.c[i],control=10,value=p)))]
        c=s.c[i]; s.e+=[(max(0,t),3,('note_on',dict(channel=c,note=m,velocity=max(1,min(127,int(v)))))),(max(0,t)+d,2,('note_off',dict(channel=c,note=m)))]
    def dr(s,i,t,v=80): s.e+=[(max(0,t),3,('note_on',dict(channel=9,note=D[i],velocity=max(1,min(127,int(v)))))),(max(0,t)+.1,2,('note_off',dict(channel=9,note=D[i])))]
    def wav(s,N):
        """16 canaux par fichier MIDI : au-delà de 15 instruments, plusieurs passes additionnées"""
        out=np.zeros((N,2))
        for p in range(max(q[2][1]['channel'] for q in s.e)//16+1):
            f=mido.MidiFile(ticks_per_beat=1000); k=mido.MidiTrack(); f.tracks.append(k); k.append(mido.MetaMessage('set_tempo',tempo=1000000)); last=0
            for t,_,(ty,a) in sorted((q for q in s.e if q[2][1]['channel']//16==p),key=lambda q:(q[0],q[1])): T=round(t*1000); k.append(mido.Message(ty,time=T-last,**{**a,'channel':a['channel']%16})); last=T
            f.save('v/m.mid'); subprocess.run(['fluidsynth','-ni','-q','-g','0.6','-r','48000','-F','v/m.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','v/m.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            x,_=sf.read('v/m.wav'); x=x[:N]; out[:len(x)]+=x
        return out
