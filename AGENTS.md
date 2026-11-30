# Hướng dẫn bản Git chuyển máy

Đọc HANDOFF.md và README.md trước. runtime_config.py thay các đường dẫn máy cũ. Các file lịch sử/QA chứa ổ C là bằng chứng cũ, không phải cấu hình hiện hành. Không sửa bản source ở máy cũ. Chỉ làm trong repo này.

# Trung Anh Học AI project

Thương hiệu chính thức: Trung Anh Học AI. Giao diện v2 dùng public/storefront.js + storefront.css, tái sử dụng module app.js cho studio. Không sửa về kiểu landing page slogan cũ: giữ menu dropdown, hero carousel, các hàng skill box riêng và loading.

Phản hồi mới: mọi công cụ mở trang riêng qua routes.js/page-shell.js, không dùng dialog/popup. Các URL /studio, /skills/saas, /skills/land, /sounds/threads, /sounds/earshot, /tools/subtitles, /tools/mixer được server trả app shell để refresh/deep link hoạt động. Earshot và Threads trình bày bằng grid card có nghe demo/play-pause; không chuyển lại thành list.

Nghe Earshot phải phát trực tiếp demo MP3 local, không gửi POST tạo job. Đã lưu đủ 922 demo chính thức tại public/assets/earshot-previews/ (~29.13 MiB), manifest earshot-previews.json ghi nguồn/hash/duration. Server đăng ký source Earshot variant preview, tách với variant generated WAV. Xuất WAV hoặc tạo phiên bản mới mới dùng worker; không đưa lại bước render vào nút Nghe. Preview loop/ambience có thể cắt khoảng 6 giây theo nguồn, giữ rõ phân biệt demo và file WAV đầy đủ.

Yêu cầu điều khiển của người dùng: chỉ thao tác các tab trình duyệt cần thiết. Không điều khiển cửa sổ native, bàn phím/chuột toàn máy hoặc đổi tab bằng phím tắt native. Nếu kết nối tab không khả dụng, kiểm tra mã/API và ghi rõ giới hạn QA, không fallback sang điều khiển máy.

Phạm vi hiện tại: 6 nhóm — 5 nhóm đã duyệt (SaaS, editvelobds, Threads SFX, sub/dịch sub, Earshot) và HyperFrames Studio vừa được người dùng yêu cầu tích hợp. Không thêm nhóm khác khi chưa được yêu cầu.

Website localhost: `server.py` (HTTP/API) + `worker.py` (subprocess jobs) + `public/` (buildless frontend). Chạy bằng `Start-Studio.cmd` hoặc Python runtime trong README. Không cần npm build.

Skill cài trong `.agents/skills/earshot` và `.agents/skills/editvelobds`. Earshot tạo WAV qua Python environment riêng. Khi agent mở project này ở turn sau, có thể dùng skill Earshot đã cài. Các skill HyperFrames, hyperframes-cli, hyperframes-registry, media-use hiện có tại `C:/Users/Admin/.codex/skills/`; đọc trước khi chỉnh hoặc render composition.

Các nguồn cần giữ: project SaaS gốc `../srt-hyperframes/`; source Threads theo đường dẫn trong server.py; repo Earshot `../../work/earshot`. Chỉ tạo bản sao, không sửa các repo nguồn từ hub.

Không BGM vẫn giữ SFX. Không chèn voice nếu người dùng muốn tự chèn. Không mô phỏng timestamp bằng chia đều từ: dùng ASR word timestamps, cho phép sửa. Dịch giữ mốc câu, không gán timestamp từng từ giả. Ranh đất/diện tích do người dùng cung cấp; cần kiểm tra drift ở footage thật.

Không giả lập nút agent. Handoff dùng prompt + project ZIP. Để tự viết scene mới cần agent đang chạy, không có kết nối Codex/Gemini tự động trong frontend.

Kiểm tra Python compile, JS syntax, HTTP APIs và `qa.py` sau khi thay đổi pipeline. `qa.py` dùng đoạn voice local 4s, footage testsrc và câu chữ tổng hợp để thử dịch; không gửi voice riêng tới dịch vụ dịch.

HyperFrames tích hợp tại /tools/hyperframes; adapter hyperframes_runtime.py gọi launcher CLI 0.9.102, không chạy npm scripts của project nhập. Dùng --no-open khi mở preview, không tự mở native browser. Project trong data/hyperframes/projects; native editor chạy localhost riêng, URL phải có #project/<cwd-name>. 9 templates + SRT riêng, 210 blocks và 238 components. Import ZIP kiểm tra path/symlink và giới hạn dung lượng. Các job cùng một project phải chạy tuần tự.

Editor HyperFrames có X-Frame-Options SAMEORIGIN, vì vậy dùng link tab riêng; không embed iframe, không proxy gỡ header. Không mở native browser tự động. Project SRT demo sẵn trong danh sách; blank QA chỉ dùng kiểm tra runtime.
