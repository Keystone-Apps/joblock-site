# Adds a natural upward glide to the end of a spoken yes/no question.
import sys, numpy as np, soundfile as sf, pyworld as pw
def rise(inp, out, semis=4.0, tail=0.45):
    y, sr = sf.read(inp); y = y.astype(np.float64)
    if y.ndim > 1: y = y.mean(axis=1)
    f0, t = pw.harvest(y, sr, f0_floor=60, f0_ceil=300, frame_period=5.0)
    sp = pw.cheaptrick(y, f0, t, sr); ap = pw.d4c(y, f0, t, sr)
    voiced = np.where(f0 > 0)[0]
    end = voiced[-1]; start = max(voiced[0], end - int(tail*1000/5))
    base = np.median(f0[voiced[voiced < start]]) if np.any(voiced < start) else np.median(f0[voiced])
    nf = f0.copy()
    for k in range(start, len(f0)):
        if f0[k] > 0:
            x = np.clip((k-start)/max(1,end-start), 0, 1)
            nf[k] = base * 2 ** (semis/12 * x**1.3)
    # smooth the joint into the rise
    out_y = pw.synthesize(nf, sp, ap, sr, 5.0)
    sf.write(out, out_y/np.max(np.abs(out_y))*0.95, sr)
if __name__ == '__main__': rise(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv)>3 else 4.0)
