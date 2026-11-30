# Thiết kế đã thực hiện

Mốc tham chiếu: comp 1080×1920, 60000/1001 fps, 8.55855 giây, nguồn C2864 từ 1.55 đến 10.10 giây. Đây là số của mẫu, không phải mặc định cho mọi video. Scale các thông số pixel khi đổi resolution.

## Typography

| Vai trò | Font mẫu | Cỡ mẫu | Màu/bố cục |
|---|---|---|---|
| Tiêu đề đầu | Montserrat Black | 168 | Navy, giữa phía trên y245 |
| Chữ viết tay | SVN DancingScript | 72–82 | Trắng, y1080–1095 |
| Từ nhấn lớn | UTM Bebas | 178–180 | Vàng hoặc hồng, y1210–1230 |
| Địa danh | Montserrat ExtraBold | 110 | Cyan/hồng, xếp 3 dòng y1080/1210/1340 |

Kiểm tra font thực sự có sẵn; không âm thầm để AE thay font. Vị trí theo bố cục từng shot, tránh che mặt, tránh quá nhiều dòng. Không dùng đủ mọi màu ở mọi cảnh.

## Bóng mềm V4

Stroke **tắt** trên mọi text. Bản V3 có stroke đã bị người dùng chê cứng, không đẹp; không dùng viền để chữa tương phản.

Hai native `ADBE Drop Shadow`, màu đen, direction mặc định 135°:

| Layer | Bóng gần: opacity / distance / softness | Bóng khuếch tán |
|---|---|---|
| Chữ đậm | 72% / 6px / 10px | 30% / 12px / 30px |
| Viết tay | 80% / 4px / 7px | 30% / 12px / 30px |

Opacity effect AE ở máy mẫu có maxValue **255**, không phải 100. Đặt `maxValue * tỷ lệ`, ví dụ 72% =183.6. Bản trước đặt raw45 nên bóng rất yếu.

Nếu cần native Glow, dùng trước shadow trong effect stack, chỉ trên chữ đậm: core radius8/intensity0.08, wide radius24/intensity0.02. Native `ADBE Glo2`: Glow Colors=2, colorA/colorB trùng fillColor để tránh quầng đen không mong muốn. Chữ viết tay không glow. Đây là native Glow fallback, không phải Deep Glow.

## Zoom V5 (chưa duyệt)

Mẫu scale A-roll theo timeline: `0:118; 0.8:121; 1.88:121; 2.31:128; 3.50:128; 3.78:118; 5.9:120; 6.22:120; 6.80:128; 8.55855:130` (%).

Ý đồ: vào nhẹ đầu hook, punch-in ở HOÀN TOÀN, zoom-out khi liệt kê địa danh, đẩy gần ở SÔNG HỒNG. Ease influence65, speed0; motion blur. Chuyển mốc theo lời mới, không lặp zoom vô nghĩa. Không thêm SFX mới chỉ vì có zoom nếu phá quy tắc âm thanh.
