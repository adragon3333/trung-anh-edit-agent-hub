# SRT Đông Bắc — video đã căn theo voice

Video 1280×720, 30fps, 42,133333 giây. Có hình, animation và SFX đồng bộ; không nhạc nền, không voice.

Khi ghép, đặt file voice ElevenLabs gốc tại **00:00**, tốc độ **100%**; không cắt khoảng đầu và không tăng tốc voice. Video dài hơn file voice chưa tới 1 frame.

- `index.html`: composition chính, không gắn audio.
- `compositions/`: sáu scene HTML/CSS/GSAP đã căn lại.
- `assets/`: logo, QR, font và GSAP cục bộ.
- `VOICE-SYNC.md`, `voice-sync.json`: bảng các câu đọc và mốc animation.
- `voice-sync-check.json`, `verification.json`, `REVIEW.md`: kết quả kiểm tra.

Yêu cầu Node.js 22+, FFmpeg, FFprobe và Chromium. Dùng HyperFrames desktop để chỉnh, hoặc chạy:

```powershell
npm run dev
npm run check
npm run render -- --fps 30 --quality delivery --workers 1 -o output-voice-synced.mp4
```

Bản mã nguồn đóng gói có các WAV hiệu ứng và bản mix SFX, không chứa voice hay nhạc nền. Bản mix SFX-only hiện tại được gắn trực tiếp vào timeline.

## Tái tạo SFX

`assets/sfx-only.wav` là bản mix hiệu ứng 42,13s, không có nhạc/voice. `scripts/sfx-only.cjs` lấy mốc từ GSAP thực tế rồi ghép SFX bằng FFmpeg. Xem bảng ms tại `audio/SFX-ONLY-TIMELINE.md`.

```powershell
# FFmpeg cần có trong PATH hoặc đặt FFMPEG_PATH
npm run sfx -- --video ../output-voice-synced.mp4 --output ../output-voice-synced-sfx.mp4
```

Ghép voice gốc tại 00:00, tốc độ 100%. Không tắt âm lượng video vì video có các hiệu ứng cần giữ.
