from pathlib import Path
p=Path('outputs/edit-agent-hub/public/hyperframes-hub.js');s=p.read_text(encoding='utf-8').replace("type=$('#hf-item-type').value;","type=$('#hf-item-type').value||'all';")
p.write_text(s,encoding='utf-8')
