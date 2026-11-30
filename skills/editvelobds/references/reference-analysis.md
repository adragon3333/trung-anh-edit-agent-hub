# Phân tích tham chiếu đã xem

Nguồn người dùng cung cấp ngày 31/10/2026:

1. `C:/Users/CR Studio/Downloads/snaptik.vn_7317134999180840200.mp4`: 576×1024, 59.94 fps, khoảng 52.34 giây.
2. `C:/Users/CR Studio/Downloads/train skill vẽ lô.mp4`: 2560×1440, 59.94 fps, khoảng 7.39 giây.

Phân tích dựa trên khung hình lấy suốt hai clip; bổ sung mẫu dày 0.25 giây ở 3 giây đầu clip dọc và 0.5 giây suốt clip ngang. Các mốc dưới đây là xấp xỉ, không phải đo từng frame. Không có project AE để xác nhận preset Saber, keyframe, camera solver hoặc giá trị glow gốc. Chưa phân tích âm thanh. Nếu file nguồn không còn, mô tả này vẫn dùng được; không bắt buộc người dùng khôi phục hai clip để dựng dự án mới.

## Mẫu dọc: một lô và bối cảnh xung quanh

- Khoảng 0–2 giây: góc nhìn gần từ trên xuống. Một đường vàng chanh chạy theo ranh đa giác nhiều góc lõm, không phải hình chữ nhật. Nét có lõi sắc và halo nhẹ.
- Khoảng 2–3 giây: vùng trong được tô xanh dương trong suốt; các số chiều dài xuất hiện cạnh từng đoạn ranh. Vẫn nhìn được địa hình bên dưới.
- Những giây sau: bảng cam ghi tổng diện tích, đường dẫn chỉ vào vùng; tuyến đường trước lô có dải xanh và nhãn vàng.
- Từ khoảng 12 giây trong các frame lấy mẫu: góc nhìn rộng và xiên hơn, viền lô chuyển sang cyan sáng, fill cyan mờ; chữ “Vị trí lô đất” màu trắng/đỏ nằm trong vùng.
- Phần giữa/cuối: đường giao thông được nhấn vàng ấm; cung cong sáng nối về nhãn tiện ích, cột chỉ vị trí và biển chữ màu. Camera xoay/di chuyển nhưng polygon vẫn thể hiện gắn với nền đất.

Các lớp nên tách: footage; fill lô; viền lô; chiều dài; nhãn vị trí; tuyến đường; cung kết nối; anchor/leader; bảng tiện ích. Giữ nhiều lớp để đổi shot hoặc ẩn bớt thông tin trên màn hình dọc.

## Mẫu ngang: 5 lô liền nhau

- Cảnh flycam xiên nhìn ruộng và khu dân cư; nền tiếp tục dịch chuyển trong suốt đoạn.
- Trong khoảng 0–2.5 giây: viền ngoài vàng cam được vẽ, các đường phân lô tiến vào theo nhịp; fill vàng nhẹ. Chữ tiêu đề và diện tích xuất hiện dần, có trạng thái từng ký tự chưa hoàn thành ở đầu đoạn.
- Khoảng 2.5–7.39 giây: giữ bố cục hoàn chỉnh với năm nhãn `100m²`, bốn vạch chia bên trong, tiêu đề xanh dương viền trắng “VỊ TRÍ LÔ ĐẤT” và dòng đỏ “TỔNG 5 LÔ”.
- Nhãn diện tích xanh lá, viền tối, đặt theo hướng các lô. Tiêu đề có cảm giác dựng cao khỏi mặt đất. Viền vàng có vùng sáng lan rộng hơn nét lõi nhưng vẫn giữ góc thửa rõ.

Không suy ra số liệu của dự án mới từ chữ trong mẫu. Không xác nhận diện tích thật của mẫu từ video.

## Chuyển cách làm sang HyperFrames

| Thành phần nhìn thấy | Cách tái tạo đề xuất |
|---|---|
| Ranh đa giác/đường chia | SVG path hoặc Canvas polyline trong tọa độ đất |
| Nét được vẽ dần | Dash reveal SVG hoặc cắt polyline theo chiều dài tích lũy |
| Glow kiểu Saber | Các bản sao nét lõi + blur gần + blur rộng, alpha/screen tùy nền |
| Vùng màu bán trong suốt | Closed polygon fill dùng chung tracking |
| Bám cảnh flycam | Track bên ngoài rồi chiếu các điểm mỗi frame/thời điểm |
| Chữ diện tích theo phối cảnh | Texture chữ hoặc nhóm mặt phẳng được project cùng lô |
| Biển tiện ích rõ chữ | Anchor theo đất, billboard hướng màn hình, leader line |
| Cung sáng tới tiện ích | Bézier giữa các anchor, reveal chiều dài, glow; độ cao màn hình chỉ là quy ước 2.5D nếu chưa có camera 3D |

Đây là phương án triển khai suy ra từ hình ảnh, không phải khẳng định kỹ thuật đã dùng trong AE. HyperFrames không thực thi plugin Saber; khả năng tái tạo và độ bám cần được kiểm tra trên footage thật.
