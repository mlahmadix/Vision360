"""Instruments et bruitages : mar, piz, box, vib, low, noise, filt, add(piste,son,temps,gain,pan)."""
import numpy as np,soundfile as sf
from tl import *
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;N=int(round(END*SR));rng=np.random.default_rng(4);mu=np.zeros((N+SR*3,2));fx=np.zeros((N+SR*3,2))
def add(b,x,t,g=1,p=0):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    x=x[:len(b)-i]; b[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2)*1.41; b[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)*1.41
T=lambda d:np.arange(int(d*SR))/SR
f=lambda m:440*2**((m-69)/12)
def filt(x,k,fc): return sosfilt(butter(2,fc,k,fs=SR,output='sos'),x)
def mar(m,d=.7): t=T(d);w=2*np.pi*f(m)*t; return (np.sin(w)*np.exp(-t*7)+.28*np.sin(3.93*w)*np.exp(-t*22)+.08*np.sin(9.2*w)*np.exp(-t*45))*np.minimum(1,t*600)
def piz(m,d=.6): t=T(d);w=2*np.pi*f(m)*t; return sum(np.sin(k*w)/k**1.5*np.exp(-t*(5+2.5*k)) for k in range(1,8))*np.minimum(1,t*400)
def box(m,d=1.6): t=T(d);w=2*np.pi*f(m)*t; return (np.sin(w)+.35*np.sin(3*w)*np.exp(-t*6)+.12*np.sin(6.3*w)*np.exp(-t*14))*np.exp(-t*3)*np.minimum(1,t*800)
def noise(d,k,fc,dec): t=T(d); return filt(rng.standard_normal(len(t)),k,fc)*np.exp(-t*dec)

