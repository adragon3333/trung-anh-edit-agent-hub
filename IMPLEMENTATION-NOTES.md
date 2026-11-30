# Trạng thái triển khai — 30/11/2026

Đã nhận duyệt 4 nhóm ban đầu + Earshot = 5. Các nhóm Tutorial Editor, talking head, quảng cáo dọc, cắt clip để sau.

Đã dựng server và frontend localhost tại cổng 4317. Bố cục tham chiếu Editor Nghiệp Dư: header dạng pill, nền sáng, thẻ hero nghiêng, mô tả/CTA ở giữa, hàng thẻ danh mục và hướng dẫn. Không sao chép nhãn hiệu và asset trả phí. Đã xem trang chủ thực trên Chrome desktop; chưa kiểm tra trực tiếp viewport mobile.

Đã cài Earshot 1.0.0 và dependencies vào runtime riêng, cài skill bằng skill-installer vào `.agents/skills/earshot`. editvelobds lấy từ ZIP người dùng vào `.agents/skills/editvelobds`. Không sửa bộ skill toàn máy.

Kiểm tra integration thực tế: HTTP 200; 134 asset Threads; HTTP Range audio; Earshot tạo WAV; mix cue 500/1500 ms, AAC192k có cả video/audio và khớp duration <0.1s; đo peak bản thử -5.20 dBFS và khác im lặng; ASR đoạn voice 4s có timestamp từng từ; Google dịch câu tổng hợp thành công; xuất SRT/VTT/ASS; burn phụ đề; render overlay/tracking thử trên video testsrc; decode toàn bộ các bản thử không lỗi. Chi tiết trong QA-REPORT.json.

SaaS đã render thực qua launcher HyperFrames 0.9.102, file data/fe99265a1c97/result.mp4: H.264 1280×720, 42.133984s; AAC 42.133000s. Đã decode toàn bộ và xem frame. Bản render là template SRT được giữ lại, không phải video mới được tự viết từ brief.

Đã sửa lỗi tương thích PyAV mới bằng FFmpeg decode về float32 trước ASR. Đã xử lý giới hạn endpoint web dịch bằng adapter Google public endpoint; dịch phụ thuộc kết nối/giới hạn của provider. Không gửi voice tới provider dịch; chỉ chữ khi người dùng chọn dịch.

Đã kiểm tra frame phụ đề và sửa ASS để chỉ từ đang nói chuyển vàng; nền chữ giữ trắng cả lúc giữa các từ. Khi sửa toàn câu, bỏ word highlights của câu để tránh gán mốc sai. Bản dịch cũng chỉ giữ mốc câu.

Giới hạn: chưa kiểm tra tracking với footage flycam thật của dự án mới, vẫn cần QC drift/che khuất/cut; chỉ một kiểu ASS highlight cơ bản hiện được nối vào render (18 preset Threads chưa được chuyển đầy đủ); chưa có kết nối gọi agent hoặc viết scene tự động; Earshot listening extras chưa cài. Các giới hạn này được giữ rõ ở README/UI.

Tài nguyên runtime hiện liên kết các đường dẫn trên máy, không đóng gói Python/models/Threads vào source ZIP. Đường dẫn chi tiết trong server.py và README. Data job được giữ để xem lại.
