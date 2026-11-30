#!/usr/bin/env node
// Reproducible, dependency-free SaaS audio generation, cue extraction and FFmpeg mix.
// Usage: node scripts/audio.cjs [--video input.mp4 --output output.mp4]
// FFMPEG_PATH may select a local FFmpeg binary. Existing supplied WAV/MP3 assets are reused.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const {spawnSync} = require('node:child_process');
const root = path.resolve(__dirname, '..');
const asset = path.join(root, 'assets');
const sfxDir = path.join(asset, 'sfx');
const reportDir = path.join(root, 'audio');
for (const p of [sfxDir, reportDir]) fs.mkdirSync(p, {recursive:true});
const SR = 48000, LENGTH = 1264/30;
const ffmpeg = process.env.FFMPEG_PATH || 'ffmpeg';
let seed = 0x535254;
function noise() {seed ^= seed << 13;seed ^= seed >>> 17;seed ^= seed << 5;return (seed >>> 0)/2147483648-1;}
const sin = x => Math.sin(2*Math.PI*x);
const clamp = (v,a,b) => Math.max(a,Math.min(b,v));
function wav(file, duration, generator) {
  if (fs.existsSync(file)) return;
  const frames = Math.round(duration*SR), floats = new Float64Array(frames*2);
  let peak=0;
  for(let i=0;i<frames;i++) {
    const sample=generator(i/SR,i);
    const stereo=Array.isArray(sample)?sample:[sample,sample];
    for(let c=0;c<2;c++){const v=stereo[c];if(!Number.isFinite(v))throw Error('Invalid audio sample');floats[2*i+c]=v;peak=Math.max(peak,Math.abs(v));}
  }
  const b=Buffer.alloc(44+frames*4), gain=.98/(peak||1);
  b.write('RIFF');b.writeUInt32LE(b.length-8,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);
  b.writeUInt16LE(1,20);b.writeUInt16LE(2,22);b.writeUInt32LE(SR,24);b.writeUInt32LE(SR*4,28);
  b.writeUInt16LE(4,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(frames*4,40);
  for(let i=0;i<floats.length;i++)b.writeInt16LE(Math.round(clamp(floats[i]*gain,-1,1)*32767),44+i*2);
  fs.writeFileSync(file,b);
}
let low=0, slow=0, prev=0;
wav(path.join(sfxDir,'whoosh.wav'),.35,(t)=>{
  const p=t/.35, n=noise();
  // Moving lowpass minus low band: a soft, band-limited noise sweep.
  low+=(n-low)*(.035+.4*Math.sin(Math.PI*p)**2);slow+=(low-slow)*.018;
  return (low-slow)*Math.sin(Math.PI*p)**1.6;
});
low=0;prev=0;
wav(path.join(sfxDir,'paper.wav'),.22,(t)=>{
  const n=noise();low+=(n-low)*.22;
  const friction=(n-low)*(.6+.4*sin(37*t))*Math.exp(-13*t);
  return friction*Math.min(1,t/.006)*Math.min(1,(.22-t)/.025);
});
low=0;
wav(path.join(sfxDir,'click.wav'),.04,(t)=>{
  const n=noise();low+=(n-low)*.28;
  return ((n-low)*.8+sin(930*t)*.4)*Math.exp(-160*t)*Math.min(1,t/.0008)*Math.min(1,(.04-t)/.005);
});
wav(path.join(sfxDir,'pop.wav'),.085,t=>{
  const phase=720*t-1900*t*t;
  return sin(phase)*Math.exp(-62*t)*Math.min(1,t/.0015)*Math.min(1,(.085-t)/.012);
});
wav(path.join(sfxDir,'ting.wav'),.5,t=>{
  const v=sin(1046.5*t)*Math.exp(-7*t)+.28*sin(1569.8*t)*Math.exp(-10*t)+.13*sin(2093*t)*Math.exp(-14*t);
  return v*Math.min(1,t/.003)*Math.min(1,(.5-t)/.08);
});
// Evaluate the actual authored scene scripts with a recording GSAP timeline.
// This executes finite loops/staggers, without a browser or a wall-clock timer.
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const hosts=[...html.matchAll(/<div\b[^>]*data-composition-src="([^"]+)"[^>]*>/g)].map(m=>({
  file:m[1], start:+m[0].match(/data-start="([^"]+)"/)[1],
  id:m[0].match(/data-composition-id="([^"]+)"/)[1]
}));
const visuals=[];
for(const host of hosts){
  const scene=fs.readFileSync(path.join(root,host.file),'utf8');
  const record=(type,target,from,to,at=0)=>{
    const targets=target==='tbody tr'?Array.from({length:5},(_,i)=>'#rules-row'+i):Array.isArray(target)?target:[target];
    targets.forEach((sel,i)=>{
      const t=host.start+Number(at)+(Number(to.stagger)||0)*i;
      visuals.push({scene:host.id,source:host.file,selector:typeof sel==='string'?sel:'counter-value',type,
        startMs:Math.round(t*1000),durationMs:Math.round((to.duration||0)*(1+(to.repeat||0))*1000),
        from:typeof sel==='string'?from:{v:from.v},to:Object.fromEntries(Object.entries(to).filter(([k,v])=>typeof v!=='function'))});
    });
  };
  const tl={fromTo(target,from,to,at){record('fromTo',target,from,to,at);return this;},
    to(target,to,at){record('to',target,{},to,at);return this;}};
  const ctx={gsap:{timeline:()=>tl},window:{__timelines:{}},document:{querySelector:()=>({offsetLeft:0,offsetTop:0,offsetWidth:0,offsetHeight:0,offsetParent:null})}};
  for(const script of scene.matchAll(/<script>([\s\S]*?)<\/script>/g))vm.runInNewContext(script[1],ctx,{timeout:1000});
}
visuals.sort((a,b)=>a.startMs-b.startMs);
const cues=[];
const add=(kind,timeMs,action,selector,gainDb=-6)=>cues.push({id:'',kind,timeMs,action,selector,gainDb,file:'assets/sfx/'+kind+'.wav'});
const transitions=new Set();
const success=new Set(['#register-loaded','#repay-copied','#repay-unlock']);
for(const v of visuals){
  const s=v.selector;
  if(s.endsWith('-canvas')){
    if(v.startMs>0&&!transitions.has(v.startMs)){
      transitions.add(v.startMs);add('whoosh',v.startMs,'Zoom-blur cross dissolve',s);
    }
    continue;
  }
  if(v.type==='fromTo'&&v.to.scale===.95){add('click',v.startMs,'Cursor click',s,-4.5);continue;}
  if(s==='counter-value'){
    // Restrained, audible stepped ticks through the 1,250ms counter animation.
    for(let ms=150;ms<=v.durationMs;ms+=150)add('pop',v.startMs+ms,'Counter tick',s,-6);
    continue;
  }
  if(v.type!=='fromTo'||v.from.opacity!==0||v.to.opacity!==1)continue;
  if(/-(cursor|ring)$/.test(s)||s.startsWith('#brand-ring'))continue;
  if(success.has(s)){add('ting',v.startMs,'Success badge / toast',s,-4.5);continue;}
  if(/^#hook-(calendar|note|warning)$/.test(s)){add('paper',v.startMs,'Paper card arrival',s);continue;}
  if(s==='#repay-status'){add('pop',v.startMs,'Bill submitted badge',s);continue;}
  if(/(#brand-pill|#register-f|#rules-row|#rules-note)/.test(s))add('pop',v.startMs,'Pill / form / staggered row arrival',s);
  else if(['#register-calc','#repay-qr','#repay-bill','#rules-left','#rules-right'].includes(s))add('paper',v.startMs,'UI panel arrival',s);
  else add('pop',v.startMs,'Title / logo / control arrival',s);
}
cues.sort((a,b)=>a.timeMs-b.timeMs);
cues.forEach((c,i)=>c.id='sfx-'+String(i+1).padStart(3,'0'));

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
