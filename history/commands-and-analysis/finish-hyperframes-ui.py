from pathlib import Path
root=Path('outputs/edit-agent-hub')
p=root/'public/hyperframes-hub.js';s=p.read_text(encoding='utf-8')
s=s.replace('<div id="hf-projects" class="hf-projects"></div>','<label for="hf-quality">Chất lượng render</label><select id="hf-quality"><option value="draft">Draft · Render thử nhanh</option><option value="looks">Looks · Cân bằng chất lượng</option><option value="delivery">Delivery · Bản xuất cuối</option></select><div id="hf-projects" class="hf-projects"></div>')
s=s.replace("quality:'draft'},b)","quality:$('#hf-quality')?.value||'draft'},b)")
p.write_text(s,encoding='utf-8')
p=root/'public/index.html';s=p.read_text(encoding='utf-8')
s=s.replace('<button class="view-all" data-open="workspace">Mở workspace</button>','<button class="view-all" data-open="hyperframes">Mở HyperFrames</button>')
p.write_text(s,encoding='utf-8')
Path(root/'public/home-v2.html').write_text(s,encoding='utf-8')
p=root/'AGENTS.md';s=p.read_text(encoding='utf-8').replace('Phạm vi đã duyệt: 5 nhóm SaaS HyperFrames, editvelobds, Threads SFX, sub/dịch sub, Earshot. Không thêm nhóm ngoài phạm vi khi chưa được yêu cầu.','Phạm vi hiện tại: 6 nhóm — 5 nhóm đã duyệt (SaaS, editvelobds, Threads SFX, sub/dịch sub, Earshot) và HyperFrames Studio vừa được người dùng yêu cầu tích hợp. Không thêm nhóm khác khi chưa được yêu cầu.')
s+='\nHyperFrames tích hợp tại /tools/hyperframes; adapter hyperframes_runtime.py gọi launcher CLI 0.9.102, không chạy npm scripts của project nhập. Dùng --no-open khi mở preview, không tự mở native browser. Project trong data/hyperframes/projects; native editor chạy localhost riêng, URL phải có #project/<cwd-name>. 9 templates + SRT riêng, 210 blocks và 238 components. Import ZIP kiểm tra path/symlink và giới hạn dung lượng. Các job cùng một project phải chạy tuần tự.\n'
p.write_text(s,encoding='utf-8')
