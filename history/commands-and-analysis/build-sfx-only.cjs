const fs=require('fs'),path=require('path');
const p=path.resolve(__dirname,'../outputs/srt-hyperframes');
const old=fs.readFileSync(path.join(p,'scripts/audio.cjs'),'utf8');
let prefix=old.slice(0,old.indexOf('const chords='));
prefix=prefix.replace('const SR = 48000, LENGTH = 40;','const SR = 48000, LENGTH = 1264/30;');
let extraction=old.slice(old.indexOf('// Evaluate the actual authored'),old.indexOf('const requiredClicks='));
extraction=extraction.replace('ms<=1200','ms<=v.durationMs');
const tail=String.raw`
const requiredClicks=[9600,12600,15850,19860,23280,25300,26900,36240];
if(JSON.stringify(cues.filter(c=>c.kind==='click').map(c=>c.timeMs))!==JSON.stringify(requiredClicks))throw Error('Voice-aligned click times changed');
const manifest={sampleRate:SR,durationMs:LENGTH*1000,music:null,voice:null,mode:'SFX only; no BGM or voice input',limiterCeilingDb:-2,cues,visuals};
fs.writeFileSync(path.join(reportDir,'sfx-only-timeline.json'),JSON.stringify(manifest,null,2));
fs.writeFileSync(path.join(reportDir,'SFX-ONLY-TIMELINE.md'),'# SFX theo timeline voice\n\nChỉ có hiệu ứng, không nhạc và không voice. Các mốc lấy trực tiếp từ GSAP hiện tại.\n\n| Mốc (ms) | SFX | Chuyển động |\n|---:|---|---|\n'+cues.map(c=>'| '+c.timeMs+' | '+c.kind+' | '+c.selector+' |\n').join(''));
function run(args){const r=spawnSync(ffmpeg,args,{cwd:root,encoding:'utf8',maxBuffer:10*1024*1024,windowsHide:true});if(r.status!==0)throw Error(r.stderr||r.error?.message);return r;}
const kinds=[...new Set(cues.map(c=>c.kind))];
const args=['-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=stereo:d='+LENGTH];
for(const k of kinds)args.push('-i',path.join(sfxDir,k+'.wav'));
const filters=[],labels=['[0:a]'];
for(let ki=0;ki<kinds.length;ki++){
 const cs=cues.filter(c=>c.kind===kinds[ki]);
 filters.push('['+(ki+1)+':a]aresample=48000,aformat=channel_layouts=stereo,asplit='+cs.length+cs.map(c=>'['+c.id+'-src]').join(''));
 for(const c of cs){filters.push('['+c.id+'-src]volume='+c.gainDb+'dB,adelay='+c.timeMs+'|'+c.timeMs+'['+c.id+']');labels.push('['+c.id+']');}
}
filters.push(labels.join('')+'amix=inputs='+labels.length+':normalize=0:duration=first,aresample=192000,alimiter=limit=0.794328:level=false:attack=5:release=50:latency=true,aresample=48000,atrim=duration='+LENGTH+',apad=whole_dur='+LENGTH+'[master]');
const filterFile=path.join(reportDir,'sfx-only.ffscript');fs.writeFileSync(filterFile,filters.join(';\n'));
run([...args,'-filter_complex_script',filterFile,'-map','[master]','-c:a','pcm_s24le','-ar','48000','-ac','2',path.join(asset,'sfx-only.wav')]);
const tag='<audio id="audio-sfx" class="clip" src="assets/sfx-only.wav" data-start="0" data-duration="42.133333" data-track-index="2" data-volume="1" preload="auto"></audio>';
let updated=html.replace(/<!-- AUDIO-MASTER-BEGIN -->[\s\S]*?<!-- AUDIO-MASTER-END -->\s*/g,'').replace(/<!-- SFX-ONLY-BEGIN -->[\s\S]*?<!-- SFX-ONLY-END -->\s*/g,'');
updated=updated.replace('</div><script>window.__timelines','<!-- SFX-ONLY-BEGIN -->'+tag+'<!-- SFX-ONLY-END --></div><script>window.__timelines');
if(!updated.includes(tag))throw Error('Audio insertion failed');fs.writeFileSync(path.join(root,'index.html'),updated);
const arg=key=>{const i=process.argv.indexOf(key);return i<0?null:process.argv[i+1]};
const video=arg('--video'),output=arg('--output');
if(video){if(!output)throw Error('--output required');run(['-v','error','-y','-i',path.resolve(video),'-i',path.join(asset,'sfx-only.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',path.resolve(output)]);}
console.log(JSON.stringify({ok:true,cues:cues.length,clicks:requiredClicks,music:null,voice:null,output},null,2));
`;
fs.writeFileSync(path.join(p,'scripts/sfx-only.cjs'),prefix+extraction+tail);
