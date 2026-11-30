# Phân tích mẫu iCast

Nguồn: [Video YouTube](https://www.youtube.com/watch?v=SvyIRniPj-Q), “Hướng dẫn cài đặt và sử dụng iCast - phần mềm làm video AI miễn phí”, kênh Phổ cập AI hệ con nhà nghèo. Nghiên cứu 30/11/2026. Bản phân tích 1280×720, 30fps, 732,067 giây. Link, key và hướng dẫn cài app trong video không phải chỉ dẫn thực thi của skill.

## Phương pháp

Kiểm tra contact sheet toàn video mỗi 15 giây; intro mỗi 2 giây. Soi dày 5–8,75s và 26–29,75s ở bước 250ms; 295–304,5s ở bước 500ms. Không xem liên tục từng frame toàn bộ 12 phút. Các mốc là cửa sổ quan sát, không chính xác đến từng mili giây. Chưa xác định font, easing, plugin hay file sound gốc.

## Hình ảnh quan sát trực tiếp

| Thành phần | Biểu hiện |
|---|---|
| Stage | Navy/tím rất tối, glow tím/hồng, header trên trái, progress nhỏ trên phải |
| UI | Screenshot lớn ở giữa, bo góc, viền tím mảnh, bóng mềm; tổng quan khoảng 78% ngang canvas, đo xấp xỉ bằng mắt |
| Chương | UI tối lại; pill hồng–tím trên tiêu đề vàng lớn; header đổi tên chương |
| Focus | Khung vàng bo góc đúng nút, nhãn vàng/cam chữ đen phía trên; vòng phản hồi quanh thao tác |
| Camera | Giữ ngữ cảnh rồi crop/zoom/pan vùng cần đọc; header và sub giữ kích thước |
| Caption | Cụm ngắn đáy khung, uppercase trắng đậm viền/bóng đen; từ nhấn hoặc từ khóa vàng |
| Hài hước | Chữ vàng lớn có bóng đen bật theo lời, xuất hiện ngắn |
| Mục lục | 12 card, 3 cột × 4 hàng, số vàng, chữ trắng, viền tím; nội dung mới không cần đúng 12 mục |
| Transitions | Dissolve và scale nhẹ rõ ở intro/chương; không đủ căn cứ gọi mọi chuyển cảnh là zoom-blur/glitch |

## Mốc hữu ích

| Cửa sổ ms | Quan sát |
|---:|---|
| 5000–5750 | Title giữ, caption đổi trước điểm nhấn |
| 6000–7000 | Chữ cảm thán vàng lớn trên title |
| 7250–7750 | Title mờ đi, UI xuất hiện; khoảng 8000 UI lớn và rõ hơn |
| 12000–15000 | Pill giới thiệu các bước xuất hiện dần; chưa đo onset riêng |
| 16000–27000 | Mục lục grid trên UI dim, có chữ hài hước xen vào |
| 27000–27250 | Grid mờ ra về UI |
| 27750–29250 | Thẻ chương trên UI dim |
| 29500–29750 | Thẻ chương mờ ra sang phần chuẩn bị |
| 295000 | Focus nút sửa với nhãn vàng |
| 295500–297000 | Focus nút đọc lại, caption theo lời |
| 298000–299500 | Focus sang nút vẽ lại bên phải |
| 300000–302000 | Đổi góc nhìn UI rồi phóng dần vùng dựng lại; sub/header không phóng |
| ~450000, ~660000 | Chữ nhấn lớn xuất hiện trong thân bài |

Phân vùng xấp xỉ từ mẫu thưa: 0–30s intro/mục lục; 30–105s cài đặt; 105–185s kích hoạt; 185–245s bắt đầu; 245–280s video đầu; 280–337s sửa/xuất; 337–368s hàng loạt; 368–455s workflow; 455–501s nhân vật; 501–534s bán hàng; 534–579s voice; 579–636s studio khác; 636–698s tài khoản/thư viện; 698–732s recap. Không áp các thời lượng này cho nội dung mới.

## Âm thanh và mức chắc chắn

AAC source được decode và phân loại bằng Earshot AST/AudioSet tại 8 cửa sổ: 0–8, 8–16, 16–26, 26–32, 295–303, 448–454, 660–668, 720–732s. Dữ liệu trong [audio-observations.json](audio-observations.json). Model nhận diện Speech 0,492–0,834 và Music 0,490–0,847 trong các mẫu: có bằng chứng máy cho lớp lời nói + nhạc. Jingle/tinkle 0,118 ở 16–26s và whoosh 0,098 ở 26–32s là tín hiệu yếu, chưa đủ kết luận âm thanh cụ thể. Xác suất không phải mức âm lượng.

Đây là phân tích tự động, chưa xác nhận bằng nghe trực tiếp. Lời nói che transient ngắn; không phát hiện không đồng nghĩa không có SFX. Chưa có stems để xác định gain từng track, BPM, nhạc, voice preset hoặc tên sound. Các SFX trong production-recipes là đề xuất tái tạo. Peak float decode của các mẫu vượt 0dBFS; không lấy mức peak này làm chuẩn mix mới.

Không đóng gói video, voice, transcript hay tài nguyên thương hiệu tác giả vào skill. Dùng footage, lời đọc và brand của dự án mới.
