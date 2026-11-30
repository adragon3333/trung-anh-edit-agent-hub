# HyperFrames integration

Trang riêng: http://localhost:4317/tools/hyperframes. Repo https://github.com/heygen-com/hyperframes đã có tại work/hyperframes-repo của workspace, commit afa27ba73510efb2a8bf246914c5ac123ac01d38. Dùng CLI 0.9.102 qua launcher trong skill đã cài, runtime Node 24.22.1. Giữ bản pin đang chạy, không tự cập nhật skill/global dependencies.

Tạo project bằng CLI init: 9 mẫu chính thức (kể cả blank), thêm tùy chọn sao chép project SRT đã dựng. Nhập project ZIP, quản lý nhiều project riêng dưới data/hyperframes/projects, mở/dừng preview, check, render draft/looks/delivery, tải source ZIP và copy prompt + đường dẫn cho agent. Source gốc không bị sửa.

Registry 448 nguồn chỉnh sửa được (210 block, 238 component) đọc từ repo; tìm theo tên, mô tả, tag và loại. Lệnh add chép nguồn vào project, không tự dựng scene thay cho người dùng. Hướng dẫn mount/snippet ở file kết quả add.json.

Editor chính thức được mở bằng URL có #project/<tên-thư-mục> trong tab riêng. HyperFrames có X-Frame-Options SAMEORIGIN nên không cố nhúng iframe hoặc gỡ header bảo vệ. Preview dùng --background --no-open: không mở cửa sổ/ứng dụng native trên máy. Project mẫu SRT đã có preview sẵn, thông tin trong HYPERFRAMES-QA.json.

Không gọi agent giả từ frontend. Người dùng chỉnh tay trong timeline editor hoặc chuyển prompt/source cho Codex/Gemini. AI/media/cloud trả phí của HeyGen cần tài khoản/provider tương ứng. CLI và editor local không đồng nghĩa toàn bộ dịch vụ HeyGen đã được cấp quyền. Một số template/assets cần Internet ở lần khởi tạo đầu.

Nhập ZIP chặn traversal/symlink, tối đa 5.000 entries và 1 GiB giải nén; server chỉ nhận project IDs do hub tạo. CLI chạy từ launcher tin cậy, không npm run hay script tùy ý trong project ZIP. Các tác vụ cùng project chạy tuần tự. Nhật ký giữ nguyên kết quả lỗi, bao gồm job QA cố ý nhập ZIP traversal và bị từ chối.

QA thật: CLI init → preview HTTP200 có deep link → check → render blank 10s 1920×1080 H.264 → ffprobe → decode toàn bộ → xem frame Title; export ZIP → nhập lại ZIP → add agent-cursor thành công; traversal ZIP bị chặn. Chạy DOM test cho trang, template select, 448 catalog, search, submit payload và link mở editor tab mới. Hồi quy Earshot vẫn có 922 MP3 demo local và click nghe không POST tạo job. Chưa kiểm tra giao diện bằng browser automation vì kết nối tab chưa khả dụng; không dùng native computer control.

License repo: Apache-2.0, bản sao tại skills/HYPERFRAMES-LICENSE. Skills dùng chung: C:/Users/Admin/.codex/skills/hyperframes, hyperframes-cli, hyperframes-registry, media-use. Mọi đường dẫn runtime cấu hình trong hyperframes_runtime.py; nếu chuyển máy cần sửa lại.
