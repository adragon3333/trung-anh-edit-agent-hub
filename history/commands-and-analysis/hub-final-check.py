import json
from pathlib import Path
import urllib.request
p=Path('outputs/edit-agent-hub/public/app.js')
s=p.read_text(encoding='utf-8').replace('Bản này đóng gói template và brief. Viết nội dung/scene mới và render HyperFrames cần agent chạy trên project nguồn; không tự đổi toàn bộ video từ một câu brief.','Render xuất lại template với tên miền và lựa chọn SFX ở trên. Nội dung/scene mới cần agent chỉnh source. Yêu cầu BGM được lưu trong brief; thêm track tại Timeline âm thanh.')
p.write_text(s,encoding='utf-8')
root=Path('outputs/edit-agent-hub')
report=json.loads((root/'QA-REPORT.json').read_text(encoding='utf-8'))
report['saas_render']={'id':'fe99265a1c97','video':'h264 1280x720','audio':'aac','video_duration':42.133984,'audio_duration':42.133,'full_decode':'passed','frame_review':'passed'}
report['corrected_sub_highlight']={'id':'99f29622ef8d','frame_review':'Only current word highlighted yellow; other words white'}
report['export_after_restart']={'id':'161793bc5cc0','status':'done'}
report['browser_qa']={'desktop_homepage':'passed, observed screenshot','mobile':'not tested','studio_panel':'native browser automation geometry unavailable; API workflows tested'}
(root/'QA-REPORT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
with urllib.request.urlopen('http://127.0.0.1:4317/api/status') as r:print(r.read().decode())
