# Builds the ~62 s cut from the 47 s cut in PR #8 plus two new scenes and a new end card.
# Order: 1-4 (from the 47 s cut, up to 29.9 s) -> extra work -> receipts -> 5 (set up) -> new end card.
# 0.8 s crossfades, as in assemble2.py. New voice lines start 0.6 s into their scene.
import subprocess, sys
OLD, B, A, END, VO = sys.argv[1:6]          # 47 s mp4, frame dirs b/a/end, voice dir (n1 n2 n3)
X, LEAD = 0.8, 0.6
CUT = 29.9      # crossfade into old scene 5 started here (scene 4 fully on screen, silence)
S5_IN, S5_OUT = 30.7, 35.5   # old scene 5 fully on screen; end card crossfade started at 35.5
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30']
def run(*a): subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *a], check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

run('-i', OLD, '-t', str(CUT), '-an', *ENC, 'p1.mp4')
run('-i', OLD, '-t', str(CUT), '-vn', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', 'p1.wav')
for d, name in [(B, 'b'), (A, 'a'), (END, 'end')]:
    run('-framerate', '30', '-i', f'{d}/%04d.jpg', *ENC, f'{name}.mp4')
run('-ss', str(S5_IN), '-to', str(S5_OUT), '-i', OLD, '-an', '-vf', f'tpad=start_mode=clone:start_duration={X}', *ENC, 's5.mp4')
run('-ss', str(CUT), '-to', str(S5_OUT), '-i', OLD, '-vn', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', 's5.wav')

clips = ['p1.mp4', 'b.mp4', 'a.mp4', 's5.mp4', 'end.mp4']
D = [dur(c) for c in clips]
starts = [0.0]; acc = D[0]; f = []; prev = '0:v'
for i in range(1, len(clips)):
    off = acc - X; starts.append(off); out = f'x{i}' if i < len(clips) - 1 else 'vout'
    f.append(f'[{prev}][{i}:v]xfade=transition=fade:duration={X}:offset={off:.3f}[{out}]'); prev = out; acc = off + D[i]
# audio: old 1-4, new B, new A, old 5, new end
aud = [('p1.wav', starts[0]), (f'{VO}/n1.wav', starts[1] + LEAD), (f'{VO}/n2.wav', starts[2] + LEAD), ('s5.wav', starts[3]), (f'{VO}/n3.wav', starts[4] + LEAD)]
ins = sum([['-i', c] for c in clips], []) + sum([['-i', a] for a, _ in aud], [])
n = len(clips)
for k, (_, at) in enumerate(aud):
    ms = int(round(at * 1000)); f.append(f'[{n + k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{k}]')
f.append(''.join(f'[a{k}]' for k in range(len(aud))) + f'amix=inputs={len(aud)}:normalize=0,apad,atrim=0:{acc:.3f}[aout]')
run(*ins, '-filter_complex', ';'.join(f), '-map', '[vout]', '-map', '[aout]', *ENC, '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'joblock-trade-contractors.mp4')
print('scene starts', [round(s, 2) for s in starts], 'total', round(acc, 2))
