from pathlib import Path
import json
root=Path('outputs/edit-agent-hub')
p=root/'public/storefront.js';s=p.read_text(encoding='utf-8').replace("$('#collection-mosaic').innerHTML=[...groups,{id:'mixer',title:'Timeline âm thanh'}].map", "$('#collection-mosaic').innerHTML=groups.map")
p.write_text(s,encoding='utf-8')
p=root/'README.md';s=p.read_text(encoding='utf-8')+'\n## HyperFrames Studio\n\nTrang /tools/hyperframes bổ sung theo yêu cầu mới, nâng tổng thành 6 nhóm. Quản lý project, 9 templates chính thức + SRT, 448 blocks/components, import/export ZIP, check và render MP4. Editor mở tab riêng theo cơ chế HyperFrames. Đã chạy thử luồng thật; xem HYPERFRAMES-NOTES.md và HYPERFRAMES-QA.json.\n'
p.write_text(s,encoding='utf-8')
p=root/'AGENTS.md';s=p.read_text(encoding='utf-8')+'\nEditor HyperFrames có X-Frame-Options SAMEORIGIN, vì vậy dùng link tab riêng; không embed iframe, không proxy gỡ header. Không mở native browser tự động. Project SRT demo sẵn trong danh sách; blank QA chỉ dùng kiểm tra runtime.\n'
p.write_text(s,encoding='utf-8')
