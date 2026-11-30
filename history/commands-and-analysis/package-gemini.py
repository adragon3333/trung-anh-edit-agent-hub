from pathlib import Path
import shutil,zipfile,json
base=Path(__file__).resolve().parents[1]
out=base/'outputs/Gemini-handoff'
out.mkdir(exist_ok=True)
for folder in ['skills','scripts','review','context']:(out/folder).mkdir(exist_ok=True)
prompt='''BẠN TIẾP NHẬN NHIỆM VỤ DỰNG VIDEO HƯỚNG DẪN QUẢN TRỊ BYUS COFFEE.

Đọc HANDOFF.txt, COMMANDS.ps1.txt, kịch bản và ghi chú dựng trong gói này trước. Không nhầm với video SaaS SRT Đông Bắc 42 giây đã làm trước đó.

Đầu vào video: C:/Users/Admin/Videos/2026-11-27 15-21-43.mp4. Thời lượng 594.333s, 1920x1080, 30fps. Người dùng đã tạo voice cho bài hướng dẫn dài nhưng CHƯA gửi file voice đó trong chat hiện tại. Đợi đúng file voice BYUS rồi mới căn sub/cảnh cuối. Không lấy file Ninh Đôn 42.109s của video SRT làm voice BYUS.

Mục tiêu: dựng từ video quay màn hình thật; cắt đoạn thừa, zoom vào đúng thao tác, zoom out để lấy lại ngữ cảnh, khoanh đỏ/nổi bật con trỏ và nút cần bấm; sub karaoke/từng từ theo voice cuối. Giữ hình đủ rõ để người mới làm theo.

Âm thanh xuất: GIỮ SFX đồng bộ; KHÔNG BGM, KHÔNG nhúng voice vì người dùng tự ghép trong CapCut. “Không nhạc nền” KHÔNG có nghĩa là xóa sound hiệu ứng. Voice chỉ dùng làm nguồn timing. Xuất thêm SRT/ASS/word timestamps và hướng dẫn đặt voice tại 00:00 tốc độ 100% nếu không thay đổi voice.

Không chia đều thời gian theo số từ rồi gọi là khớp voice. Dùng timestamp từng từ từ audio cuối, soát nhận dạng tiếng Việt/tên nút, kiểm tra chỗ im lặng, ngắt câu và drift. Nếu cần cắt silence đầu voice, phải báo offset rõ ràng hoặc giữ nguyên file gốc.

Được tiếp tục công việc dựng/kiểm tra trong phạm vi người dùng đã yêu cầu khi nhận đủ input. Chưa được đăng website, xuất bản công khai hoặc thao tác thay đổi admin thực tế; đây là video hướng dẫn từ nguồn quay có sẵn.
'''
(out/'PROMPT-CHO-GEMINI.txt').write_text(prompt,encoding='utf8')
handoff='''BÀN GIAO — 27/11/2026

1. Trạng thái thực tế
- Đã xem các frame lấy mẫu mỗi 15s trên toàn bộ video nguồn, cùng nhiều frame chi tiết; chưa review realtime liên tục toàn bộ 9m54s.
- Đã soạn kịch bản đầy đủ, người dùng yêu cầu xưng “em” và thêm tag cảm xúc ElevenLabs. Người dùng nói đã tạo voice nhưng chưa cung cấp file cho bài BYUS.
- Chưa dựng, render hoặc làm sub cho video BYUS. Các output.mp4 40–42s ở thư mục trước là dự án SRT khác, không dùng làm kết quả nhiệm vụ này.
- Chưa có timecode final. Phải căn sau khi nhận voice đúng.

2. Nội dung / thứ tự
Đăng nhập wp-admin → Posts/Add Post, tiêu đề/nội dung, B/I, Add Media, ảnh/căn lề/kích thước, Categories, Featured image, Publish → Products/Add new product, tên/mô tả dài, giá Simple product, Variable product/Attributes/Pack size/1 Bag | 2 Bag | 3 Bag/Used for variations/Save attributes/Variations/tạo biến thể/giá/Save changes, mô tả ngắn, BYUS Coffee details, ảnh/gallery/danh mục/Publish → trang chủ/Edit Page/Edit with UX Builder/Change media/chỉnh text/OK/Apply/Update → WooCommerce/Settings/Shipping/Philippines/Standard delivery/Cost/Zone regions.

3. Chi tiết đã sửa cho đúng
- Categories, Featured image, Product image/gallery/categories ở cột phải.
- 150 là giá trị Cost trong video, không phải mặc định chung của WooCommerce.
- Chọn thêm Zone regions sẽ áp dụng cùng cấu hình vùng; phí khác nhau nên tạo vùng riêng. Phạm vi quốc gia bán/giao còn liên quan General.
- General và kiểm tra địa chỉ checkout là lời hướng dẫn bổ sung, chưa có cảnh nguồn đầy đủ: dùng callout hoặc quay bổ sung khi được phép, không giả là cảnh có sẵn.
- Source có OBS lúc đầu, cửa sổ chat khoảng 02:10–02:25, autofill đăng nhập, thanh thông báo debug browser, khoảng chờ/gõ dài. Cắt/che phù hợp, không công khai thông tin tài khoản/chat.

4. Skills / tài nguyên
- typo-bds.zip thực chất chứa ocean-city-hook. SHA256 của cả 5 file giống bản đã cài tại C:/Users/Admin/.codex/skills/ocean-city-hook. Đã đọc toàn bộ, không cài đè.
- Bản sao skills trong gói này: hyperframes, hyperframes-cli, hyperframes-registry, media-use và ocean-city-hook. Các đường dẫn mẫu trong skill cần kiểm tra lại; không tự áp branding Ocean City/SRT vào website BYUS.
- Không được coi skill là phần mềm render đã cài trên máy Gemini. Đọc hướng dẫn cài/chạy của skill theo môi trường.
- Không có yêu cầu tạo voice mới; dùng voice người dùng đã tạo.

5. ThreadViral local (đã đọc mã nguồn, chưa sửa/chạy cho nhiệm vụ này)
Repo: C:/Users/Admin/Documents/Codex/2026-11-04/https-github-com-tamhihihi-threadviral-ver2/work/repo-b
tvcore/tts.py: Edge TTS boundary=WordBoundary lưu .words.jsonl; read_word_boundaries chuyển offset/duration sang giây.
tvcore/procedural.py: caption_words dùng segment.words nếu có; thiếu metadata sẽ chia đều (không dùng nhánh này để hứa khớp voice).
tvcore/subtitle_styles.py: dựng ASS theo từng từ; karaoke, single, mixed; đo font, active word, motion.
studio/subtitles.js: preview hiện tại có nhánh ước lượng time/duration * words.length. Không dùng preview này làm bằng chứng word-sync.
studio/subtitle-presets.json: 18 mẫu. Các bản sao nguồn tham khảo trong context/threadviral; không phải cả ứng dụng.

6. Công cụ đã có trên máy người dùng
FFmpeg: C:/vonia/bin/ffmpeg.exe
FFprobe: [workspace]/work/tooling/node_modules/ffprobe-static/bin/win32/x64/ffprobe.exe
Python 3.12: C:/vonia/python/cpython-3.12.15-windows-x86_64-none/python.exe
Node mới: C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/node/bin/node.exe
HyperFrames launcher: C:/Users/Admin/.codex/skills/hyperframes/scripts/plugin-cli.mjs ; CLI đã dùng 0.9.102.
Chromium headless: [workspace]/work/browser/chrome-headless-shell-win64/chrome-headless-shell.exe
Whisper multilingual small/int8 có cache, word_timestamps=True, CPU. Xem helper transcription mới trong scripts; file đó được chuẩn bị cho bàn giao, chưa chạy trên voice BYUS vì chưa nhận file.

7. Deliverables mong đợi sau khi có voice
MP4 hoàn chỉnh có SFX, không nhạc/voice; project editable; captions SRT/ASS + JSON từ; bảng mapping source→timeline; ảnh QA/các mốc nhấn; metadata xác nhận stream hình/tiếng, thời lượng/fps/resolution, clipping và sync.
Không khẳng định “đã nghe” nếu chỉ đo waveform hoặc transcribe; ghi rõ phạm vi kiểm tra. Kiểm tra đầu/giữa/cuối, mỗi phần và transition.

8. Đọc gói trong Gemini
Gemini web không truy cập được đường dẫn ổ C từ nội dung TXT. Cần tải lên video nguồn gốc và file voice, hoặc dùng Gemini/agent có quyền đọc file local. ZIP này không chứa video gốc 446MB và không chứa voice chưa được gửi. Có contact sheet để nắm giao diện, không thay thế nguồn quay chất lượng đầy đủ.
'''
(out/'HANDOFF.txt').write_text(handoff,encoding='utf8')
cmd=r'''# CÁC LỆNH ĐÃ DÙNG VÀ MẪU TIẾP TỤC — đọc từng nhóm, không chạy toàn bộ mù quáng.
# PowerShell. Thay $workspace và $voice bằng đường dẫn thật.
$workspace = 'C:\Users\Admin\Documents\Codex\2026-11-27\files-pasted-by-the-user-h'
$source = 'C:\Users\Admin\Videos\2026-11-27 15-21-43.mp4'
$ffmpeg = 'C:\vonia\bin\ffmpeg.exe'
$ffprobe = Join-Path $workspace 'work\tooling\node_modules\ffprobe-static\bin\win32\x64\ffprobe.exe'

# ĐÃ CHẠY: probe nguồn BYUS
& $ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate -of json $source

# ĐÃ CHẠY: đo mức âm thanh nguồn (mean -50.7dB, max -8dB; không coi là voice mới)
& $ffmpeg -hide_banner -i $source -map 0:a:0 -af volumedetect -vn -f null -

# ĐÃ CHẠY: scripts sample.py/details.py trong work/admin-guide-review.
# Bản sao trong scripts là nguyên bản dùng cho đúng máy này; có hardcoded path.
& 'C:\vonia\python\cpython-3.12.15-windows-x86_64-none\python.exe' scripts/sample.py
& 'C:\vonia\python\cpython-3.12.15-windows-x86_64-none\python.exe' scripts/details.py

# CHỜ VOICE: mẫu chuyển MP3 cuối sang WAV 16k mono để nhận dạng.
$voice = 'THAY_BANG_FILE_VOICE_BYUS.mp3'
& $ffmpeg -v error -i $voice -ac 1 -ar 16000 work/voice-final.wav -y

# CHUẨN BỊ CHO BƯỚC SAU, CHƯA CHẠY CHO BYUS:
$env:PYTHONUTF8 = '1'
& 'C:\vonia\python\cpython-3.12.15-windows-x86_64-none\python.exe' scripts/transcribe-final-voice.py work/voice-final.wav work/voice-words.json

# HyperFrames: các lệnh này ĐÃ DÙNG ở video SRT trước, là mẫu cho project BYUS sau.
# Dùng cwd project mới. Không chạy render SRT để bàn giao nhầm dự án.
$launcher='C:\Users\Admin\.codex\skills\hyperframes\scripts\plugin-cli.mjs'
# node $launcher --cli-version 0.9.102 history --since mine --who codex
# node $launcher --cli-version 0.9.102 timeline --json
# node $launcher --cli-version 0.9.102 lint --json
# node $launcher --cli-version 0.9.102 check --json
# node $launcher --cli-version 0.9.102 snapshot --review --json
# node $launcher --cli-version 0.9.102 preview --background --port 3019 --json
# node $launcher --cli-version 0.9.102 render --fps 30 --quality delivery --workers 1 -o output.mp4
# Env đã dùng: HYPERFRAMES_FFPROBE_PATH, HYPERFRAMES_BROWSER_PATH,
# HYPERFRAMES_CACHE_DIR, HYPERFRAMES_CONFIG_DIR, PRODUCER_BROWSER_GPU_MODE=software.
# Node mặc định v20 quá cũ; dùng Node >=22. File môi trường thực tế sẽ thay đổi theo máy.

# MẪU MUX SFX sau khi render hình: không đưa voice/BGM vào lệnh.
# & $ffmpeg -i picture.mp4 -i sfx-only.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart final.mp4
# SFX cần được tạo theo timeline BYUS cuối, không tái dùng timecode 42s của SRT.

# MẪU KIỂM TRA CUỐI
# & $ffprobe -v error -show_streams -show_format -of json final.mp4
# & $ffmpeg -v error -i final.mp4 -f null -
'''
(out/'COMMANDS.ps1.txt').write_text(cmd,encoding='utf8')
script=(base/'outputs/byus-admin-voice-script.txt').read_text(encoding='utf8')
script=script.replace('mình','em').replace('Mình','Em')
for phrase,tag in [('Chào anh chị!','[happy] Chào anh chị!'),('Đầu tiên là phần đăng tin tức.','[cheerfully] Đầu tiên là phần đăng tin tức.'),('Tiếp theo là phần thêm sản phẩm.','[cheerfully] Tiếp theo là phần thêm sản phẩm.'),('Phần tiếp theo là chỉnh sửa nội dung ở trang chủ.','[cheerfully] Phần tiếp theo là chỉnh sửa nội dung ở trang chủ.'),('Cuối cùng là phần cài đặt phí vận chuyển.','[cheerfully] Cuối cùng là phần cài đặt phí vận chuyển.')]:script=script.replace(phrase,tag)
(out/'KICH-BAN-THAM-KHAO-xung-em.txt').write_text('BẢN THAM KHẢO: chuyển xưng hô từ bản nháp đã lưu. Voice cuối người dùng gửi là nguồn ưu tiên; không giả định từng chữ giống bản này.\n\n'+script,encoding='utf8')
shutil.copy2(base/'outputs/byus-admin-editing-notes.txt',out/'GHI-CHU-DUNG.txt')
for name in ['hyperframes','hyperframes-cli','hyperframes-registry','media-use','ocean-city-hook']:
 shutil.copytree(Path('C:/Users/Admin/.codex/skills')/name,out/'skills'/name,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','node_modules','.git'))
repo=Path('C:/Users/Admin/Documents/Codex/2026-11-04/https-github-com-tamhihihi-threadviral-ver2/work/repo-b')
for name in ['tvcore/subtitle_styles.py','tvcore/procedural.py','studio/subtitles.js','studio/subtitle-presets.json','studio/subtitle-fonts.json']:
 dest=out/'context/threadviral'/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(repo/name,dest)
for name in ['sample.py','details.py']:shutil.copy2(base/'work/admin-guide-review'/name,out/'scripts'/name)
for i in range(1,5):shutil.copy2(base/f'work/admin-guide-review/overview-{i}.jpg',out/f'review/overview-{i}.jpg')
helper=(base/'work/transcribe_voice.py').read_text(encoding='utf8')
helper=helper.replace("base=Path(__file__).parent","base=Path(__file__).parent\ninput_file=Path(sys.argv[1])\noutput_file=Path(sys.argv[2])")
helper=helper.replace("str(base/'voice-reference.wav')","str(input_file)")
helper=helper.replace("initial_prompt='SRT Đông Bắc. Marketing chấm Onefest chấm vê en. Đăng ký nạp tiền đăng tin. Khối kinh doanh. Nộp truy thu. Gửi lại bill.'","initial_prompt='BYUS Coffee. WordPress. WooCommerce. Posts. Products. Attributes. Variations. UX Builder. Philippines. Shipping.'")
helper=helper.replace("open(base/'voice-transcript.json','w',encoding='utf8')","open(output_file,'w',encoding='utf8')")
(out/'scripts/transcribe-final-voice.py').write_text(helper,encoding='utf8')
zip_path=base/'outputs/Gemini-handoff-BYUS.zip'
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED)as z:
 for f in out.rglob('*'):
  if f.is_file():z.write(f,f.relative_to(out))
with zipfile.ZipFile(zip_path)as z:
 assert z.testzip() is None
 assert 'PROMPT-CHO-GEMINI.txt' in z.namelist()
 print(json.dumps({'zip':str(zip_path),'files':len(z.infolist()),'bytes':zip_path.stat().st_size},ensure_ascii=False))
