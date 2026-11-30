from pathlib import Path
p=Path('outputs/edit-agent-hub/public/app.js')
s=p.read_text(encoding='utf-8')
s=s.replace('<button class="secondary" id="saas-prompt">Copy prompt cho agent</button>','<button class="secondary" id="saas-render">Render template MP4</button><button class="secondary" id="saas-prompt">Copy prompt cho agent</button>')
s=s.replace("if(e.target.id==='saas-create')","if(['saas-create','saas-render'].includes(e.target.id))")
s=s.replace("submit('saas',{brand:","submit('saas',{render:e.target.id==='saas-render',sfx:$('#saas-sfx').checked,brand:")
p.write_text(s,encoding='utf-8')

s=s.replace("state.jobs=await api('/api/jobs');renderJobs();", "state.jobs=await api('/api/jobs');if(JSON.stringify(previous)!==JSON.stringify(state.jobs))renderJobs();")
p.write_text(s,encoding='utf-8')
