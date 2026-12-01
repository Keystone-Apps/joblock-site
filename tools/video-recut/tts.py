import sys, numpy as np, soundfile as sf, sherpa_onnx as s
import os
m=os.environ.get('KOKORO_DIR','kokoro-multi-lang-v1_0').rstrip('/')+'/'
c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=s.OfflineTtsKokoroModelConfig(model=m+'model.onnx',voices=m+'voices.bin',tokens=m+'tokens.txt',data_dir=m+'espeak-ng-data',dict_dir=m+'dict',lexicon=m+'lexicon-joblock.txt'),num_threads=2))
T=s.OfflineTts(c)
def say(text, sid, speed, out):
    a=T.generate(text, sid=sid, speed=speed); sf.write(out, np.array(a.samples), a.sample_rate)
if __name__=='__main__':
    say(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
