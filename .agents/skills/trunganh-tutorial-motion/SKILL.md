---
name: trunganh-tutorial-motion
description: Dựng hoặc chỉnh video hướng dẫn phần mềm tiếng Việt theo mẫu iCast, với khung UI trên nền tím tối, zoom vùng thao tác, callout vàng, chữ hài hước, phụ đề theo voice và SFX theo hành động. Dùng khi người dùng yêu cầu phong cách video SvyIRniPj-Q hoặc tutorial motion tương tự.
---

# Tutorial Motion — Trung Anh Học AI

Tạo hướng dẫn dễ theo dõi, năng động và vui vừa đủ. Tham chiếu: https://www.youtube.com/watch?v=SvyIRniPj-Q. Đây là ngôn ngữ dựng, không phải template sao chép nội dung hay thương hiệu iCast.

Đọc [phân tích mẫu](references/reference-analysis.md) để hiểu các chi tiết đã quan sát và mức độ chắc chắn. Đọc [motion và audio](references/production-recipes.md) khi triển khai; các preset trong đó là đề xuất tái tạo, không phải thông số dự án gốc.

## Từ đầu vào đến timeline

- Kiểm kê footage/voice cuối: duration, fps, resolution, audio streams và các track người dùng muốn nhận. Voice cuối là đồng hồ dựng.
- Nếu người dùng tự chèn voice sau: dùng voice để căn hình nhưng không mux voice vào bản giao. Giữ đúng thời lượng, cả khoảng nghỉ đầu/cuối để họ đặt voice tại 0:00. “Không nhạc nền” vẫn giữ SFX.
- Lấy word timestamps bằng ASR, hiệu chỉnh/forced alignment khi có transcript chuẩn. Không chia đều từ theo thời lượng. Dịch giữ mốc câu gốc; karaoke từng từ cần alignment đúng ngôn ngữ đó.
- Lập cue sheet: `id, start_ms, end_ms, action, target_bbox, caption, sfx, confidence`, kèm asset và đoạn footage nguồn. Bbox normalized theo ảnh nguồn, không theo màn hình preview.
- Mỗi ý: tổng quan UI → zoom mục tiêu → callout/click → chờ kết quả → trở lại tổng quan khi đổi thao tác. Khi voice và footage lệch, dựng lại đoạn hình hoặc hold có chủ đích; tránh kéo chậm cả clip.

## Ngôn ngữ hình

- Stage tím than, glow tím/hồng mềm; UI trong khung bo góc, viền tím mảnh và bóng nhẹ. Header nhỏ của **Trung Anh Học AI**, pill tên chương, progress nhỏ. Đổi màu theo brand nếu được yêu cầu.
- Chuyển chương: dim UI nền, pill hồng–tím, tiêu đề vàng lớn; ra bằng dissolve/scale ngắn. Chuyển thao tác thường chỉ cut hoặc zoom/pan; không áp Zoom-Blur lên mọi cảnh.
- Nhấn UI bằng viền vàng và nhãn ngắn gần target. Khoanh đỏ/mũi tên là tùy chọn khi được yêu cầu hoặc phù hợp nội dung, chưa được xác minh là đặc trưng của mẫu.
- Caption dưới khung: trắng đậm, viền/bóng đen, từ khóa vàng, cụm ngắn theo nhịp voice. Caption là overlay riêng, không phóng theo screenshot. Giữ dấu tiếng Việt và safe area.
- Chữ hài hước lớn bật đúng từ nhấn, giữ ngắn rồi trả trọng tâm về thao tác. Không tự thêm câu đùa vào nội dung cần chính xác. Tránh chồng chữ lớn, caption và callout.
- Anchor zoom theo bbox. Text UI cần đọc được ở kích thước xuất; tính lại camera/callout khi đổi aspect ratio.

## Âm thanh và công cụ

Các giới hạn xác minh audio nằm trong reference. Chọn SFX tương đương theo chức năng; không tuyên bố tìm được file gốc. Dùng Earshot/Threads hiện có, tìm và nghe demo trước khi chọn. Click theo frame con trỏ bấm, ting theo frame kết quả, whoosh theo chuyển động camera. Không rải pop cho mọi từ phụ đề.

Khi dựng HyperFrames, đọc các skill `hyperframes`, `hyperframes-cli`, `hyperframes-registry` hiện có trước khi sửa/render. Dùng timeline seek được và render deterministic. Nếu thiếu skill/công cụ thì dùng phương án phù hợp và báo giới hạn. Ưu tiên overlay trên footage thật khi footage đã đúng thao tác.

## Bản giao và kiểm tra

Giao project chỉnh được, cue sheet và video theo phạm vi yêu cầu. Kiểm tra frame bắt đầu/kết thúc zoom, click, toast, chuyển chương và caption. Xem ở kích thước điện thoại để phát hiện chữ nhỏ/cắt, sai dấu và target sai vị trí.

Probe file cuối xác nhận stream và duration; đo peak và nghe điểm SFX dày để phát hiện clipping. Với bản chỉ có SFX, khoảng im giữa cue là bình thường. Báo chính xác phần đã xem/nghe hay chỉ kiểm tra tự động; stream tồn tại không chứng minh sound đã phù hợp.
