"""Analyze WAV audio or uniformly sampled CSV sensor data."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from dsp import spectrum, filters

def load(path, fs=None):
    if Path(path).suffix.lower()==".wav":
        fs,x=wavfile.read(path)
        x=x.astype(float)
        if x.ndim==2: x=x.mean(axis=1)
    else:
        if fs is None or fs<=0: raise ValueError("CSV requires positive --fs")
        x=np.loadtxt(path,delimiter=",",skiprows=1)
    if x.ndim!=1 or len(x)<2 or not np.isfinite(x).all():
        raise ValueError("Expected finite single-channel samples")
    return fs,x

def analyze(x,fs,cutoff):
    fir,iir=filters(x,fs,cutoff)
    results={}
    for name,y in [("input",x),("fir",fir),("iir",iir)]:
        f,a=spectrum(y,fs)
        results[name]={"rms":float(np.sqrt(np.mean(y*y))),"peak_hz":float(f[np.argmax(a)])}
    return fir,iir,results

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("path")
    p.add_argument("--fs",type=float)
    p.add_argument("--cutoff",type=float,required=True)
    p.add_argument("--output",default="analysis")
    args=p.parse_args()
    fs,x=load(args.path,args.fs)
    fir,iir,metrics=analyze(x,fs,args.cutoff)
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(2,1,figsize=(10,7))
    t=np.arange(len(x))/fs
    for name,y in [("input",x),("fir",fir),("iir",iir)]:
        ax[0].plot(t,y,label=name)
        f,a=spectrum(y,fs)
        ax[1].plot(f,a,label=name)
    ax[0].set(xlabel="Seconds",ylabel="Amplitude")
    ax[1].set(xlabel="Hz",ylabel="Amplitude")
    for a in ax: a.legend()
    fig.tight_layout()
    fig.savefig(args.output+".png")
    Path(args.output+".json").write_text(json.dumps(metrics,indent=2))
if __name__=="__main__": main()
