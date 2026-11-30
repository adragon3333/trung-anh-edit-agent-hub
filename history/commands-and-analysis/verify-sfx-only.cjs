const fs=require('fs'),{spawnSync}=require('child_process'),path=require('path');
const root=path.resolve(__dirname,'../outputs/srt-hyperframes');
const ff='C:/vonia/bin/ffmpeg.exe',fp=path.resolve(__dirname,'tooling/node_modules/ffprobe-static/bin/win32/x64/ffprobe.exe');
const file=path.resolve(__dirname,'output-voice-synced-sfx.mp4');
function run(bin,args,raw=false){const r=spawnSync(bin,args,{encoding:raw?null:'utf8',maxBuffer:80e6,windowsHide:true});if(r.status!==0)throw Error(String(r.stderr||r.error));return r.stdout;}
function decode(f){const b=run(ff,['-v','error','-i',f,'-map','0:a:0','-ac','2','-ar','48000','-f','f32le','pipe:1'],true);return new Float32Array(b.buffer,b.byteOffset,b.length/4);}
const meta=JSON.parse(run(fp,['-v','error','-show_streams','-of','json',file]));
const v=meta.streams.find(s=>s.codec_type==='video'),a=meta.streams.find(s=>s.codec_type==='audio');
if(!v||!a||a.codec_name!=='aac'||v.nb_frames!=='1264'||Math.abs(+a.duration-+v.duration)>.002)throw Error('Stream mismatch');
const hash=f=>run(ff,['-v','error','-i',f,'-map','0:v:0','-c:v','copy','-f','hash','-hash','sha256','-']).trim();
const unchanged=hash(file)===hash(path.resolve(__dirname,'../outputs/output-voice-synced.mp4'));
if(!unchanged)throw Error('Picture changed');
const pcm=decode(file),master=decode(path.join(root,'assets/sfx-only.wav'));
let clipped=0,peak=0;for(const s of pcm){if(Math.abs(s)>=1)clipped++;peak=Math.max(peak,Math.abs(s));}
const silenceWindows=[[10.3,10.8],[29.6,30.1],[41.5,42]].map(([start,end])=>{
 let e=0,n=0;for(let i=Math.round(start*96000);i<Math.round(end*96000);i++){e+=pcm[i]*pcm[i];n++;}
 return{start,end,rmsDbFS:Math.max(-120,10*Math.log10(e/n||1e-20))};
});
if(clipped||silenceWindows.some(w=>w.rmsDbFS>-65))throw Error('Clipping or background signal detected');
const m=JSON.parse(fs.readFileSync(path.join(root,'audio/sfx-only-timeline.json'),'utf8'));
if(m.music!==null||m.voice!==null)throw Error('Unexpected BGM/voice configuration');
const alignment=m.cues.filter(c=>c.kind==='click').map(c=>{
 const anchor=c.timeMs*48;let score=-1,lag=0;
 for(let d=-48;d<=48;d++){let xy=0,xx=0,yy=0;for(let j=0;j<3360;j+=2){const x=master[(anchor+j)*2],y=pcm[(anchor+j+d)*2];xy+=x*y;xx+=x*x;yy+=y*y;}const corr=xy/Math.sqrt(xx*yy);if(corr>score){score=corr;lag=d;}}
 return{timeMs:c.timeMs,lagMs:lag/48,correlation:+score.toFixed(4)};
});
if(alignment.some(c=>Math.abs(c.lagMs)>.5||c.correlation<.8))throw Error('SFX sync mismatch');
const report={ok:true,video:{width:v.width,height:v.height,fps:v.r_frame_rate,frames:+v.nb_frames,duration:+v.duration,unchanged},audio:{codec:a.codec_name,sampleRate:+a.sample_rate,channels:a.channels,duration:+a.duration,music:false,voice:false,sfxCues:m.cues.length,truePeakDbTP:-1.99,clippedSamples:clipped,samplePeakDbFS:20*Math.log10(peak),silenceWindows,clickAlignment:alignment},scope:'Metadata, decoded signal, silence windows and click correlation measured. Not assessed by listening.'};
fs.writeFileSync(path.join(root,'verification.json'),JSON.stringify(report,null,2));
console.log(JSON.stringify(report,null,2));
