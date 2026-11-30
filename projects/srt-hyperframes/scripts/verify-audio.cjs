#!/usr/bin/env node
const fs=require('node:fs'),path=require('node:path'),{spawnSync}=require('node:child_process');
const root=path.resolve(__dirname,'..');
const target=path.resolve(process.argv[2]||path.join(root,'../output.mp4'));
const original=process.argv[3]?path.resolve(process.argv[3]):null;
const ffmpeg=process.env.FFMPEG_PATH||'ffmpeg',probe=process.env.FFPROBE_PATH||'ffprobe';
function run(bin,args,binary=false){const r=spawnSync(bin,args,{encoding:binary?null:'utf8',maxBuffer:100*1024*1024,windowsHide:true});if(r.status!==0)throw Error(String(r.stderr||r.error));return r.stdout;}
function decode(file){const b=run(ffmpeg,['-v','error','-i',file,'-map','0:a:0','-f','f32le','-acodec','pcm_f32le','-ar','48000','-ac','2','pipe:1'],true);return new Float32Array(b.buffer,b.byteOffset,b.length/4);}
const meta=JSON.parse(run(probe,['-v','error','-show_streams','-show_format','-of','json',target]));
const video=meta.streams.find(s=>s.codec_type==='video'),audio=meta.streams.find(s=>s.codec_type==='audio');
if(!video||!audio)throw Error('Both video and audio streams are required');
if(video.width!==1280||video.height!==720||video.r_frame_rate!=='30/1'||audio.codec_name!=='aac')throw Error('Codec/geometry mismatch');
if(Math.abs(+video.duration-40)>.001||Math.abs(+audio.duration-40)>.001||+audio.start_time!==0)throw Error('Stream duration or start mismatch');
const pcm=decode(target),master=decode(path.join(root,'assets/audio-mix.wav'));
let peak=0,clipped=0,total=0;
const seconds=[];
for(let start=0;start<pcm.length;start+=96000){
  const end=Math.min(start+96000,pcm.length);let e=0;
  for(let i=start;i<end;i++){const v=pcm[i];peak=Math.max(peak,Math.abs(v));if(Math.abs(v)>=1)clipped++;e+=v*v;}
  total+=e;seconds.push({second:start/96000,rmsDbFS:Math.round(10*Math.log10(e/(end-start)||1e-20)*100)/100});
}
const fullSeconds=seconds.slice(0,40);
if(fullSeconds.length!==40||fullSeconds.some(s=>s.rmsDbFS<-70)||clipped)throw Error('Silent interval or clipped decoded samples');
const manifest=JSON.parse(fs.readFileSync(path.join(root,'audio/audio-timeline.json'),'utf8'));
const clickAlignment=manifest.cues.filter(c=>c.kind==='click').map(c=>{
  const anchor=Math.round(c.timeMs*48);let best={correlation:-1,lagSamples:0};
  for(let lag=-48;lag<=48;lag++){
    let xy=0,xx=0,yy=0;
    for(let j=0;j<3360;j+=2){const x=master[(anchor+j)*2],y=pcm[(anchor+j+lag)*2];xy+=x*y;xx+=x*x;yy+=y*y;}
    const corr=xy/Math.sqrt(xx*yy);
    if(corr>best.correlation)best={correlation:corr,lagSamples:lag};
  }
  return {timeMs:c.timeMs,selector:c.selector,correlation:+best.correlation.toFixed(4),lagMs:+(best.lagSamples/48).toFixed(4)};
});
if(clickAlignment.some(c=>Math.abs(c.lagMs)>.5||c.correlation<.8))throw Error('Encoded click sync verification failed: '+JSON.stringify(clickAlignment));
const hash=file=>run(ffmpeg,['-v','error','-i',file,'-map','0:v:0','-c:v','copy','-f','hash','-hash','sha256','-']).trim();
const videoHash=hash(target),videoUnchanged=original?videoHash===hash(original):null;
if(original&&!videoUnchanged)throw Error('Video bitstream changed unexpectedly');
const lr=spawnSync(ffmpeg,['-hide_banner','-i',target,'-map','0:a:0','-af','loudnorm=I=-20:TP=-1:LRA=11:print_format=json','-f','null','-'],{encoding:'utf8',maxBuffer:2e6,windowsHide:true});
if(lr.status!==0)throw Error(lr.stderr);
const loudness=JSON.parse(lr.stderr.match(/\{\s*"input_i"[\s\S]*?\}/)[0]);
if(+loudness.input_tp>-1)throw Error('AAC true peak exceeds -1 dBTP target');
const report={ok:true,video:{codec:video.codec_name,width:video.width,height:video.height,fps:video.r_frame_rate,frames:+video.nb_frames,duration:+video.duration,bitstreamSHA256:videoHash,unchangedFromOriginal:videoUnchanged},
  audio:{codec:audio.codec_name,sampleRate:+audio.sample_rate,channels:audio.channels,bitrate:+audio.bit_rate,encodeTargetBitrate:192000,startTime:+audio.start_time,duration:+audio.duration,decodedFrames:pcm.length/2,integratedLUFS:+loudness.input_i,truePeakDbTP:+loudness.input_tp,loudnessRangeLU:+loudness.input_lra,samplePeakDbFS:+(20*Math.log10(peak)).toFixed(2),clippedSamples:clipped,rmsDbFS:+(10*Math.log10(total/pcm.length)).toFixed(2),allFortySecondsContainSignal:true,seconds:fullSeconds},
  sync:{method:'Cross-correlation of each AAC-decoded click against the exact PCM master, search ±1ms; scene timing is extracted from actual GSAP scripts.',clickAlignment},
  scope:'Metadata, bitstream identity, decoded energy, loudness, true peak and click offsets measured. Not assessed by listening.'};
fs.writeFileSync(path.join(root,'audio/audio-verification.json'),JSON.stringify(report,null,2));
fs.writeFileSync(path.join(root,'verification.json'),JSON.stringify(report,null,2));
console.log(JSON.stringify({...report,audio:{...report.audio,seconds:'40 non-silent 1-second windows'}},null,2));
