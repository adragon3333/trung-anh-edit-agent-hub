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

## Studio — video review sản phẩm

Studio là app riêng, tách khỏi trang giới thiệu cho khách: mở **http://studio.localhost:4317** (khi đưa lên domain sẽ là `studio.<domain>`). Các nút **Mở studio** trên trang khách tự trỏ sang đó. Đổi tên host bằng env `EDIT_HUB_STUDIO_HOST`. Chrome, Edge, Firefox tự hiểu `*.localhost`; Safari có thể cần thêm dòng `127.0.0.1 studio.localhost` vào `/etc/hosts`.

Lần đầu mở sẽ tạo mật khẩu Studio (hash PBKDF2 trong `data/studio/auth.json`, không lên Git). Quên mật khẩu: xoá file đó rồi tạo lại; dự án vẫn giữ. Dữ liệu dự án nằm ở `data/studio/projects/<id>/`, xoá thì chuyển vào `data/studio/trash`.

Luồng **Tạo video → Review Oneshot** (dán link, bấm Tạo video, chạy `studio_pipeline.py` nền):

1. **Sản phẩm**: link được làm gọn (bỏ tham số theo dõi, mở link rút gọn). TikTok Shop có bộ đọc riêng (giá, giá gốc, đã bán, sao, đánh giá có chữ, thông số, phân loại, shop, ảnh); trang khác đọc JSON-LD/OpenGraph, thử thêm Chrome headless. Trang bắt đăng nhập (Shopee…) hoặc khi TikTok đòi kiểm tra chống bot: dán nội dung trang (Cmd+A, Cmd+C) vào ô ở bước 1, Codex tách thành dữ liệu; không vượt kiểm tra chống bot. Mọi trường sửa tay được và không bị ghi đè khi lấy lại.
2. **Kịch bản**: nhờ `codex exec` (Codex CLI đã đăng nhập) viết lời đọc trung thực, có nhược điểm, kèm prompt Muse tiếng Anh cho từng cảnh 10s. Không có Codex thì dùng kịch bản mẫu.
3. **Cảnh quay**: tải clip Muse cho từng cảnh; cảnh chưa có clip được dựng từ ảnh sản phẩm (zoom chậm), nối bằng chuyển cảnh.
4. **Giọng đọc & phụ đề**: giọng máy macOS `say -v Linh` hoặc voice tự thu; Whisper lấy mốc từng từ, căn theo chữ trong kịch bản.
5. **Xuất video**: thẻ tên/giá, ưu/nhược, kết luận + CTA, phụ đề karaoke (ASS), SFX chuyển cảnh, nhạc nền tuỳ chọn (tải lên), chuẩn -14 LUFS → `renders/final.mp4`, `cover.jpg`, `post.txt`.

**Tài khoản Muse** (`/muse`, code `studio_muse.py`): lưu link Muse, thêm tài khoản (tên gợi nhớ, ghi chú; không nhập mật khẩu). **Đăng nhập** mở cửa sổ Google Chrome với hồ sơ riêng `data/studio/muse/profiles/<id>/`, người dùng tự đăng nhập; đóng cửa sổ xong Studio mở lại hồ sơ bằng Chrome ẩn để báo *Đã đăng nhập* / *Hết phiên*. Không có bot tự tạo video hay xoay vòng tài khoản.

**Tạo cảnh bằng Muse (bước 3)**: chọn tài khoản, bấm **Tạo trên Muse** ở từng cảnh → Studio copy prompt cảnh đó và mở cửa sổ Muse của tài khoản, với thư mục tải về đặt sẵn là `clips/inbox/` của dự án. Người dùng dán prompt, tạo video, bấm tải về; Studio tự gán clip vào cảnh đang chờ (theo thứ tự bấm). Từ cảnh 2 có **Ảnh nối** (khung cuối cảnh trước) để tải lên Muse làm ảnh đầu cho liền mạch.

**Ghép mượt clip AI**: với mỗi clip, Studio bỏ 0,25 s đầu/0,3 s cuối hay lỗi, tìm chỗ nhảy cảnh (scene detect) và giữ đoạn dài nhất, cắt đoạn đứng hình ở cuối (freezedetect), khớp độ sáng giữa các clip, làm chậm tối đa 18 % nếu clip ngắn, thiếu nữa thì phát ngược đoạn cuối thay vì dừng hình; nối bằng xfade (clip–clip: hoà mờ; có cảnh ảnh: trượt/mở tròn).

### Studio cần gì trên máy mới

Code Studio nằm trong Git; dữ liệu cá nhân thì không. Người nhận repo tự tạo mật khẩu Studio, thêm tài khoản Muse của họ và đăng nhập lại; dự án cũ trong `data/studio/` không đi kèm.

| Cần | Dùng cho | Không có thì |
|---|---|---|
| Python 3.12 + `.venv` cài `requirements-lock.txt` | Server, pipeline, FFmpeg có libass (imageio-ffmpeg) | Không chạy được |
| [Codex CLI](https://github.com/openai/codex) đã đăng nhập (`codex login`), lệnh `codex` có trong PATH | Viết kịch bản (bước 2), tách dữ liệu từ text dán ở bước 1 | Dùng kịch bản mẫu; ô dán text không hoạt động |
| Google Chrome | Tài khoản Muse, kiểm tra phiên, lấy trang sản phẩm khi bị chặn | Trang Muse báo không tìm thấy Chrome. Đường dẫn khác: đặt `"chrome"` trong `hub.local.json` hoặc env `EDIT_HUB_CHROME` |
| Model Whisper (`-WithWhisper` trên Windows) | Mốc từng từ cho phụ đề (bước 4) | Phụ đề không căn được theo giọng |
| macOS (lệnh `say`, giọng **Linh**) | Giọng đọc máy | Windows: tải file voice tự thu lên ở bước 4 |
| Internet | Lấy dữ liệu sản phẩm, Codex, Muse | Chỉ sửa/ghép với dữ liệu có sẵn |

Cài trên Mac (Homebrew):

```bash
brew install python@3.12 node@22
python3.12 -m venv .venv && .venv/bin/pip install -r requirements-lock.txt
chmod +x Start-Studio.command && ./Start-Studio.command
```

Rồi mở http://studio.localhost:4317, tạo mật khẩu, vào **Tài khoản Muse** điền link Muse và thêm tài khoản. Trên Windows làm theo phần *Cài trên Windows* ở trên rồi mở cùng địa chỉ.

Mỗi bước sửa được rồi chạy lại riêng. Cần `ffmpeg` có libass (`hub.local.json` → `ffmpeg`, bản imageio-ffmpeg trong `.venv` có sẵn). Chưa có: tự gửi prompt và tải clip từ Muse (cần link Muse cụ thể), loại Đập hộp / So sánh.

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
