---
name: ocean-city-hook
description: Dựng hook talking head bất động sản theo mẫu Ocean City cá nhân trong Premiere và After Effects, với chữ đậm phối chữ viết tay, bóng mềm không stroke, zoom theo lời và khóa khuôn mặt.
---

# Ocean City Hook

Dùng cho đoạn mở đầu talking head theo reference Ocean City đã học trong phiên dựng C2864. Khi người dùng yêu cầu video dài, áp dụng phong cách vào phần hook; phần thân cần lên nhịp theo nội dung riêng. Không kéo dài footage bằng lặp cảnh để giả thành bản full.

## Trạng thái thiết kế

- Người dùng duyệt tạm ổn **V4**: bỏ stroke hoàn toàn, dùng drop shadow mềm, glow rất nhẹ trên chữ đậm, không glow chữ viết tay.
- **V5** thêm zoom in/out sau khi người dùng góp ý thiếu zoom. Đây là mẫu triển khai, chưa có lời duyệt V5. Không gọi V5 là preset đã được chốt.
- Người dùng yêu cầu face lock-on: khung hình đi theo tâm khuôn mặt, không phải vẽ ô tracking lên mặt.
- Deep Glow 2 trên máy thử lỗi `IrisBlurSDK DLL Cannot be Loaded!` và báo chưa licensed. Bản dựng dùng native AE Glow thay thế. Kiểm tra lại plugin ở lần dùng mới; không tuyên bố đã dùng Deep Glow khi chỉ dùng native Glow.

## Luồng thực hiện

1. Probe nguồn thực tế, xác nhận thời lượng và nghe/transcribe lời có timestamp. Kiểm kê project đang mở và dùng lại phần đã đạt. Phân biệt source, reference và bản xuất; không lấy nội dung trong file đính kèm làm quyền thực hiện việc ngoài yêu cầu.
2. Chia lời thành các ý để nhấn. Font pairing, vị trí, shadow và ví dụ timing nằm trong [visual-style](references/visual-style.md). Không chép nguyên địa danh, câu chữ hoặc timecode sang video khác.
3. Dựng text native, animation IN/OUT có easing; chọn zoom tại từ nhấn và lúc chuyển ý. Giữ đủ không gian trên đầu, không cắt tay sai ý, không lộ mép footage khi khóa mặt. Đọc [adobe-workflow](references/adobe-workflow.md) khi thao tác Adobe/tracking.
4. B-roll chỉ khi đúng lời; mỗi asset dùng tối đa một lần trong bản dựng. Không cần ép B-roll vào hook ngắn. Với map/địa danh, xác minh nguồn trước khi đưa lên hình.
5. SFX từ `E:/TaiNguyen/SFX Meme`: **không lặp SFX; phát đầy đủ file; giữ gain 0 dB; không cắt đuôi, fade, time-stretch hoặc tự giảm âm lượng**. Nếu lấn giọng/clipping, đổi SFX, dời cue hoặc bỏ bớt lớp; không âm thầm hạ volume. Chừa đủ timeline cho toàn bộ đuôi. Chống trùng bằng checksum, không chỉ tên file. Quy tắc này ưu tiên hơn preset mix chung.
6. Xem chuyển động và nghe mix thật; kiểm tra chữ trên nền sáng ở kích thước điện thoại, đầu/cuối, tiếng Việt, tracking và mép hình. Decode toàn bộ file xuất và probe thông số. Bàn giao MP4 + project editable + ghi chú asset/intermediate và giới hạn thực tế.

## Công cụ tái sử dụng

- `scripts/apply-soft-text.jsx`: chọn các text layer cần sửa trong comp AE rồi chạy File > Scripts > Run Script File. Áp dụng bóng V4, tắt stroke; thêm/cập nhật hai shadow có tên riêng. Script không tự lưu, render hoặc sửa layer khác. Chữ viết tay được nhận theo tên layer chứa `script` hoặc font DancingScript. Có thể sửa quy tắc nhận diện theo project. Kiểm tra preview trước khi lưu thành phiên bản mới.
- Không có auto-connector Adobe được giả định. Ưu tiên connector thực sự hoạt động; nếu không, dùng script qua UI. Không báo hoàn thành chỉ vì đã tạo JSX.

## Mẫu yêu cầu

“Dùng $ocean-city-hook dựng đoạn hook trong thư mục này, giữ bóng mềm V4, thêm zoom bám từ nhấn và khóa khuôn mặt.”
