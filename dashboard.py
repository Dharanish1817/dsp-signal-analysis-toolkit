import streamlit as st
import numpy as np
import pandas as pd
from dsp import spectrum,filters
from features import features
st.title("Signal analysis lab")
fs=1000
f=st.slider("Signal frequency (Hz)",5,200,50)
noise=st.slider("Noise amplitude",0.0,1.0,0.3)
cutoff=st.slider("Low-pass cutoff (Hz)",10,450,100)
t=np.arange(2000)/fs
x=np.sin(2*np.pi*f*t)+noise*np.random.default_rng(42).normal(size=len(t))
fir,iir=filters(x,fs,cutoff)
st.line_chart(pd.DataFrame({"input":x,"FIR":fir,"IIR":iir},index=t).iloc[:250])
freq,a=spectrum(x,fs)
st.line_chart(pd.DataFrame({"amplitude":a},index=freq))
st.json(features(x,fs))
st.caption("Synthetic signals; not laboratory measurements.")
