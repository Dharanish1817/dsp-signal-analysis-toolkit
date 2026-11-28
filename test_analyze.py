import numpy as np
import pytest
from scipy.io.wavfile import write
from analyze import load, analyze

def test_csv(tmp_path):
    p=tmp_path/"x.csv"
    p.write_text("amplitude\n1\n2\n3\n")
    fs,x=load(p,1000)
    assert fs==1000 and len(x)==3
    with pytest.raises(ValueError): load(p)

def test_wav(tmp_path):
    p=tmp_path/"x.wav"
    write(p,8000,np.array([1,2,3],dtype=np.int16))
    fs,x=load(p)
    assert fs==8000 and len(x)==3

def test_metrics():
    t=np.arange(2000)/1000
    x=np.sin(2*np.pi*50*t)+0.5*np.sin(2*np.pi*200*t)
    _,_,m=analyze(x,1000,100)
    assert m["input"]["peak_hz"]==50
    assert m["iir"]["rms"]<m["input"]["rms"]
