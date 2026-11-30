# Trung Anh Học AI — Edit Agent Hub

Bản chuyển máy ngày 30/11/2026: website localhost, 8 skill, source video SaaS, demo SFX, 922 Earshot preview, 134 Threads SFX và ngữ cảnh hội thoại. Repo **private**: https://github.com/adragon3333/trung-anh-edit-agent-hub

**Tiếp tục công việc:** đọc [HANDOFF.md](HANDOFF.md). Demo hướng dẫn mới 30–60s đang chờ anh gửi voice; kịch bản ở [context/NEXT-DEMO-SCRIPT.txt](context/NEXT-DEMO-SCRIPT.txt). Dùng [prompt tiếp tục](context/CONTINUE-PROMPT.txt) cho agent máy nhà.

## Cài trên Windows

Cần Git, Python **3.12**, Node.js **22+** (khuyến nghị 24 LTS), Internet để cài lần đầu. GitHub CLI cần cho Release private. Đăng nhập đúng tài khoản có quyền repo.

```powershell
gh auth login
gh repo clone adragon3333/trung-anh-edit-agent-hub
cd trung-anh-edit-agent-hub
powershell -ExecutionPolicy Bypass -File .\Setup-Windows.ps1 -WithWhisper -WithBrowser
.\Start-Studio.cmd
```

Mở **http://localhost:4317** trong tab cần dùng. Server chỉ bind 127.0.0.1, không tự mở trình duyệt. Giữ terminal server chạy; Ctrl+C để dừng. Nếu port bận: đặt `$env:EDIT_HUB_PORT='4318'` trước khi chạy.

`Setup-Windows.ps1` tạo `.venv`, cài `requirements-lock.txt` đã kiểm tra bằng environment mới, FFmpeg đi kèm imageio-ffmpeg, FFprobe từ npm. Hai cờ tải Whisper small để nhận dạng sub và headless Chrome để render; bỏ cờ nếu chỉ xem giao diện/nghe demo. CLI HyperFrames lần đầu tải qua launcher/npm; không cần clone full engine. Cache/model/runtime không nằm trong Git.

## Lấy video gốc 446 MB

Code/source project/video demo và sound preview nằm trong Git. File quay màn hình admin lớn cùng hai ZIP skill ban đầu ở Release private `transfer-2026-11-30`, asset `original-media.zip`.

```powershell
powershell -ExecutionPolicy Bypass -File .\Restore-Media.ps1
```

Script tải bằng GitHub CLI, kiểm tra SHA256 và khôi phục vào `media/original/`. Không cần file này để mở hub. Cần khi tiếp tục edit video admin BYUS. Manifest nguồn ở `context/original-media-manifest.json`.

## Cấu hình và kiểm tra

Đường dẫn runtime mặc định theo thư mục repo. Nếu đã có FFmpeg/model/browser, tạo `hub.local.json` từ `hub.local.example.json`, chỉ giữ các khóa cần override. Có thể dùng env `EDIT_HUB_FFMPEG`, `EDIT_HUB_FFPROBE`, `EDIT_HUB_MODEL`, `EDIT_HUB_NODE`, `EDIT_HUB_BROWSER`, `EDIT_HUB_NPM_CLI`. Không commit cấu hình cá nhân hoặc token.

```powershell
.\.venv\Scripts\python.exe scripts/doctor.py
npm run check
```

Khi server chạy, `python qa.py` (bằng Python `.venv`) kiểm tra pipeline thật: tạo Earshot, mix SFX, vẽ lô, nhận dạng voice test, burn sub và dịch câu tổng hợp. Có tạo job trong `data/`, cần Whisper và Internet cho dịch; không chạy khi chỉ đổi tài liệu. Kết quả kiểm tra bản chuyển máy ở `TRANSFER-QA.json`. Các QA/notes khác ở root là lịch sử máy cũ, không phải chứng nhận cho máy mới.

## Chức năng hiện có

| Trang | Nội dung |
|---|---|
| `/skills/saas` | Video SRT thật, copy template, brief/prompt/ZIP và render |
| `/skills/land` | Vẽ ranh, glow, fill, tracking LK/RANSAC, nhãn; cần soát drift |
| `/sounds/threads` | 134 SFX grid card, preview/tải/cue |
| `/sounds/earshot` | 922 MP3 nghe ngay; tạo WAV/take mới riêng |
| `/tools/subtitles` | Whisper word timestamps, sửa/xuất SRT/VTT/ASS, dịch câu, burn sub |
| `/tools/mixer` | SFX + voice/BGM riêng, AAC 192k, giữ/tắt audio gốc |
| `/tools/hyperframes` | Project/templates/catalog, import/export/check/render, editor tab riêng |

Frontend chưa tự gọi AI agent: prompt + ZIP là phương thức bàn giao. HyperFrames dùng phiên bản 0.9.102. Tất cả các skill cần thiết nằm trong `.agents/skills`, agent đọc trực tiếp tại repo. Không cần cài global để tiếp tục dự án này.

Âm thanh/giấy phép: [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md). Lịch sử chat được xuất thành text/JSON để giữ ngữ cảnh, không phải phục hồi sidebar Codex tự động. Token đăng nhập, thư mục máy ảo, cache npm/Whisper và bản tải YouTube không được đưa lên Git.
