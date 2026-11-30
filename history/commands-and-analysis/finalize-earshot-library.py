from pathlib import Path
p=Path('outputs/edit-agent-hub/public/earshot-library.js');s=p.read_text(encoding='utf-8')
s=s.replace("$('#panel').innerHTML=chrome()+originalGenerator;return","$('#panel').innerHTML=chrome()+originalGenerator;renderJobs();return")
s=s.replace("originalGenerator=$('#panel').innerHTML;mode='library';","originalGenerator=$('#panel').innerHTML.replace('data-open=\"threads\">Xem thư viện của bạn','data-ear-tab=\"library\">Xem danh mục Earshot');for(const j of state.jobs.filter(x=>x.type==='earshot'&&x.sound))pending.set(j.sound,j);mode='library';")
p.write_text(s,encoding='utf-8')
p=Path('outputs/edit-agent-hub/public/storefront.js');s=p.read_text(encoding='utf-8').replace("state.catalog.filter(a=>a.name.toLowerCase().includes(q))","state.catalog.filter(a=>a.source==='Threads'&&a.name.toLowerCase().includes(q))")
p.write_text(s,encoding='utf-8')
p=Path('outputs/edit-agent-hub/README.md');s=p.read_text(encoding='utf-8');s+='\n## Thư viện Earshot riêng\n\nMở mục Earshot ở trang chủ hoặc trong studio: 922 thiết kế lấy từ `earshot.sounds.rows()` của repo đã cài. 5 nhóm UI / Motion / Game / Ambience / Music, thêm lọc loại tiếng và họ âm thanh. Thiết kế có thể thuộc nhiều nhóm. Tạo WAV theo đúng ID khi nghe lần đầu, giữ cache qua các lần mở server, tải WAV và thêm cue. Chức năng tạo theo mô tả nằm ở tab riêng. Thư viện Threads chỉ hiển thị nguồn Threads. Chi tiết kiểm tra trong EARSHOT-LIBRARY-QA.json.\n'
p.write_text(s,encoding='utf-8')
