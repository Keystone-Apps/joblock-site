import numpy as np, soundfile as sf, sherpa_onnx as s
import os
d=os.environ.get('SUPERTONIC_DIR','sherpa-onnx-supertonic-3-tts-int8-2026-05-11').rstrip('/')+'/'
_t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(
  duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',
  vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin'),num_threads=4)))
def say(text,sid,out,speed=1.0,steps=16):
    g=s.GenerationConfig(); g.sid=sid; g.num_steps=steps; g.speed=speed; g.extra["lang"]="en"
    a=_t.generate(text,g); sf.write(out,np.array(a.samples),a.sample_rate); return a.sample_rate
