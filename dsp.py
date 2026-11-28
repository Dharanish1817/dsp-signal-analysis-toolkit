import numpy as np
from scipy.signal import firwin, butter, lfilter, sosfilt

def spectrum(x, fs):
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or len(x) == 0 or fs <= 0:
        raise ValueError("Expected nonempty 1D signal and positive sampling rate")
    a = np.abs(np.fft.rfft(x)) / len(x)
    a[1:-1 if len(x)%2 == 0 else None] *= 2
    return np.fft.rfftfreq(len(x), 1/fs), a

def filters(x, fs, cutoff, fir_order=64, iir_order=4):
    if not 0 < cutoff < fs/2:
        raise ValueError("Cutoff must be below Nyquist")
    return (lfilter(firwin(fir_order+1, cutoff, fs=fs), [1], x),
            sosfilt(butter(iir_order, cutoff, fs=fs, output="sos"), x))

def main():
    import matplotlib.pyplot as plt
    fs = 1000
    t = np.arange(fs*2)/fs
    x = np.sin(2*np.pi*50*t)+0.5*np.sin(2*np.pi*200*t)
    fir, iir = filters(x, fs, 100)
    fig, axes = plt.subplots(2, 1, figsize=(10,7))
    for name, y in [("Input",x),("FIR",fir),("IIR",iir)]:
        axes[0].plot(t[:100], y[:100], label=name)
        f,a = spectrum(y[500:],fs)
        axes[1].plot(f,a,label=name)
    axes[0].set(xlabel="Seconds",ylabel="Amplitude")
    axes[1].set(xlabel="Hz",ylabel="Amplitude")
    for ax in axes: ax.legend()
    fig.tight_layout()
    fig.savefig("comparison.png")

if __name__ == "__main__":
    main()
