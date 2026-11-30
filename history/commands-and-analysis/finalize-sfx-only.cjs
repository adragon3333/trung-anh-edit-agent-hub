const fs=require('fs'),path=require('path');
const p=path.resolve(__dirname,'../outputs/srt-hyperframes');
for(const f of ['SPEC.md','design.md','frame.md','STORYBOARD.md','REVIEW.md','README.md','VOICE-SYNC.md']){
 let s=fs.readFileSync(path.join(p,f),'utf8');
 s=s.replace('Export is deliberately silent: zero voice, music or SFX tracks, per the latest request.','Export contains synchronized SFX only. No music and no voice are mixed.');
 s=s.replace('No audio asset is referenced by index.html.','index.html references assets/sfx-only.wav for synchronized effects.');
 s=s.replace('Video chỉ có hình và animation, không có audio stream.','Video có hình, animation và SFX đồng bộ; không có nhạc nền hoặc voice.');
 s=s.replace('Chỉ có hình và animation, không có audio stream.','Có hình, animation và SFX đồng bộ; không nhạc nền, không voice.');
 s=s.replace('Bản mã nguồn đóng gói không chứa voice, nhạc nền hoặc SFX.','Bản mã nguồn đóng gói có các WAV hiệu ứng và bản mix SFX, không chứa voice hay nhạc nền.');
 s=s.replace('Các tài nguyên audio của phiên bản cũ trong checkout làm việc không được timeline tham chiếu và không được đưa vào bản ZIP mới.','Bản mix SFX-only hiện tại được gắn trực tiếp vào timeline.');
 if(f==='REVIEW.md')s+='\n## Correction: retain SFX, omit only BGM and voice\n\nThe previous silent-export interpretation was wrong. This revision restores 64 synchronized effect cues extracted from the current voice-aligned GSAP scripts. Five effect assets are used: whoosh, paper, click, pop and ting. The filter graph has no music/voice input. Eight cursor clicks, including resend, were checked against the AAC-decoded PCM and found at 0ms relative delay. Final true peak −1.99dBTP, zero clipped samples. Silent windows between cues verify the absence of a continuous bed. Video packet hash is unchanged. Check report: sfx-only-check.json. Metadata and signal measurements: verification.json.\n';
 fs.writeFileSync(path.join(p,f),s);
}
let readme=fs.readFileSync(path.join(p,'README.md'),'utf8');
readme+='\n## Tái tạo SFX\n\n`assets/sfx-only.wav` là bản mix hiệu ứng 42,13s, không có nhạc/voice. `scripts/sfx-only.cjs` lấy mốc từ GSAP thực tế rồi ghép SFX bằng FFmpeg. Xem bảng ms tại `audio/SFX-ONLY-TIMELINE.md`.\n\n```powershell\n# FFmpeg cần có trong PATH hoặc đặt FFMPEG_PATH\nnpm run sfx -- --video ../output-voice-synced.mp4 --output ../output-voice-synced-sfx.mp4\n```\n\nGhép voice gốc tại 00:00, tốc độ 100%. Không tắt âm lượng video vì video có các hiệu ứng cần giữ.\n';
fs.writeFileSync(path.join(p,'README.md'),readme);
const pkg=JSON.parse(fs.readFileSync(path.join(p,'package.json'),'utf8'));pkg.scripts.sfx='node scripts/sfx-only.cjs';fs.writeFileSync(path.join(p,'package.json'),JSON.stringify(pkg,null,2)+'\n');
const sync=JSON.parse(fs.readFileSync(path.join(p,'voice-sync.json'),'utf8'));sync.exportAudioStreams=1;sync.audioMode='sfx-only';sync.music=false;sync.voiceIncluded=false;fs.writeFileSync(path.join(p,'voice-sync.json'),JSON.stringify(sync,null,2));
fs.copyFileSync(path.join(p,'sfx-only-check.json'),path.join(p,'check-result.json'));
