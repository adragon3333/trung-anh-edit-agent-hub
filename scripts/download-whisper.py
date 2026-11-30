from pathlib import Path
import os
root=Path(__file__).resolve().parents[1]
os.environ.setdefault('HF_HOME',str(root/'.runtime/huggingface'))
from huggingface_hub import snapshot_download
print(snapshot_download('Systran/faster-whisper-small',revision='536b0662742c02347bc0e980a01041f333bce120',local_dir=root/'.runtime/models/whisper-small',allow_patterns=['config.json','model.bin','tokenizer.json','vocabulary.*','preprocessor_config.json']))
