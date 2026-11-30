# Giao diện v2 — Trung Anh Học AI

Đã thay giao diện Edit House cũ theo phản hồi ngày 30/11/2026. Bản cũ được lưu trong backups/ui-v1.

- Menu nổi dạng pill, nhóm Khám phá / Học & hướng dẫn / Hỗ trợ với dropdown; search skill và SFX, theme sáng/tối, menu mobile.
- Hero 5 slide có vị trí trung tâm / hai bên / ngoài, tự chuyển mỗi 5.2 giây, pause khi hover/focus/ẩn tab/mở studio; nút trước/sau, dot và swipe. Slide trung tâm SaaS phát video mẫu thật, tắt tiếng.
- Mỗi skill là box ảnh, nhãn danh mục, mô tả, nút mở và yêu thích. Hover zoom ảnh, nổi box, hiện CTA; SaaS có video hover.
- Chia section: Skill của Trung Anh; Âm thanh & SFX + nghe thử; Video Workflows; mosaic thư viện; Bắt đầu nhanh; footer thương hiệu. Mỗi hàng skill có nút trượt và scroll snap.
- Loading mở trang chờ API/font/poster, skeleton thư viện, upload có phần trăm thật qua XHR, spinner gửi tác vụ và job queued/running. Lỗi kết nối có nút thử lại. Hỗ trợ reduced motion.
- Logo chữ TA tạm dùng cùng tên thương hiệu; không lấy logo, asset trả phí, giá hoặc số lượt tải từ website mẫu. Thumbnail SaaS là frame dự án thật; poster vẽ lô là minh họa.

Đã kiểm tra syntax JS và HTTP localhost. DOM integration (không mở trình duyệt hoặc điều khiển máy) kiểm tra loader, slide tự động/thủ công, filter, favorite, dropdown, theme, menu mobile, tìm SFX, mở các module và URL asset. Kết quả trong UI-V2-QA.json.

Chưa kiểm tra trực quan bản v2 trên desktop/mobile sau khi sửa: công cụ báo "Local browser access is unavailable for this chat". Theo yêu cầu chỉ thao tác tab của người dùng, không fallback sang native computer control. Không khẳng định pixel-perfect khi chưa kiểm tra trực quan.
