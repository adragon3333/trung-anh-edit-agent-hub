from pathlib import Path
for name in ['README.md','EARSHOT-LIBRARY-NOTES.md','DETAIL-PAGES-NOTES.md']:
 p=Path('outputs/edit-agent-hub')/name;s=p.read_text(encoding='utf-8')
 s+='\n\nCập nhật mới nhất: đã cache đủ 922 demo MP3 chính thức (~29.13 MiB). Nghe phát trực tiếp file local, không tạo job. Xuất WAV/tạo take mới là thao tác riêng. Mô tả tạo demo lần đầu ở các bản trước đã được thay thế. Xem INSTANT-DEMO-NOTES.md và INSTANT-DEMO-QA.json.\n'
 p.write_text(s,encoding='utf-8')
