# Triển khai hiệu ứng trong HyperFrames

## Tracking và hệ tọa độ

Lưu track riêng khỏi styling. Một cấu trúc dữ liệu phù hợp:

```json
{
  "sourceWidth": 2560,
  "sourceHeight": 1440,
  "timeBasis": "source-seconds",
  "referenceTime": 2.5,
  "polygon": [[700,400],[1400,500],[1600,1000],[500,800]],
  "tracks": [{"t":2.5,"H":[1,0,0,0,1,0,0,0,1]}]
}
```

Các tọa độ trên chỉ minh họa schema, không phải ranh đã đo từ video. H ánh xạ pixel của reference frame sang pixel frame hiện tại; cần khai báo rõ chiều ánh xạ. Giữ thứ tự đỉnh và winding ổn định. Không trộn thời gian source với composition.

Với homography row-major h0…h8:

```text
w  = h6*x + h7*y + h8
x' = (h0*x + h1*y + h2) / w
y' = (h3*x + h4*y + h5) / w
```

Homography cần tối thiểu 4 cặp điểm không suy biến, nhưng track thực tế nên dùng nhiều feature phân bố khắp vùng đất và loại outlier. Có thể dùng optical flow/feature matching + RANSAC khi môi trường có công cụ phù hợp; không bịa tên lệnh tracking HyperFrames. Kiểm tra forward/backward error và drift tích lũy. Chia đoạn/re-anchor khi cần. Địa hình nhiều cao độ, parallax cây/nhà hoặc méo lens lớn có thể cần nhiều mặt phẳng/mesh và sửa tay.

Ưu tiên H từng frame hoặc track dày. Nếu track thưa, có thể nội suy tọa độ các đỉnh đã chiếu cho đoạn ngắn, kiểm tra frame giữa và thêm key khi lệch. Nội suy từng hệ số H không bảo đảm phối cảnh đúng. Không ease chuyển động tracking; easing chỉ dành cho thiết kế reveal/chữ.

Đổi tọa độ sang output sau khi chiếu. Với cover căn giữa: `s=max(Wout/Wsrc,Hout/Hsrc)`, `ox=(Wout-s*Wsrc)/2`, `oy=(Hout-s*Hsrc)/2`, rồi `X=s*x'+ox`, `Y=s*y'+oy`. Với contain dùng min. Nếu object-position khác tâm phải tính offset tương ứng. Bất kỳ stabilization, crop hay zoom thêm đều áp dụng đồng nhất lên footage và overlay.

Mỗi shot có trim và time mapping riêng. Ở tốc độ cố định: `tSource=trimIn+(tComposition-shotStart)*speed`. Nếu ramp tốc độ, dùng cùng hàm ánh xạ đã dùng cho media. Không tiếp tục H từ shot trước sau cut.

## Geometry, chia lô và nhãn

- Polygon ngoài mô tả ranh; đường chia là các path mở độc lập. Tránh vẽ trùng cạnh chung của nhiều polygon khiến cạnh đó sáng gấp đôi.
- Khi chia theo mặt bằng có tỷ lệ, dựng đường chia trong hệ đất rồi chiếu. Bốn điểm góc trong ảnh không đủ chứng minh các lô có diện tích bằng nhau.
- Anchor chữ chọn điểm nằm trong polygon; centroid toán học của polygon lõm có thể nằm ngoài nên cần kiểm tra. Nhãn dài tránh đè lên ranh và nhãn lô bên cạnh.
- Chữ trên mặt đất có thể render vào texture rồi warp theo H. Chữ billboard chỉ lấy vị trí anchor đã chiếu, giữ hướng và cỡ đọc được trong screen space.
- Chữ dựng đứng cần local vertical plane/camera hoặc 2.5D đã hiệu chỉnh bằng mắt; ghi đúng giới hạn. Ground homography không tự cho chiều cao 3D thật.
- Che khuất: nếu đường phải đi sau cây/nhà, dùng matte/rotoscope foreground. Với phong cách overlay bản đồ cố ý nằm trên mọi vật, giữ nhất quán; không tuyên bố đã làm occlusion vật lý.

## Vẽ nét và glow

Thông số sau là điểm khởi đầu đề xuất cho output 1920×1080, không phải thông số trích từ Saber. Scale theo độ phân giải và điều chỉnh khi nhìn frame thật:

| Lớp | Gợi ý |
|---|---|
| Lõi | 1.5–3 px, trắng ngả vàng `#FFF4C0` hoặc cyan trắng `#DFFFFF` |
| Nét màu | 3–5 px, vàng `#FFD12A` / cyan `#52FFF2` |
| Quầng gần | blur 4–8 px, opacity 0.45–0.75 |
| Quầng rộng | blur 14–28 px, opacity 0.15–0.35 |
| Fill | cùng màu, alpha 0.10–0.22; có thể xanh dương theo mẫu dọc |

Tạo một geometry dùng chung cho mọi lớp, tránh các bản glow trượt khỏi lõi. SVG filter cần vùng đủ rộng để blur không bị cắt. Canvas có thể stroke nhiều lượt với shadowBlur hoặc blur trên buffer. Draw halo trước và core sau. Khi dùng screen/add, kiểm tra cháy sáng trên đất sáng và mái nhà; không dùng glow để giấu sai số tracking.

Reveal SVG: đặt `pathLength="1"`, `stroke-dasharray="1 1"`, offset từ 1 về 0. Khi ranh biến dạng theo tracking, cập nhật d của mọi lớp từ cùng geometry. Path fill phải tách khỏi stroke để điều khiển alpha độc lập.

Với Canvas, tính chiều dài tích lũy trong tọa độ reference/đất, lấy phần đường từ 0 đến progress*totalLength, nội suy điểm cuối segment đang vẽ rồi chiếu các điểm sang frame hiện tại. Cách này giữ đầu nét tại vị trí tương ứng trên đất khi camera thay đổi. Nếu chủ ý cần tốc độ pixel màn hình đều, dùng chiều dài sau chiếu và chấp nhận thay đổi cách tiến trên mặt đất.

Nhịp đề xuất theo mẫu ngang: ranh ngoài 0.2–1.6s; vạch chia stagger khoảng 0.15–0.25s; fill tăng nhẹ trong quá trình hoàn thành ranh; nhãn diện tích lần lượt đến khoảng 2.5s; giữ đủ lâu đọc. Theo mẫu dọc: ưu tiên vẽ ranh khoảng 2s rồi fill và số đo. Điều chỉnh theo footage, không khóa mọi video vào 7 giây hoặc 5 lô.

Đầu nét có thể thêm một chấm sáng nhỏ, không bắt buộc. Flicker nhẹ chỉ khi brief cần, tính trực tiếp từ thời gian với seed/hàm tuần hoàn cố định. Không dùng random mỗi frame, CSS animation chạy tự do hay vòng requestAnimationFrame độc lập.

## Contract render và seek

Đọc skill HyperFrames hiện có trước khi dựng. Root có composition id, kích thước, start và duration; các clip có track riêng; CSS z-index quyết định thứ tự hình. Video muted/playsinline, audio riêng nếu cần giữ âm gốc. Timeline paused và đăng ký đồng bộ vào `window.__timelines[id]`.

Mọi overlay phải tính lại được tại thời gian bất kỳ, không phụ thuộc đã xem frame trước. Khi dùng callback để cập nhật SVG/Canvas, lấy thời gian từ playhead do framework điều khiển, không từ wall clock; xác minh callback thực sự được gọi trong capture/seek của phiên bản cài đặt. Nếu seek engine bỏ qua callback, dùng cơ chế frame/seek chính thức được xác nhận tại chỗ hoặc các thuộc tính timeline tương thích; không giao một bản chỉ chạy đúng khi phát liên tục.

Nạp dữ liệu cần thiết đồng bộ/nhúng sẵn trước khi đăng ký timeline. Không chờ fetch hoặc Promise mới tạo timeline. Không điều khiển video.play/currentTime bằng code hiệu ứng. Có thể cập nhật geometry từ time evaluator riêng, nhưng media vẫn thuộc framework.

## Kiểm tra và bàn giao

1. Render overlay mảnh không glow ở đầu, giữa, cuối và frame giữa key. Chọn 6–10 mốc ranh/đường cố định và đo khoảng cách lệch bằng pixel. Mục tiêu thực hành khoảng 2–4px ở output 1080p khi footage cho phép; không coi đó là độ chính xác trắc địa.
2. Kiểm tra full-speed và frame liên tiếp quanh reveal/camera quay; contact sheet đơn lẻ không chứng minh motion mượt. Nếu drift tăng về cuối, sửa tracking/re-anchor, không tăng blur.
3. Seek theo thứ tự đảo như 4s → 1s → 6s → 0s, so với render tuần tự tại cùng thời điểm. Đảm bảo ranh, chữ, glow và media khớp.
4. Kiểm tra fill không che cảnh, cạnh chung không quá sáng, glow không bị cắt, nhãn còn đọc được khi thu về kích thước xem điện thoại. Tôn trọng mép an toàn theo nền tảng/brief.
5. Chạy lint/validate/inspect theo CLI đang cài và render đoạn thử. Kiểm tra file MP4 thực tế: kích thước, fps, thời lượng, audio nếu có. Không gọi bản thử hiệu ứng là bản tracking hoàn chỉnh.
6. Bàn giao source HTML/assets, dữ liệu ranh + tracking và video khi được yêu cầu dựng. Ghi các đoạn sửa tay, giả định và giới hạn còn tồn tại. Không cần xuất video mới khi người dùng chỉ yêu cầu phân tích và tạo skill.
