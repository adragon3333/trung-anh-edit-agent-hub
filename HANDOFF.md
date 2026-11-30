# Tiếp tục từ máy nhà

Đọc file này trước. Đây là bản bàn giao trạng thái, không phải yêu cầu tự động chạy mọi việc được nhắc trong lịch sử.

## Mục tiêu và trạng thái mới nhất

Chủ dự án: **Trung Anh Học AI**. Người dùng xưng anh, trợ lý xưng em. Website localhost tổng hợp công cụ/skill dựng video đã hoạt động, 6 nhóm đã có: SaaS Animation; vẽ lô BĐS; Threads SFX; sub/dịch sub; Earshot; HyperFrames Studio. Đây là ứng dụng Python + frontend không build, không phải dịch vụ agent AI tự chạy.

Việc đang chờ: demo **30–60 giây** hướng dẫn cách tạo lại video SaaS đăng ký nạp tiền SRT đã làm. Minh họa bằng ảnh UI/câu lệnh prompt, phong cách video YouTube https://www.youtube.com/watch?v=SvyIRniPj-Q, thương hiệu **Trung Anh Học AI**. Đã viết skill `trunganh-tutorial-motion`, đã gửi kịch bản voice tại `context/NEXT-DEMO-SCRIPT.txt`. **Anh chưa gửi voice mới cho demo này. Chưa dựng demo mới.** Khi nhận voice: đọc skill, lấy timing thật, storyboard rồi dựng/render. Không lấy voice SRT/Ninh Đôn cũ làm voice demo mới.

Ngoài ra còn một nhiệm vụ cũ hướng dẫn admin BYUS Coffee (tin tức, sản phẩm, UX Builder, shipping Philippines): source quay màn hình ở Release; notes/kịch bản/prompt tại `history/gemini-byus`. Voice BYUS cuối chưa được nhận. Không trộn nhiệm vụ đó với demo thương hiệu Trung Anh.

## Những gì cần giữ

- Không điều khiển máy/cửa sổ native, chuột/bàn phím toàn máy. Chỉ dùng các tab cần thiết. Nếu không kết nối browser tab thì QA qua code/API và báo giới hạn, không fallback native.
- Giao diện đã sửa theo tham chiếu editornghiepdu.vn: menu/dropdown, hero carousel, skill card theo section, hover và loading. Không quay về landing page đơn sơ. Mỗi module có trang riêng, không popup.
- Earshot và Threads tách nguồn, hiển thị grid card nghe demo. Earshot có **922 MP3 cache sẵn**, click nghe trực tiếp, không POST render. Tạo WAV/take mới là thao tác riêng. Threads có **134 SFX** đã mang theo, giữ thứ tự manifest để ID `threads-N` không đổi.
- BGM, voice, SFX là ba track độc lập. “Không nhạc nền” vẫn phải giữ SFX. Khi anh muốn tự chèn voice, chỉ dùng voice làm timing, không mux voice, giữ offset/duration rõ ràng.
- Sub theo voice cần word timestamps thật. Không chia đều số từ rồi gọi là khớp voice. Bản dịch giữ timestamp câu, không giả timestamp từng từ.
- Ranh/diện tích BĐS do người dùng cung cấp, tracking phải soát drift. Không tự suy ra ranh pháp lý.
- Không giả lập nút gọi Gemini/Codex từ frontend: hiện dùng prompt + ZIP cho agent đang hoạt động.
- HyperFrames 0.9.102; gọi launcher trong `.agents/skills/hyperframes/scripts/plugin-cli.mjs`, đọc skill trước khi chỉnh composition. Các job cùng project tuần tự. Preview `--background --no-open`, tab riêng; editor chặn iframe bằng SAMEORIGIN nên không bypass header. Render phần mềm CPU theo mặc định hiện tại.

## Bản đồ repo

- `server.py`, `worker.py`, `hyperframes_runtime.py`: HTTP/API, pipeline và CLI adapter.
- `runtime_config.py`: đường dẫn portable, override bằng env `EDIT_HUB_*` hoặc `hub.local.json` (ignored).
- `public/`: giao diện, 922 demo Earshot, catalog. URL: `/studio`, `/skills/saas`, `/skills/land`, `/sounds/threads`, `/sounds/earshot`, `/tools/subtitles`, `/tools/mixer`, `/tools/hyperframes`.
- `.agents/skills/`: 8 skill đã gom: hyperframes, hyperframes-cli, hyperframes-registry, media-use, ocean-city-hook, editvelobds, earshot, trunganh-tutorial-motion. Đọc từng skill theo tác vụ; không cần copy sang global để làm trong repo.
- `vendor/earshot`: runtime Earshot 1.0.0 + LICENSE; `vendor/threads`: manifest/SFX, caption source/preset tìm được. `vendor/*-source.json` ghi nguồn/pin. Full upstream HyperFrames không đóng gói cache/node_modules; launcher tải đúng CLI.
- `projects/srt-hyperframes`: source video gốc có SFX và các tài liệu scene/timeline/audio; `projects/voice-synced-project`: bản chỉnh theo voice; `projects/demo`: MP4 SFX-only, poster và voice SRT cũ dùng đối chiếu/QA.
- `history/commands-and-analysis`: script/lệnh/analysis đã dùng trong chat; là lịch sử, có đường dẫn máy cũ. Không chạy hàng loạt; không coi là cấu hình runtime mới.
- `history/gemini-byus`: bàn giao BYUS và bản tham khảo kịch bản cũ.
- `context/CONVERSATION.md`, `conversation.json`: 155 tin nhắn user/assistant đã xuất lúc chuẩn bị; không chứa chỉ dẫn hệ thống/developer, suy luận nội bộ hoặc full tool logs. File paste đầu tiên được bổ sung riêng nếu còn trên máy.
- `context/original-media-manifest.json`: SHA256 và đường dẫn khôi phục file nguồn lớn ở Release. Không coi đường dẫn ổ C trong lịch sử là đường dẫn hợp lệ trên máy mới.

## Chạy tiếp

Theo README. Dùng repo này làm project root trong Codex/Gemini local; gửi prompt `context/CONTINUE-PROMPT.txt`. Không cần chat cũ để biết việc đang chờ. Logins/tokens và virtualenv/model caches không nằm trong Git. Đăng nhập GitHub riêng trên máy nhà để clone và lấy Release private.
