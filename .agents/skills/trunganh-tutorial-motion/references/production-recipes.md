# Preset triển khai đề xuất

Thông số khởi đầu tái tạo cảm giác mẫu, không phải project gốc. Timeline ms; render bằng `frame = round(ms * fps / 1000)`.

## Hình

Mặc định 1920×1080/30fps, đổi theo brief. Palette xấp xỉ: nền #0D0B21, glow #6736B5/#B33886 opacity thấp; vàng #FFD52A; trắng #FFFFFF; pill #F35EA8 → #7668FF. Có thể dùng Be Vietnam Pro đậm hỗ trợ dấu; chưa xác nhận font gốc.

| Recipe | Preset khởi đầu | Sync |
|---|---|---|
| UI entrance | opacity 0→1, scale .96→1, 300–450ms, power2.out | Trước lời giới thiệu UI |
| Focus zoom | scale 1→1.25–1.65, pan theo bbox, 350–600ms, power2.inOut | Target ổn định trước khi gọi thao tác |
| Return | scale/pan về overview, 300–500ms | Sau khi kết quả đủ nhìn |
| Highlight | border 3–5px/1080p, padding 8–14px, draw/fade 120–220ms | Khi nhắc target |
| Click ring | scale .6→1.5, opacity 1→0, 180–240ms | Đúng tâm con trỏ bấm |
| Chapter | dim 55–70%, title fade/scale 250–350ms, hold 900–1600ms, dissolve 250ms | Tại ranh ý trong voice |
| Comic punch | scale .82→1.06→1 trong 180–280ms; hold 600–1000ms; out 120–180ms | Từ gây cười, dùng tiết chế |
| Cards | Y 16→0, opacity 0→1, 200–300ms; stagger 60–100ms | Theo các ý ngắn |

Camera có state rõ `overview → focus_bbox → overview`; không chồng tween gây drift. Ảnh và con trỏ cùng transform root. Caption/header ngoài root. Bbox normalized `[x,y,w,h]` theo ảnh nguồn; chuyển sang stage sau crop/scale để callout bám đúng. Clamp camera khi target sát biên, đưa nhãn về phía trống.

## Caption

Chia cụm khoảng 3–8 từ tùy tốc độ, tối đa 2 dòng, margin đáy 6–8%. Ở 1080p thử 42–54px, weight 800–900, stroke đen 4–7px. Phân biệt semantic highlight (từ khóa vàng cả cụm) và karaoke (đổi đúng timestamp từng từ); chưa đủ bằng chứng khẳng định mọi cụm trong mẫu là karaoke. Khi yêu cầu khớp voice, dùng alignment thật, hiệu chỉnh tên riêng và số tiền.

## Sound map tái tạo

| Hành động | SFX gợi ý | Sync |
|---|---|---|
| Click | Dry mouse click/tap, 30–60ms | Transient tại frame bấm, bù leading silence |
| Zoom/chương | Soft whoosh, 180–400ms | Đỉnh theo chuyển động, tránh che phụ âm |
| Nhãn/card | Soft pop/tick, 50–150ms | Chỉ các lần xuất hiện quan trọng |
| Hoàn tất/toast | Gentle chime, 250–600ms | Khi kết quả thật sự hiện |
| Comic punch | Muted boing/pluck hoặc tiny impact | Một điểm nhấn theo từ, tránh spam meme |

Tìm và nghe trong Earshot/Threads trước; dùng preview đã cache, không render lại để nghe. Nếu tạo asset mới, lưu provenance. Không trích nguyên audio mẫu thành thư viện.

Khởi đầu gain BGM -22 đến -18dB, SFX -10 đến -4dB so với file nguồn rồi nghe cùng voice; loudness từng asset khác nhau. Gain không phải peak/LUFS đích. Voice chính, duck BGM theo voice; master true peak không quá -1dBTP. Không normalize nâng vùng im. Bản SFX-only không cần đạt loudness voice.

Tách stem SFX/BGM/voice. Voice chỉ mux khi yêu cầu. BGM/SFX toggle độc lập. AAC 192k, stream-copy video nếu hình đã đúng; pad/trim audio về timeline. Đo RMS/peak ở cue rồi nghe spot-check: stream có mặt nhưng toàn số 0 vẫn là lỗi.

## Cue sheet ví dụ

Ví dụ 8 giây, không phải timeline gốc:

```json
{
  "fps": 30, "duration_ms": 8000,
  "include_voice": false, "include_bgm": false, "include_sfx": true,
  "cues": [
    {"id":"focus-save","start_ms":2000,"end_ms":2500,"action":"focus_zoom","target_bbox":[0.76,0.12,0.13,0.07],"sfx":"soft_whoosh"},
    {"id":"label-save","start_ms":2300,"end_ms":4000,"action":"yellow_callout","text":"LƯU THAY ĐỔI"},
    {"id":"click-save","start_ms":3000,"end_ms":3200,"action":"cursor_click","sfx":"dry_click"},
    {"id":"saved","start_ms":3800,"end_ms":4700,"action":"success_toast","sfx":"gentle_chime"},
    {"id":"return","start_ms":5000,"end_ms":5400,"action":"overview"}
  ]
}
```

Nếu footage không có toast ở 3800ms, sửa cue theo hình và voice thật. Không tự dựng thông báo thành công giả cho thao tác thất bại.
