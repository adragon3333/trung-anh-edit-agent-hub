# Earshot — Thư viện riêng

Nguồn: https://github.com/Leonxlnx/earshot và https://leonxlnx.github.io/earshot-site/.

922 ID thiết kế duy nhất được trích trực tiếp từ earshot.sounds.rows() của phiên bản đã cài, không nhập thủ công các tên đại diện. File public/earshot-catalog.json giữ đầy đủ ID, mô tả, công dụng, loại, domains, thời lượng và controls. Một sound có thể thuộc nhiều domains; số lượng nhóm không cộng thành tổng.

Nhóm: UI 365, Motion 799, Game 654, Ambience 47, Music 113. Mục riêng trên trang chủ và studio; tìm theo tên/ID/mô tả, lọc domain/kind/family, 40 dòng mỗi trang, chỉ sound đã tạo, trình nghe, tải và cue.

922 là số thiết kế có thể tạo, không phải 922 WAV đã render sẵn. Nghe lần đầu sẽ tạo sound theo đúng ID bằng CPU, sau đó dùng lại file đã có; không tải trước toàn bộ âm thanh và không dùng âm thanh gần giống để thay cho ID đã chọn. Chức năng tạo bằng mô tả vẫn ở tab riêng. Metadata sound ID được lưu qua khởi động lại.

Kho Threads hiển thị riêng 134 SFX, không trộn các WAV Earshot đã tạo. Mixer dùng được cả hai nguồn qua cue đã chọn.

Kiểm tra: 922 ID duy nhất, exact-ID render success/rise, tick/wood, pad/warm, kick/soft thành công; file WAV có audio và HTTP Range đọc được; ID không tồn tại trả 400. DOM test qua nhóm, phân trang, tìm ID, nghe cache, thêm cue, chuyển tab tạo bằng mô tả và tách Threads. Chưa kiểm tra trực quan vì công cụ truy cập tab báo không khả dụng; không fallback sang điều khiển máy theo yêu cầu người dùng.


Cập nhật mới nhất: đã cache đủ 922 demo MP3 chính thức (~29.13 MiB). Nghe phát trực tiếp file local, không tạo job. Xuất WAV/tạo take mới là thao tác riêng. Mô tả tạo demo lần đầu ở các bản trước đã được thay thế. Xem INSTANT-DEMO-NOTES.md và INSTANT-DEMO-QA.json.
