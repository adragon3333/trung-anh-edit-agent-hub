from pathlib import Path
import json
p=Path('outputs/edit-agent-hub/public/app.js')
s=p.read_text(encoding='utf-8')
button='<button class="secondary" id="saas-render">Render template MP4</button>'
while button+button in s:s=s.replace(button+button,button)
s=s.replace("subtitles:['subtitles','translate','burn']","subtitles:['subtitles','translate','export','burn']")
s=s.replace("translate:'Dịch phụ đề',burn:","translate:'Dịch phụ đề',export:'Xuất lại phụ đề',burn:")
s=s.replace('<button class="secondary" id="save-transcript">Lưu chỉnh sửa</button>','<button class="secondary" id="save-transcript">Lưu chỉnh sửa</button><button class="secondary" id="export-sub">Xuất lại SRT / ASS</button>')
s=s.replace("if(e.target.id==='burn-sub')", "if(e.target.id==='export-sub'){await api('/api/transcript',{id:currentTranscript(),segments:state.transcript.segments});await submit('export',{transcript:currentTranscript()})}\n if(e.target.id==='burn-sub')")
p.write_text(s,encoding='utf-8')
