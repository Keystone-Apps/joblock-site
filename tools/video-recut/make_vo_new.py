# Builds the six voice lines with Supertonic 3 voice M2 (sid 6). Questions get
# several takes and keep the one whose last word rises most.
import sys, numpy as np, soundfile as sf, librosa
sys.path.insert(0, __import__('os').path.dirname(__file__)); from st import say
SID, SPEED, STEPS, GAP = 6, 0.95, 16, 0.28
LINES = [
 ["Found more to fix?", "Send the extra work and the price.", "Your customer approves it on their phone, before you start."],
 ["Snap the receipt at the supply store.", "JobLock shows what's left on the job."],
 ["Solo is thirty-nine dollars a month.", "Crew is seventy-nine.", "Try JobLock free for fourteen days. No card needed.", "get job lock dot com."],
]
def trim(y, sr):
    yt, _ = librosa.effects.trim(y, top_db=40); return yt
def rise(y, sr):
    y16 = librosa.resample(y, orig_sr=sr, target_sr=16000)
    f0,_,_ = librosa.pyin(y16, fmin=65, fmax=200, sr=16000, frame_length=1024, hop_length=160)
    v = f0[~np.isnan(f0)]
    if len(v) < 12: return 0
    n = max(6, len(v)//4); return np.max(v[-n:]) / np.median(v[:-n])
def piece(text):
    best = None
    takes = 8 if text.endswith('?') else 1
    for k in range(takes):
        sr = say(text, SID, '_piece.wav', speed=SPEED, steps=STEPS); y, sr = sf.read('_piece.wav')
        y = trim(y, sr); score = rise(y, sr) if takes > 1 else 0
        if best is None or score > best[0]: best = (score, y, sr)
    if takes > 1:
        print(f'  "{text}" best rise x{best[0]:.2f}')
        if best[0] < 1.15:  # no take rose enough: add the rise by hand
            sys.path.insert(0, __import__('os').path.dirname(__file__) or '.')
            try: from qrise import rise as addrise
            except ImportError: raise
            sf.write('_q.wav', best[1], best[2]); addrise('_q.wav', '_q.wav', 4.0); y, sr = sf.read('_q.wav')
            best = (best[0], y, sr); print('    added a rise by hand')
    return best[1], best[2]
ONLY = [int(a) for a in sys.argv[1:]]
for i, parts in enumerate(LINES, 1):
    if ONLY and i not in ONLY: continue
    ys = []; marks = []; t = 0.0
    for p in parts:
        y, sr = piece(p); marks.append(round(t, 2)); ys += [y, np.zeros(int(GAP*sr))]; t += len(y)/sr + GAP
    out = np.concatenate(ys[:-1]); sf.write(f'new{i}.wav', out, sr)
    print(f'line {i}: {len(out)/sr:.2f}s, phrase starts {marks}')
