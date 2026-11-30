from pathlib import Path
p=Path('outputs/edit-agent-hub/public/app.js');s=p.read_text(encoding='utf-8')
s=s.replace("title:'Earshot Sound Lab'","title:'Thư viện Earshot'")
s=s.replace("desc:'Mô tả tiếng bạn cần. Tạo take mới bằng CPU ngay trên máy.'","desc:'922 thiết kế âm thanh chia nhóm: UI, chuyển động, game, môi trường và âm nhạc.'")
s=s.replace("'THREADS + EARSHOT'","'THREADS SFX'").replace("heading('Kho âm thanh của bạn.'","heading('Thư viện SFX Threads.'")
s=s.replace('<option>Earshot</option>','')
s=s.replace("state.catalog.filter(a=>a.name.toLowerCase().includes(q)","state.catalog.filter(a=>a.source==='Threads'&&a.name.toLowerCase().includes(q)")
old=";renderJobs();}\n}\nfunction renderLibrary"
assert old in s
s=s.replace(old,";renderJobs();}\n document.dispatchEvent(new CustomEvent('studio-panel',{detail:state.active}));\n}\nfunction renderLibrary")
s=s.replace("if(JSON.stringify(previous)!==JSON.stringify(state.jobs))renderJobs();","if(JSON.stringify(previous)!==JSON.stringify(state.jobs)){renderJobs();document.dispatchEvent(new CustomEvent('hub-jobs'));}")
p.write_text(s,encoding='utf-8')
p=Path('outputs/edit-agent-hub/public/index.html');s=p.read_text(encoding='utf-8')
s=s.replace('<a href="#sound-tools">Âm thanh & SFX</a>','<a href="#sound-tools">SFX Threads</a><a href="#earshot-sounds">Thư viện Earshot · 922 sound</a>',1)
s=s.replace('<section id="workflows"', '<section id="earshot-sounds" class="store-section"><div class="store-section-head"><div><span class="section-kicker">LEONXLNX / EARSHOT</span><h2>Earshot — Thư viện sound riêng</h2></div><button class="view-all" data-open="earshot">Khám phá 922 sound</button></div><p class="hint">Danh mục đầy đủ từ repo Earshot. Chọn một thiết kế để tạo WAV và nghe tại máy; các file đã tạo được giữ riêng với SFX Threads.</p><div id="earshot-domains" class="ear-domain-grid"></div></section><section id="workflows"',1)
s=s.replace('<script type="module" src="/storefront.js"></script>','<link rel="stylesheet" href="/earshot-library.css"><script type="module" src="/storefront.js"></script><script type="module" src="/earshot-library.js"></script>')
p.write_text(s,encoding='utf-8')
p=Path('outputs/edit-agent-hub/public/storefront.js');s=p.read_text(encoding='utf-8').replace("info:'WAV · Tạo tại máy'","info:'922 thiết kế · WAV local'").replace("title:'Earshot — Tạo hiệu ứng âm thanh từ ý tưởng'","title:'Earshot — Khám phá 922 thiết kế âm thanh'")
p.write_text(s,encoding='utf-8')
