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
const SR = 48000, LENGTH = 40;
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
const chords=[[146.832,184.997,220,277.183],[123.471,146.832,184.997,220],[97.999,123.471,146.832,184.997],[110,138.591,164.814,246.942]];
let smoothL=0,smoothR=0;
wav(path.join(sfxDir,'bgm.wav'),LENGTH,t=>{
  const ci=Math.floor(t/5), phase=t%5, chord=chords[ci%4];
  const tail=chords[(ci+3)%4];
  const cross=Math.min(1,phase/.6), fadeIn=Math.min(1,t/1.1), fadeOut=Math.min(1,(LENGTH-t)/2.1);
  let l=0,r=0;
  for(let k=0;k<4;k++){
    const a=chord[k],p=tail[k];
    l+=.105*(sin(a*.9993*t)+.18*sin(2*a*t))*cross;
    r+=.105*(sin(a*1.0007*t+.11)+.18*sin(2*a*t+.2))*cross;
    if(ci>0){l+=.105*sin(p*.9993*t)*(1-cross);r+=.105*sin(p*1.0007*t+.11)*(1-cross);}
  }
  // 96 BPM, warm eighth-note arpeggio with a soft bass pulse and brushed tick.
  const beat=.625, q=t%(beat/2), eighth=Math.floor(t/(beat/2));
  const note=chord[[0,2,1,3,2,1,3,2][eighth%8]]*2;
  const pluck=.18*(sin(note*q)+.13*sin(note*2*q))*Math.exp(-13*q)*Math.min(1,q/.009);
  const k=t%beat, bass=.13*sin(chord[0]/2*k)*Math.exp(-8*k)*Math.min(1,k/.012);
  const brush=.014*noise()*Math.exp(-100*q)*Math.min(1,q/.002);
  l+=pluck*.85+bass+brush;r+=pluck+bass-brush;
  smoothL+=(l-smoothL)*.23;smoothR+=(r-smoothR)*.23;
  return [smoothL*fadeIn*fadeOut,smoothR*fadeIn*fadeOut];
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
    for(let ms=150;ms<=1200;ms+=150)add('pop',v.startMs+ms,'Counter tick',s,-6);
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
const requiredClicks=[7000,10050,13300,17000,21100,23550,28300];
if(JSON.stringify(cues.filter(c=>c.kind==='click').map(c=>c.timeMs))!==JSON.stringify(requiredClicks))throw Error('GSAP click timing changed; review cue schedule.');
if(JSON.stringify([...transitions])!==JSON.stringify([4500,8000,19000,31000,36000]))throw Error('Scene boundary drift');
const bgm=fs.existsSync(path.join(asset,'bgm.mp3'))?'assets/bgm.mp3':'assets/sfx/bgm.wav';
const voice=fs.existsSync(path.join(asset,'voiceover.mp3'))?'assets/voiceover.mp3':null;
const manifest={sampleRate:SR,durationMs:40000,provenance:'Extracted by executing the actual scene GSAP scripts against a recording timeline.',
  music:{file:bgm,gainDb:-19,fadeInMs:1100,fadeOutMs:2100},voice:voice?{file:voice,gainDb:0,duckMusic:true}:null,
  limiter:{ceilingDbTP:-2,lookaheadMs:5,autoMakeup:false},cues,visuals};
fs.writeFileSync(path.join(reportDir,'audio-timeline.json'),JSON.stringify(manifest,null,2));
let md='# Audio timeline · GSAP timestamps\n\nAll positions are absolute milliseconds from video start. Scene-local GSAP offsets are resolved from index.html. WAV attacks begin at the animation event; clicks are 40ms with a sub-ms attack. Counter ticks span the actual counter tween. Decorative cursor travel, exit fades and background rings are listed in JSON without extra repeated sounds.\n\n';
md+='BGM: '+bgm+' · 0–40,000ms · gain −19dB. SFX: −6 to −4.5dB gain; source peaks −0.18dBFS. Final oversampled ceiling −2dBFS, no automatic makeup.\n\n';
md+='| Timestamp (ms) | SFX | Animation / target | Gain (dB) |\n|---:|---|---|---:|\n';
for(const c of cues)md+=`| ${c.timeMs} | ${c.kind} | ${c.action}: \`${c.selector}\` | ${c.gainDb} |\n`;
md+='\n## All visual tween starts\n\n| Start (ms) | Duration (ms) | Scene | Target |\n|---:|---:|---|---|\n';
for(const v of visuals)md+=`| ${v.startMs} | ${v.durationMs} | ${v.scene} | \`${v.selector}\` |\n`;
fs.writeFileSync(path.join(reportDir,'AUDIO-TIMELINE.md'),md);

function run(args){const r=spawnSync(ffmpeg,args,{cwd:root,encoding:'utf8',maxBuffer:10*1024*1024,windowsHide:true});if(r.status!==0)throw Error(r.stderr||r.error?.message);return r;}
const kinds=[...new Set(cues.map(c=>c.kind))], args=['-hide_banner','-y','-i',path.join(root,bgm)];
for(const k of kinds)args.push('-i',path.join(sfxDir,k+'.wav'));
if(voice)args.push('-i',path.join(root,voice));
const filters=[], labels=[];
filters.push(`[0:a]aresample=${SR},aformat=channel_layouts=stereo,atrim=duration=40,apad=whole_dur=40,asetpts=PTS-STARTPTS,volume=-19dB${bgm.endsWith('.mp3')?',afade=t=in:d=1.1,afade=t=out:st=37.9:d=2.1':''}[bed]`);
if(voice){
  const vi=kinds.length+1;
  filters.push(`[${vi}:a]aresample=${SR},aformat=channel_layouts=stereo,apad=whole_dur=40,atrim=duration=40,asplit=2[voice][sidechain]`);
  filters.push('[bed][sidechain]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=300:makeup=1[music]');
  labels.push('[music]','[voice]');
}else labels.push('[bed]');
for(let ki=0;ki<kinds.length;ki++){
  const cs=cues.filter(c=>c.kind===kinds[ki]);
  const branches=cs.map(c=>'['+c.id+'-src]');
  filters.push(`[${ki+1}:a]aresample=${SR},aformat=channel_layouts=stereo,asplit=${cs.length}${branches.join('')}`);
  for(const c of cs){filters.push(`[${c.id}-src]volume=${c.gainDb}dB,adelay=${c.timeMs}|${c.timeMs}[${c.id}]`);labels.push('['+c.id+']');}
}
filters.push(`${labels.join('')}amix=inputs=${labels.length}:normalize=0:duration=longest,aresample=192000,alimiter=limit=0.794328:level=false:attack=5:release=50:latency=true,aresample=48000,atrim=duration=40,apad=whole_dur=40[master]`);
const filterFile=path.join(reportDir,'mix.ffscript');fs.writeFileSync(filterFile,filters.join(';\n'));
args.push('-filter_complex_script',filterFile,'-map','[master]','-c:a','pcm_s24le','-ar','48000','-ac','2',path.join(asset,'audio-mix.wav'));
run(args);
// The exact offline master is also the HyperFrames preview/re-render audio.
const tag='<audio id="audio-master" class="clip" src="assets/audio-mix.wav" data-start="0" data-duration="40" data-track-index="2" data-volume="1" preload="auto"></audio>';
let updated=html.replace(/<!-- AUDIO-MASTER-BEGIN -->[\s\S]*?<!-- AUDIO-MASTER-END -->\s*/g,'');
updated=updated.replace('</div><script>window.__timelines',`<!-- AUDIO-MASTER-BEGIN -->${tag}<!-- AUDIO-MASTER-END --></div><script>window.__timelines`);
if(!updated.includes(tag))throw Error('Cannot locate root composition insertion point');
fs.writeFileSync(path.join(root,'index.html'),updated);
const arg=(key)=>{const i=process.argv.indexOf(key);return i<0?null:process.argv[i+1];};
const video=arg('--video'),output=arg('--output');
if(video){
  if(!output)throw Error('--output required with --video');
  run(['-hide_banner','-y','-i',path.resolve(video),'-i',path.join(asset,'audio-mix.wav'),'-map','0:v:0','-map','1:a:0',
    '-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t','40','-movflags','+faststart',path.resolve(output)]);
}
console.log(JSON.stringify({ok:true,cues:cues.length,visualTweens:visuals.length,transitions:[...transitions],clicks:requiredClicks,
  successMs:cues.filter(c=>c.kind==='ting').map(c=>c.timeMs),music:bgm,voice,master:'assets/audio-mix.wav',output},null,2));

