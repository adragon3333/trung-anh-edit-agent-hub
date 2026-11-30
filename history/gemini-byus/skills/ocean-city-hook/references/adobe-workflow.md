# Adobe, tracking và kiểm chứng

## Điều khiển thực tế

Máy mẫu có AE2025 và ffmpeg/ffprobe. `AfterFX.exe -r` không chạy đáng tin vào GUI đang mở; cách đã chạy thành công là File > Scripts > Run Script File rồi nhập đường dẫn JSX. Ưu tiên connector nếu đã xác nhận kết nối; nếu không có, dùng công cụ UI được phép. Không giả định window ID hoặc tọa độ menu còn đúng ở phiên mới.

ExtendScript không có `File.flush()`; ghi log bằng open/write/close. Bắt exception, báo bước lỗi. Save As trước thay đổi đáng kể, không ghi đè bản đã duyệt. Script style đi kèm chỉ sửa selected text, không lưu hay render tự động.

Scale AE có thể trả **3 chiều ngay cả với layer tưởng là 2D**. Khi set key và ease, dùng số phần tử của `scale.value`, không cố định 2. Trên mẫu đã lỗi vì ease chỉ truyền một phần tử; sau đó dùng đủ3 mới chạy.

## Face lock

Detect khuôn mặt trên intermediate đã chuẩn hóa rotation và resolution. Mẫu dùng OpenCV YuNet, lấy mẫu mỗi3frame, nội suy theo thời gian, làm mượt Gaussian25sample/sigma5. Không bê smoothing theo frame sang fps khác mà chưa đánh giá độ trễ. Nếu nhiều người, xác định người dẫn và giữ cùng đối tượng; không chọn mặt lớn nhất mỗi frame một cách mù quáng. Review khoảng không detect, góc quay và che khuất.

Mẫu tạo guide null `FACE TRACK | source pixels` giữ tâm mặt theo source pixel từng frame, guide null `LOCKON TARGET | move to reframe` tại[540,490]. A-roll anchor[540,960], scale118% trở lên. Position expression cho cùng hệ tọa độ, không parent/rotation:

```javascript
var f=thisComp.layer('FACE TRACK | source pixels').transform.position;
var target=thisComp.layer('LOCKON TARGET | move to reframe').transform.position;
var s=transform.scale[0]/100;
target-(f-transform.anchorPoint)*s;
```

Khi zoom thay đổi, expression cập nhật position để giữ tâm mặt. Null là guide nên ô tracking không xuất ra video. Kiểm tra coverage bốn cạnh tại mọi frame, nhất là lúc zoom-out; không dùng scale thấp hơn mức phủ hình. Mẫu V2 đã đo mặt ở trung bình[542.58,490.5], độ lệch chuẩn[1.84,2.72]px; không tuyên bố số đó cho footage mới hoặc V5 chưa đo.

## Audio

Mẫu dùng 3 SFX khác nhau: paper slice0.3484375s ở0s; page turn0.4515833s ở3.61s; DING đầy đủ2.112s ở6.24s. Đây là cue mẫu, không bắt buộc cho video khác. AE đọc DING.mp3 thành1.551s sai độ dài, nên giải mã cả file sang WAV48k, kiểm sample count101376 và nhập WAV. Không tùy tiện trim theo duration importer.

Mix mẫu peak0.9197, không limiter/normalization; gain SFX0dB. Khi chỉ sửa hình, mux copy audio bản đã đạt để không thay mix hoặc mất đuôi. Không copy audio cũ nếu timing mới đã đổi.

## Dấu vết mẫu trên máy

- Source `E:/bds/C2864.MP4` dài11.011s; đoạn này chính là hook ban đầu.
- Reference `C:/Users/Computer/Downloads/Anh Huyền_Ocean City_fix.mp4` dài88.288s. Đã lấy mẫu hình toàn bộ mỗi2s; không có bằng chứng xem/nghe liên tục toàn bộ. Không trình bày quan sát lấy mẫu thành review realtime.
- Thư mục sản xuất `C:/Users/Computer/Documents/Codex/2026-10-27/ho-2/outputs/Ocean_City_Trial/` có V4/V5 MP4 và AEP; thư mục work/ocean-trial cạnh outputs chứa script và tracking data.
- MP4 màu dựa trên `C2864_graded.mov` baked grade; text, shadow, zoom, tracking native AE. Không gọi intermediate đó là footage gốc chưa xử lý.
- File mẫu có thể bị chuyển/xóa; kiểm tồn tại trước khi dùng. Skill không đóng gói footage, font hay SFX của người dùng.
