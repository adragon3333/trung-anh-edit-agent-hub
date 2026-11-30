import sys,json,os,wave
from pathlib import Path
import glob
sys.path[:0]=glob.glob(r'C:\Users\Admin\Documents\Codex\2026-11-20\https-github-com-bodila51-gtavi-claudecode-2\work\uv-cache\archive-v0\*')
from faster_whisper import WhisperModel
import numpy as np
base=Path(__file__).parent
input_file=Path(sys.argv[1])
output_file=Path(sys.argv[2])
model=WhisperModel(r'C:\Users\Admin\Documents\Codex\2026-11-20\https-github-com-bodila51-gtavi-claudecode-2\work\codex-clip-cache\huggingface\hub\models--Systran--faster-whisper-small\snapshots\536b0662742c02347bc0e980a01041f333bce120',device='cpu',compute_type='int8',cpu_threads=4,local_files_only=True)
with wave.open(str(input_file)) as w: audio=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
segments,info=model.transcribe(audio,language='vi',beam_size=5,word_timestamps=True,vad_filter=False,initial_prompt='BYUS Coffee. WordPress. WooCommerce. Posts. Products. Attributes. Variations. UX Builder. Philippines. Shipping.')
rows=[]
for seg in segments:
 row={'start':seg.start,'end':seg.end,'text':seg.text,'words':[{'text':w.word,'start':w.start,'end':w.end} for w in seg.words]}
 rows.append(row); print(f'{seg.start:.2f}–{seg.end:.2f}: {seg.text}',flush=True)
json.dump({'duration':len(audio)/16000,'language':info.language,'segments':rows},open(output_file,'w',encoding='utf8'),ensure_ascii=False,indent=2)

