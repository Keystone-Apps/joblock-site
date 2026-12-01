# Joins the six scene clips with 0.3 s crossfades and lays each scene's voice
# line under it at the scene's start. Run after assemble.sh.
import subprocess
d = [float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'v_{i}.mp4'],capture_output=True,text=True).stdout) for i in range(1,7)]
X = 0.3
ins = []
for i in range(1,7): ins += ['-i', f'v_{i}.mp4']
for i in range(1,7): ins += ['-i', f'a_{i}.wav']
f = []; prev = '0:v'; acc = d[0]; starts = [0]
for i in range(1,6):
    off = acc - X; starts.append(off)
    out = f'x{i}' if i < 5 else 'vout'
    f.append(f'[{prev}][{i}:v]xfade=transition=fade:duration={X}:offset={off:.3f}[{out}]'); prev = out
    acc = off + d[i]
for i in range(6):
    ms = int(starts[i]*1000)
    f.append(f'[{6+i}:a]afade=t=in:d=0.05,afade=t=out:st={max(0,d[i]-0.08) if i < 5 else 5.6}:d=0.08,adelay={ms}|{ms}[a{i}]')
f.append(''.join(f'[a{i}]' for i in range(6)) + f'amix=inputs=6:normalize=0,atrim=0:{acc:.3f}[aout]')
subprocess.run(['ffmpeg','-loglevel','error','-y',*ins,'-filter_complex',';'.join(f),'-map','[vout]','-map','[aout]',
  '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k',
  '-movflags','+faststart','joblock-trade-contractors.mp4'], check=True)
