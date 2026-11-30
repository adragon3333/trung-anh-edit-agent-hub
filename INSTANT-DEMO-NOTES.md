# Nghe demo trực tiếp

Đã lưu đủ 922 MP3 từ https://leonxlnx.github.io/earshot-site/sounds/ theo catalogue chính thức data/sounds.json. ID khớp 922/922 với repo đã cài. Tổng 29.13 MiB; có URL nguồn, SHA256, thời lượng và cờ cắt trong public/earshot-previews.json. Demo upstream dùng seed 0; loop/bed có thể cắt khoảng 6 giây.

Nút Nghe phát MP3 local trực tiếp, không POST /api/jobs, không chờ worker và không chờ vòng poll 4 giây. Nạp trước 12 demo ở trang hiện tại, nạp khi hover, HTTP cache immutable 1 năm. WAV generated giữ riêng; người dùng có thể chọn Xuất WAV, trong lúc đó vẫn nghe demo ngay được. Cue dùng WAV riêng nếu đã có, nếu không dùng demo MP3 và giữ nhãn demo rõ ràng.

QA: kiểm tra header/duration của 922/922 file; 21 HTTP Range request qua localhost trả 206 và Cache-Control; median response 1.64 ms, max 2.58 ms ở lần đo (không phải độ trễ loa thực). DOM test nghe một ID chưa có WAV generated vẫn phát qua earshot-preview và 0 POST tạo job. Back/Forward, sound grid, play/pause và tách Threads vẫn qua kiểm tra. Chưa đo playback thực qua browser vì kết nối tab chưa khả dụng; không điều khiển máy.

Tái tải/kiểm tra cache bằng work/cache-earshot-previews.py từ workspace gốc. Script dùng 4 kết nối đồng thời, retry, lưu tạm và kiểm tra soundfile trước khi nhận file. Không cần chạy lại việc tải khi cache còn đủ.
