from pathlib import Path
import json,shutil
root=Path('outputs/edit-agent-hub');repo=Path('work/hyperframes-repo');items=[];templates=[{'name':'blank','title':'Blank Project','description':'Composition trắng để bắt đầu với HTML và GSAP.'}]
registry=json.loads((repo/'registry/registry.json').read_text(encoding='utf-8'))
for item in registry['items']:
 name=item['name'];kind=item['type'].split(':')[-1];p=repo/'registry'/({'block':'blocks','component':'components','example':'examples'}[kind])/name/'registry-item.json'
 meta=json.loads(p.read_text(encoding='utf-8')) if p.exists() else item
 row={k:meta[k] for k in ('name','title','description','tags','family','duration','dimensions') if k in meta};row.update(type=kind)
 if kind=='example':templates.append(row)
 else:items.append(row)
(root/'public/hyperframes-catalog.json').write_text(json.dumps({'repository':'https://github.com/heygen-com/hyperframes','commit':'afa27ba73510efb2a8bf246914c5ac123ac01d38','license':'Apache-2.0','templates':templates,'items':items},ensure_ascii=False),encoding='utf-8')
shutil.copy2(repo/'LICENSE',root/'skills/HYPERFRAMES-LICENSE')
p=root/'public/app.js';s=p.read_text(encoding='utf-8');end="meta:'SFX generator',color:'earshot'}];";assert end in s
s=s.replace(end,"meta:'SFX generator',color:'earshot'},{id:'hyperframes',cat:'motion',title:'HyperFrames Studio',tag:'HEYGEN / HYPERFRAMES',desc:'Tạo project, mở timeline editor, thêm component và render HTML thành MP4.',meta:'Editor / Preview / Render',color:'motion'}];")
s=s.replace("['workspace','Tổng quan & tác vụ'],...groups", "['workspace','Tổng quan & tác vụ'],...groups")
s=s.replace("<b>05</b><span>Bộ công cụ", "<b>${String(groups.length).padStart(2,'0')}</b><span>Bộ công cụ")
s=s.replace("if(state.active==='saas'){", "if(state.active==='hyperframes'){panel.innerHTML=heading('HyperFrames Studio','Đang tải project và thư viện…')+'<div class=\"empty\"><span class=\"busy-spinner\"></span>Đang kết nối HyperFrames…</div>';}\n if(state.active==='saas'){")
s=s.replace("saas:['saas']}","saas:['saas'],hyperframes:['hyperframes']}")
s=s.replace("saas:'Đóng gói SaaS'", "saas:'Đóng gói SaaS',hyperframes:'HyperFrames'")
p.write_text(s,encoding='utf-8')
p=root/'public/storefront.js';s=p.read_text(encoding='utf-8');s=s.replace("const meta={saas:","const meta={hyperframes:{cover:'hyperframes.svg',title:'HyperFrames Studio — Từ HTML đến video',category:'EDITOR & RENDER',short:'HYPERFRAMES',info:'448 blocks & components'},saas:")
s=s.replace("(k-active+5)%5;if(diff>2)diff-=5", "(k-active+groups.length)%groups.length;if(diff>Math.floor(groups.length/2))diff-=groups.length")
s=s.replace("['saas','land','subtitles'].includes", "['hyperframes','saas','land','subtitles'].includes")
p.write_text(s,encoding='utf-8')
p=root/'public/index.html';s=p.read_text(encoding='utf-8').replace('5 bộ công cụ','6 bộ công cụ')
s=s.replace('<a href="#skills">Tất cả skill</a>', '<a href="#skills">Tất cả skill</a><button data-open="hyperframes">HyperFrames Studio</button>')
s=s.replace('<link rel="stylesheet" href="/detail-pages.css">','<link rel="stylesheet" href="/detail-pages.css"><link rel="stylesheet" href="/hyperframes-hub.css">')
p.write_text(s,encoding='utf-8')
p=root/'public/page-shell.js';s=p.read_text(encoding='utf-8').replace("import './earshot-library.js';","import './earshot-library.js';\nimport './hyperframes-hub.js';")
p.write_text(s,encoding='utf-8')
p=root/'public/storefront.css';p.write_text(p.read_text(encoding='utf-8')+'\n.hero-slide[data-pos="3"]{transform:translate(-50%,-50%) scale(.6);opacity:0;pointer-events:none;z-index:0}\n',encoding='utf-8')
print({'templates':len(templates),'items':len(items)})
