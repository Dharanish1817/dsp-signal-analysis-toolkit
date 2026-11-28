# DSP Signal Analysis Toolkit

Reconstructed Python and MATLAB prototype for FFT spectrum analysis and FIR/IIR filtering.

## Run
Install with `pip install -r requirements.txt`, then run `python dsp.py` to generate comparison.png. Run `python -m pytest` for tests. MATLAB users can run `demo.m` with Signal Processing Toolbox.

Synthetic demo: 1000 Hz sampling, 50 Hz desired tone, 200 Hz interference, 100 Hz cutoff, FIR order 64 and Butterworth order 4. Causal filtering introduces startup transients and phase delay. Original measurements are unavailable; tests and MATLAB execution have not yet been verified.
