import numpy as np
from scipy.io.wavfile import write
fs=8000
t=np.arange(fs*2)/fs
x=0.5*np.sin(2*np.pi*440*t)+0.2*np.sin(2*np.pi*1800*t)
write("sample.wav",fs,(x*32767).astype(np.int16))
np.savetxt("sensor.csv",x,delimiter=",",header="amplitude",comments="")
