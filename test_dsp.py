import numpy as np
from dsp import spectrum, filters

def test_peak():
    t=np.arange(1000)/1000
    f,a=spectrum(np.sin(2*np.pi*50*t),1000)
    assert f[a.argmax()]==50
    assert np.isclose(a.max(),1)

def test_attenuation():
    t=np.arange(2000)/1000
    x=np.sin(2*np.pi*200*t)
    for y in filters(x,1000,100):
        assert np.std(y[500:]) < 0.1

def test_dc_and_nyquist():
    f,a=spectrum(np.ones(8),8)
    assert np.isclose(a[0],1) and np.allclose(a[1:],0)
    f,a=spectrum((-1.)**np.arange(8),8)
    assert f[-1]==4 and np.isclose(a[-1],1)
