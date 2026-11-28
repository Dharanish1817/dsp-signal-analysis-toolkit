# Method

FFT uses a one-sided amplitude spectrum with DC and Nyquist excluded from doubling. Frequency resolution is fs/N. FIR uses a windowed low-pass design (order 64); IIR uses a fourth-order Butterworth in second-order sections. Both are causal, with startup transients. RMS and dominant frequency are descriptive metrics, not a calibrated SNR estimate. CSV input must be uniformly sampled and contain a header and one amplitude column. WAV stereo is averaged to mono. Generated examples are synthetic, not recovered sensor measurements.
