# Quy trình đã được duyệt trên footage thực tế

Được người dùng duyệt sau bản `hai-lo-dat-v6.mp4`, ngày 31/10/2026. Các tỷ lệ dưới đây là preset khởi đầu của phong cách này, không áp cứng số lô, nội dung hoặc dữ liệu tracking sang dự án khác.

## Hình ảnh mặc định khi yêu cầu phong cách đã học

- Ranh vàng `#FFD12A` và cam `#FF8B32`, fill khoảng 10%. Ở 1920×1080: nét màu 6px, lõi 3.5px; glow gần 13px, rộng 32px, bloom ngoài 52px. Khi khách yêu cầu tăng glow ngoài, chỉ tăng lớp rộng, giữ lõi đã duyệt.
- Reveal ban đầu khoảng 1.6s, stagger giữa các lô. Sau khi khép ranh, vệt trắng chiếm khoảng 16% chu vi chạy liên tục với chu kỳ 2.8s, deterministic theo playhead. Không nhấp nháy hoặc tắt toàn bộ viền giữa các vòng.
- Vùng ngoài các polygon tối dần cùng reveal. Preset mới nhất: overlay `#061016`, alpha tối đa .39. Khoét đúng union của các lô, cập nhật theo tracking. Even-odd phù hợp các polygon tách nhau; các vùng chồng nhau cần union/mask để không đảo thành lỗ ngoài ý muốn. Bên trong giữ độ sáng footage đã cân màu.
- Chữ không có background card, mặt chữ màu phẳng, không gradient. Có cạnh vát, phần đùn và glow sâu. Đây là tạo chiều sâu 2.5D bằng Canvas, không phải camera/text mesh 3D đã solve.
- Diện tích và giá trị vào lần lượt, sau đó mới lô tiếp theo. Lưu cỡ chữ theo từng lô. Trong dự án mẫu: lô xa giảm 12%, lô gần tăng 23% so với cỡ 108px/59px của diện tích/giá. Điều chỉnh theo hình học và vùng trống của shot mới, không dựa riêng vào số thứ tự lô.
- Font được nhúng vào project, có đủ glyph tiếng Việt và weight thật. Bản mẫu dùng Segoe UI Bold có sẵn trên Windows; khi đóng gói cho máy khác chỉ dùng font có quyền phân phối, hoặc yêu cầu môi trường cung cấp font. Không gói lại font hệ thống vào skill. Chuẩn hóa Unicode NFC, kiểm tra thực tế `TRỊ GIÁ`, `TỶ`, các dấu mũ/dấu hỏi ở kích thước xuất. Chờ font sẵn sàng bằng cơ chế compiler/capture được hỗ trợ; timeline vẫn phải tạo đồng bộ.

## Tracking đã chạy thực tế

Ảnh đánh dấu có thể khác tỉ lệ/aspect với video. Dùng SIFT + ratio test + homography RANSAC để đăng ký ảnh tham chiếu vào frame nguồn thay vì scale tọa độ đơn giản. Đường vẽ/chữ trên ảnh có thể là outlier; xem số inlier và vị trí góc sau chiếu.

Đối với shot thử 9.59s, tracking sử dụng feature mặt đất + pyramidal Lucas–Kanade, rồi fit homography reference→frame bằng RANSAC mỗi frame. Khi triển khai lại, lọc thêm forward/backward error, số inlier, độ phủ điểm; re-anchor khi suy giảm. Tránh cây/nhà cao/xe và không xem số match lớn là chứng minh ranh đúng. Người dùng đã duyệt tracking của shot này; các lần sửa đồ họa phải tái sử dụng `tracking.json`, không solve lại vô cớ.

Canvas text phải xác định cạnh định hướng theo ý nghĩa polygon. Với quad mẫu `[trái dưới,trái trên,phải trên,phải dưới]`, góc ngang lấy vector `v3-v0`, không lấy `v2-v3` vì đó là cạnh dọc làm chữ dựng xoay gần 90°. Với polygon mới, khai báo riêng baseline/anchor thay vì giả định mọi thứ tự đỉnh giống mẫu. `ctx.transform` cần đủ sáu tham số. Render một hero frame trước bản đầy đủ để phát hiện lỗi hướng chữ/font sớm.

## Cân màu / de-log

Kiểm tra metadata và thông tin máy quay. Nếu biết chính xác profile/gamut, dùng transform/LUT phù hợp và kiểm tra clipping. Chỉ có tag BT.709 không chứng minh hình chưa bị Log bake vào, cũng không xác định được profile Log gốc. Khi không biết, cân thủ công theo hình và gọi đúng là cân màu thủ công, không tuyên bố đã chuyển Log chính xác.

Preset cân thủ công đã dùng cho footage bạc của mẫu: curve `0/0 0.12/0.055 0.4/0.40 0.75/0.84 1/1`, saturation 1.17, contrast 1.035, unsharp nhẹ .25. Đây là điểm tham khảo cho footage đó, không là LUT phổ quát. Giữ highlights, màu cây và mặt đất tự nhiên; kiểm tra trước/sau ở cùng frame. Grade chỉ footage, không grade lần hai glow/text đã composite. Giữ source gốc và xuất bản graded riêng, không thay timing/kích thước làm lệch track.

## Nhận ranh không cần ảnh cắt sẵn

Chấp nhận video quay màn hình chỉ lần lượt các góc; timestamp kèm mốc thực địa; KML/KMZ/GeoJSON/CAD hoặc GPS các đỉnh. Có thể tự trích frame và gắn A–B–C để người dùng chọn thứ tự nối. Chỉ một điểm trung tâm chưa xác định polygon. Dữ liệu địa lý cần đối chiếu hệ tọa độ và khớp footage trước khi dựng.

## Asset mẫu và kiểm tra

`assets/approved-overlay.html` là scaffold trích từ bản render đã duyệt: dùng khi cần tái tạo kỹ thuật Canvas/timeline. `tracks=[]` được cố ý để trống; phải chèn tracking mới, đổi media, duration, time mapping, nội dung/nhịp/cỡ chữ theo brief. Cấp `gsap.min.js` và font có quyền sử dụng tên `Vietnamese-Bold.ttf` tại project; không render trực tiếp scaffold trống. Đổi tên `source-graded.mp4` nếu không grade. Không coi dữ liệu giá trị minh họa trong scaffold là yêu cầu dự án mới.

HyperFrames local CLI đã xuất MP4 1080p/60fps; plugin không cung cấp tool render trực tiếp trong phiên này. Tìm binary/dependency đang cài trước khi tải thêm. Có thể cấu hình `HYPERFRAMES_BROWSER_PATH`, PATH cho FFmpeg/FFprobe, TEMP/TMP trong workspace; không hardcode đường dẫn máy mẫu. Chrome/FFmpeg của ứng dụng khác có thể không hỗ trợ codec/flag cần dùng. Lỗi localhost EACCES cần quyền kết nối, không phải lỗi composition. Chỉ xin quyền khi công cụ thực sự yêu cầu.

Lint đã pass và file render thật đã được mở xem tại hero frame. Workflow tương lai vẫn cần kiểm tra đầu/giữa/cuối, chuyển động, seek đảo, chữ có dấu, giới hạn glow và metadata output; không kế thừa tuyên bố đã kiểm tra từ mẫu.
