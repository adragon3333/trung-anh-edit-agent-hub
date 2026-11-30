# Trang chi tiết và sound grid

Đã thay popup bằng các trang có URL riêng, breadcrumb, sidebar và nội dung cuộn theo trang. Không còn phần tử dialog, showModal hoặc lớp backdrop. Home giữ nguyên menu và các section đã sửa trước.

URL: /studio, /skills/saas, /skills/land, /sounds/threads, /sounds/earshot, /tools/subtitles, /tools/mixer. Nút mở công cụ được nâng cấp thành link để hỗ trợ mở tab mới. Navigation có History API, Back/Forward, title và sidebar active. Server phục vụ trực tiếp các URL khi refresh hoặc mở từ link.

Sound dùng lưới thẻ: cover đồ họa theo nhóm, nút Nghe demo lớn, tên/mô tả, metadata, tải file và cue. Earshot vẫn đủ 922 thiết kế, lọc và phân trang 40/card page; Threads tách riêng 134 file. Sound đang phát có trạng thái trên card và có thể bấm để dừng, đổi trang/dổi sound sẽ dừng sound cũ. Họa tiết sóng là đồ họa minh họa, không phải dữ liệu waveform phân tích từ file.

Earshot chưa có WAV sẽ tạo demo theo ID lần đầu rồi phát/cache. Sound có sẵn phát ngay từ file local. Không ghi tất cả 922 file là đã render.

DOM integration kiểm tra không có dialog, 7 route HTTP 200, direct entry /sounds/earshot, Back/Forward, sidebar state, grid 40 Earshot / 134 Threads, play/pause và mở mọi module. Kết quả tại DETAIL-PAGES-QA.json. Chưa kiểm tra trực quan: kết nối tab báo Local browser access is unavailable; không sử dụng native computer control.


Cập nhật mới nhất: đã cache đủ 922 demo MP3 chính thức (~29.13 MiB). Nghe phát trực tiếp file local, không tạo job. Xuất WAV/tạo take mới là thao tác riêng. Mô tả tạo demo lần đầu ở các bản trước đã được thay thế. Xem INSTANT-DEMO-NOTES.md và INSTANT-DEMO-QA.json.
