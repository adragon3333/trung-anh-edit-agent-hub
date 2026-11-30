from pathlib import Path
p=Path('outputs/edit-agent-hub/public/hyperframes-hub.js');s=p.read_text(encoding='utf-8')
old='''<button class="primary" data-hf-action="preview" data-project="${p.id}">${p.previewRunning?'Mở lại editor':'Khởi động editor'}</button>${p.previewRunning?`<a class="secondary" href="${p.previewUrl}" target="_blank" rel="noreferrer">Mở editor trong tab riêng</a><button class="secondary" data-hf-embed="${p.id}">Xem editor tại đây</button>'''
new='''${p.previewRunning?`<a class="primary" href="${p.previewUrl}" target="_blank" rel="noreferrer">Mở editor</a>`:`<button class="primary" data-hf-action="preview" data-project="${p.id}">Khởi động editor</button>`}${p.previewRunning?`'''
assert old in s;s=s.replace(old,new)
a=s.index('function embed(p){');b=s.index('async function submit',a)
s=s[:a]+'''function embed(p){if(!p?.previewUrl)return;$('#hf-editor').innerHTML=`<div class="hf-editor-ready"><div><span class="eyebrow">EDITOR ĐÃ SẴN SÀNG</span><h3>${esc(p.name)}</h3><p>Mở timeline editor trong tab riêng để chỉnh sửa project. Các thay đổi được lưu trực tiếp vào project này.</p></div><a class="primary" href="${p.previewUrl}" target="_blank" rel="noreferrer">Mở editor HyperFrames</a></div>`;$('#hf-editor').scrollIntoView({block:'start',behavior:'smooth'})}
'''+s[b:]
s=s.replace("if(b.dataset.hfEmbed)embed(findProject(b.dataset.hfEmbed));",'')
p.write_text(s,encoding='utf-8')
p=Path('outputs/edit-agent-hub/public/hyperframes-hub.css');p.write_text(p.read_text(encoding='utf-8')+'\n.hf-editor-ready{padding:24px;background:#ecf2e5;border:1px solid #d5dfc6;border-radius:13px;display:flex;align-items:center;justify-content:space-between;gap:25px}.hf-editor-ready h3{font-size:20px;letter-spacing:-.5px;margin:8px 0}.hf-editor-ready p{font-size:12px;line-height:1.8;color:#849575;margin:0;max-width:540px}.hf-editor-ready a{flex-shrink:0;font-size:12px;white-space:nowrap}@media(max-width:700px){.hf-editor-ready{display:block;padding:20px}.hf-editor-ready a{display:inline-block;margin-top:16px}}\n',encoding='utf-8')
