# Slower cut: each scene holds for its voice line plus a pause, with 0.8 s
# crossfades. Voice lines come from ../../vo/l1..l6.wav (TTS).
import subprocess, sys
O = sys.argv[1] if len(sys.argv) > 1 else '../old.mp4'
VO = sys.argv[2] if len(sys.argv) > 2 else 'voice'
X, LEAD, HOLD = 0.8, 0.6, 1.8
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
voice = [dur(f'{VO}/l{i}.wav') for i in range(1,7)]
# (source start, source end, caption overlay)
src = [(0.0,4.15,None),(5.3,11.6,'c2.png'),(12.8,18.6,'c3.png'),(38.1,43.6,'c4.png'),(44.5,48.1,'c5.png'),None]
ENC = ['-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30']
D = []
for i,(v) in enumerate(voice):
    want = LEAD + v + HOLD + (0 if i == 5 else X/2)
    if i == 5: want = 11.2
    D.append(want)
    if src[i] is None: 
        subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate','30','-i','end/%04d.jpg',*ENC,f'w_{i}.mp4'],check=True); continue
    s,e,ov = src[i]; pad = max(0, want - (e - s))
    vf = f'tpad=stop_mode=clone:stop_duration={pad:.3f},trim=duration={want:.3f}'
    cmd = ['ffmpeg','-loglevel','error','-y','-ss',str(s),'-to',str(e),'-i',O]
    if ov: cmd += ['-i',ov,'-filter_complex',f'[0:v][1]overlay=0:0,{vf}']
    else: cmd += ['-vf',vf]
    subprocess.run(cmd+['-an',*ENC,f'w_{i}.mp4'],check=True)
D = [dur(f'w_{i}.mp4') for i in range(6)]
ins = sum([['-i',f'w_{i}.mp4'] for i in range(6)],[]) + sum([['-i',f'{VO}/l{i}.wav'] for i in range(1,7)],[])
f=[]; prev='0:v'; acc=D[0]; starts=[0.0]
for i in range(1,6):
    off = acc - X; starts.append(off); out = f'x{i}' if i<5 else 'vout'
    f.append(f'[{prev}][{i}:v]xfade=transition=fade:duration={X}:offset={off:.3f}[{out}]'); prev=out; acc = off + D[i]
for i in range(6):
    ms = int((starts[i] + LEAD + (0.0 if i == 0 else 0.0)) * 1000)
    f.append(f'[{6+i}:a]adelay={ms}|{ms}[a{i}]')
f.append(''.join(f'[a{i}]' for i in range(6)) + f'amix=inputs=6:normalize=0,apad,atrim=0:{acc:.3f}[aout]')
subprocess.run(['ffmpeg','-loglevel','error','-y',*ins,'-filter_complex',';'.join(f),'-map','[vout]','-map','[aout]',*ENC,
  '-c:a','aac','-b:a','192k','-movflags','+faststart','joblock-trade-contractors.mp4'],check=True)
print('scene starts', [round(x,2) for x in starts], 'total', round(acc,2))
