# Trung Anh Học AI — Local Edit Agent Hub

5 nhóm đã duyệt: SaaS Animation, Vẽ lô BĐS, SFX Threads, Sub & dịch sub, Earshot.

Mở `Start-Studio.cmd`, truy cập http://localhost:4317. Server chỉ nghe 127.0.0.1. Cửa sổ chạy server cần được giữ mở. Nếu server đã chạy, chỉ mở URL. Không publish site.

## Chức năng

- SaaS: xem video SRT thực, sao chép template HyperFrames, đổi tên miền, lưu brief, tải ZIP và copy prompt. Có render template bằng CLI local. Brief chưa tự viết lại các scene: cần agent chỉnh source.
- Vẽ lô: upload footage, chọn 3–30 đỉnh ranh ở frame đầu, reveal vàng cam, fill nhẹ, nhãn, tracking LK + RANSAC homography. Render thử tối đa 120 giây và tải tracking JSON. Cần kiểm tra drift; không suy ra diện tích hoặc ranh pháp lý.
- Threads: 134 SFX preview từ source trên máy; nghe, tìm, yêu thích, tải, đặt cue ms. Không sao chép/mất source Threads.
- Earshot 1.0.0: đã cài vào Python environment riêng, tạo WAV bằng mô tả tiếng Anh, seed, duration. Report + file thật, thêm vào thư viện. Chưa cài listening extras / MCP server.
- Sub: faster-whisper small CPU int8, timestamp từng từ, sửa text, xuất JSON/SRT/VTT/ASS; highlight từ đúng mốc ASR. Chèn sub vào MP4 bằng FFmpeg. Nhận dạng có thể sai, cần nghe và sửa. Bản dịch Google Translate cần Internet, gửi chữ ra provider, giữ mốc câu.
- Mix: video + cue SFX + voice/BGM riêng, giữ/tắt audio gốc; AAC 192k, limiter, video copy. Không chọn BGM vẫn giữ SFX.
- Tác vụ: log, hủy cây tiến trình, lưu kết quả vào data/<job-id>, mở lại khi khởi động server.

## Nguồn và runtime

Python: `../../work/edit-agent-env/Scripts/python.exe` (3.12); Earshot source `../../work/earshot`, commit 7a7f7c5c70d4a763a1eca4b3666af7c77e313f97, MIT. Skill Earshot và editvelobds cài trong `skills/` của project, không sửa global skills.

Threads: `C:/Users/Admin/Documents/Codex/2026-11-04/https-github-com-tamhihihi-threadviral-ver2/work/repo-b`. Đường dẫn asset giữ theo manifest. Các file A/V Threads này là preview; thông tin bản quyền của từng file chưa được xác minh độc lập.

FFmpeg: `C:/vonia/bin/ffmpeg.exe`. FFprobe và browser HyperFrames dùng runtime có sẵn trong `../../work/`. Whisper model dùng cache local của project gtavi; đường dẫn xem server.py. Nếu chuyển máy cần cấu hình lại các đường dẫn trong server.py và worker.py.

Không gọi Gemini/Codex từ trình duyệt hoặc giả lập agent. Prompt + ZIP là cách chuyển việc cho agent đang dùng. Không có API key nào được nhúng.

Giao diện tham chiếu bố cục editornghiepdu.vn, dùng tên Trung Anh Học AI, nội dung và đồ họa riêng. Chưa mang thương hiệu, số liệu bán hàng hay tài nguyên trả phí của site tham chiếu.

## Thư viện Earshot riêng

Mở mục Earshot ở trang chủ hoặc trong studio: 922 thiết kế lấy từ `earshot.sounds.rows()` của repo đã cài. 5 nhóm UI / Motion / Game / Ambience / Music, thêm lọc loại tiếng và họ âm thanh. Thiết kế có thể thuộc nhiều nhóm. Tạo WAV theo đúng ID khi nghe lần đầu, giữ cache qua các lần mở server, tải WAV và thêm cue. Chức năng tạo theo mô tả nằm ở tab riêng. Thư viện Threads chỉ hiển thị nguồn Threads. Chi tiết kiểm tra trong EARSHOT-LIBRARY-QA.json.


Cập nhật mới nhất: đã cache đủ 922 demo MP3 chính thức (~29.13 MiB). Nghe phát trực tiếp file local, không tạo job. Xuất WAV/tạo take mới là thao tác riêng. Mô tả tạo demo lần đầu ở các bản trước đã được thay thế. Xem INSTANT-DEMO-NOTES.md và INSTANT-DEMO-QA.json.

## HyperFrames Studio

Trang /tools/hyperframes bổ sung theo yêu cầu mới, nâng tổng thành 6 nhóm. Quản lý project, 9 templates chính thức + SRT, 448 blocks/components, import/export ZIP, check và render MP4. Editor mở tab riêng theo cơ chế HyperFrames. Đã chạy thử luồng thật; xem HYPERFRAMES-NOTES.md và HYPERFRAMES-QA.json.
