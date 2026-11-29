"""Signal features and spectral noise estimation."""
import numpy as np
from scipy.signal import welch

def features(x,fs):
    x=np.asarray(x,dtype=float)
    if x.ndim!=1 or len(x)<2 or not np.isfinite(x).all() or not np.isfinite(fs) or fs<=0:
        raise ValueError("Invalid signal")
    rms=float(np.sqrt(np.mean(x*x)))
    f,p=welch(x,fs=fs,nperseg=min(1024,len(x)))
    total=float(p.sum())
    return {"rms":rms,"peak":float(np.max(np.abs(x))),"crest_factor":float(np.max(np.abs(x))/rms) if rms else 0.0,"dominant_hz":float(f[np.argmax(p)]) if total else None,"spectral_centroid_hz":float(np.dot(f,p)/total) if total else None}

def spectral_gate(x,noise,threshold=2):
    x=np.asarray(x,dtype=float); noise=np.asarray(noise,dtype=float)
    if x.ndim!=1 or noise.shape!=x.shape or not len(x) or threshold<0 or not np.isfinite(x).all() or not np.isfinite(noise).all(): raise ValueError("Invalid inputs")
    a=np.fft.rfft(x); b=np.fft.rfft(noise)
    return np.fft.irfft(np.where(np.abs(a)>threshold*np.abs(b),a,0),n=len(x))
