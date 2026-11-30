import json, os, sys, subprocess, shutil, zipfile, html, math
from pathlib import Path
from server import FFMPEG, FFPROBE, MODEL, BASE, ROOT, probe
from runtime_config import NODE, CLI, SRT_SOURCE, hyperframes_env

jobpath=Path(sys.argv[1]);job=json.loads(jobpath.read_text(encoding='utf-8'));P=job['payload'];OUT=jobpath.parent

def run(args):
    print('Running:', ' '.join(str(x) for x in args), flush=True)
    subprocess.run([str(x) for x in args],check=True)

def write(name,value):
    (OUT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf-8')

def artifact(name,label=None):return {'name':label or name,'url':f'/files/{OUT.name}/{name}','id':f'{OUT.name}/{name}'}
def stamp(t,sep=','):
    ms=max(0,round(float(t)*1000));s,ms=divmod(ms,1000);m,s=divmod(s,60);h,m=divmod(m,60)
    return f'{h:02}:{m:02}:{s:02}{sep}{ms:03}'

def ass_time(t):
    ms=max(0,round(float(t)*100));s,cs=divmod(ms,100);m,s=divmod(s,60);h,m=divmod(m,60)
    return f'{h}:{m:02}:{s:02}.{cs:02}'
def clean(text):return str(text).replace('\\','').replace('{','').replace('}','').replace('\n',' ')

def export_subs(transcript):
    segs=transcript['segments']
    (OUT/'captions.srt').write_text('\n\n'.join(f'{i+1}\n{stamp(s["start"])} --> {stamp(s["end"])}\n{s["text"].strip()}' for i,s in enumerate(segs))+'\n',encoding='utf-8-sig')
    (OUT/'captions.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(f'{stamp(s["start"],".")} --> {stamp(s["end"],".")}\n{s["text"].strip()}' for s in segs),encoding='utf-8')
    head='''[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial,62,&H00FFFFFF,&H00FFFFFF,&H0015110F,&H60000000,-1,0,0,0,100,100,0,0,1,3,1,2,140,140,80,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
    lines=[]
    for s in segs:
        words=s.get('words',[])
        # Word highlight is tied to measured start/end, including gaps; no even division fallback.
        if words and not transcript.get('translated'):
            base=' '.join(clean(x['word']) for x in words)
            lines.append(f'Dialogue: 0,{ass_time(s["start"])},{ass_time(s["end"])},Default,,0,0,0,,{base}')
            for w in words:
                a=float(w['start']); b=float(w['end'])
                if b<=a:continue
                text=' '.join(('{\\c&H00D4FF&}'+clean(x['word'])+'{\\c&HFFFFFF&}') if x is w else clean(x['word']) for x in words)
                lines.append(f'Dialogue: 1,{ass_time(a)},{ass_time(b)},Default,,0,0,0,,{text}')
        else:lines.append(f'Dialogue: 0,{ass_time(s["start"])},{ass_time(s["end"])},Default,,0,0,0,,{clean(s["text"])}')
    (OUT/'captions.ass').write_text(head+'\n'.join(lines),encoding='utf-8-sig')
    write('transcript.json',transcript)
    return [artifact(x) for x in ('transcript.json','captions.srt','captions.vtt','captions.ass')]

def main():
    kind=job['type']
    if kind=='hyperframes':
        from hyperframes_runtime import run_task
        return run_task(P,OUT)
    if kind=='earshot':
        from earshot.make import make
        want=str(P.get('want','a soft success chime'))[:500]
        r=make(want if not P.get('sound') else None,sound=P.get('sound'),out=str(OUT/'result.wav'),seed=int(P.get('seed',0)),dur=min(30,max(.03,float(P['duration']))) if P.get('duration') else None)
        write('earshot-report.json',r)
        return {'files':[artifact('result.wav'),artifact('earshot-report.json')],'summary':r.get('summary'),'probe':probe(OUT/'result.wav')}
    if kind=='subtitles':
        from faster_whisper import WhisperModel
        if not MODEL.exists():raise ValueError('Không tìm thấy model Whisper local')
        print('Loading local Whisper small CPU. First call may take a moment.',flush=True)
        model=WhisperModel(str(MODEL),device='cpu',compute_type='int8',cpu_threads=4)
        # Decode through installed FFmpeg: newer PyAV builds changed their open() signature.
        import numpy as np
        decoded=subprocess.check_output([str(FFMPEG),'-v','error','-i',P['file_path'],'-vn','-ac','1','-ar','16000','-f','f32le','-'])
        audio=np.frombuffer(decoded,dtype=np.float32)
        segments,info=model.transcribe(audio,language=P.get('language') or None,word_timestamps=True,vad_filter=True)
        chunks=[]
        for s in segments:
            words=[{'start':w.start,'end':w.end,'word':w.word.strip(),'probability':w.probability} for w in s.words or []]
            # Readable captions: at most 8 words, preserve actual ASR times.
            for i in range(0,len(words),8):
                ws=words[i:i+8];chunks.append({'start':ws[0]['start'],'end':ws[-1]['end'],'text':' '.join(w['word'] for w in ws),'words':ws})
            print(f'{s.end:.2f}s: {s.text}',flush=True)
        trans={'language':info.language,'segments':chunks,'timing':'ASR measured word timestamps; review recognition before delivery'}
        return {'files':export_subs(trans),'segments':len(chunks),'language':info.language}
    if kind in ('translate','export','burn'):
        trans=json.loads(Path(P['transcript_path']).read_text(encoding='utf-8-sig'))
        if kind=='export': return {'files':export_subs(trans)}
        if kind=='translate':
            import requests, time
            dest=P.get('target','en')
            if dest not in ('vi','en','ja','ko','zh-CN'):raise ValueError('Ngôn ngữ đích không hỗ trợ')
            for s in trans['segments']:
                r=requests.get('https://translate.googleapis.com/translate_a/single',params={'client':'gtx','sl':'auto','tl':dest,'dt':'t','q':s['text']},timeout=30)
                if r.status_code==429:raise ValueError('Google Translate đang giới hạn truy cập. Giữ nguyên bản sub nguồn và thử lại sau.')
                r.raise_for_status();value=r.json()
                s['text']=''.join(part[0] for part in value[0] if part[0]);s.pop('words',None)
                print(s['text'],flush=True)
                time.sleep(.25)
            trans['translated']=True;trans['language']=dest;trans['timing']='Sentence timing preserved; translated text has no word alignment'
            return {'files':export_subs(trans)}
        export_subs(trans)
        # Relative ASS path avoids Windows drive-colon filter escaping.
        subprocess.run([str(FFMPEG),'-hide_banner','-y','-i',P['video_path'],'-vf','ass=captions.ass','-c:v','libx264','-preset','fast','-crf','20','-c:a','copy','-movflags','+faststart','result.mp4'],cwd=OUT,check=True)
        return {'files':[artifact('result.mp4')],'probe':probe(OUT/'result.mp4')}
    if kind=='mix':
        video=P['video_path'];duration=float(probe(video)['format']['duration'])
        args=[FFMPEG,'-hide_banner','-y','-i',video];filters=[];tracks=[];idx=1
        if P.get('keep_original',True):
            if any(s['codec_type']=='audio' for s in probe(video)['streams']):
                filters.append('[0:a]aresample=48000[a0]');tracks.append('[a0]')
        for key,db in [('voice',0),('bgm',-20)]:
            if P.get(key+'_path'):
                if key=='bgm':args+=['-stream_loop','-1']
                args+=['-i',P[key+'_path']]
                filters.append(f'[{idx}:a]aresample=48000,volume={float(P.get(key+"_db",db))}dB,atrim=0:{duration}[a{idx}]');tracks.append(f'[a{idx}]');idx+=1
        for cue in P.get('cues',[]):
            ms=max(0,int(cue.get('ms',0)));gain=min(0,max(-60,float(cue.get('db',-4))))
            args+=['-i',cue['path']];filters.append(f'[{idx}:a]aresample=48000,volume={gain}dB,adelay={ms}:all=1[a{idx}]');tracks.append(f'[a{idx}]');idx+=1
        if not tracks:raise ValueError('Chọn SFX, voice hoặc nhạc nền để mix')
        filters.append(''.join(tracks)+f'amix=inputs={len(tracks)}:duration=longest:normalize=0,alimiter=limit=0.89:level=0,apad,atrim=0:{duration}[mix]')
        args+=['-filter_complex',';'.join(filters),'-map','0:v:0','-map','[mix]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(duration),'-movflags','+faststart',OUT/'result.mp4']
        run(args);write('cues.json',P.get('cues',[]))
        return {'files':[artifact('result.mp4'),artifact('cues.json')],'probe':probe(OUT/'result.mp4')}
    if kind=='saas':
        source=SRT_SOURCE;dest=OUT/'project';shutil.copytree(source,dest,ignore=shutil.ignore_patterns('.hyperframes','*check*.json'))
        brand=str(P.get('brand','mkt.onefest.vn'))[:100]
        for file in dest.rglob('*.html'):
            file.write_text(file.read_text(encoding='utf-8').replace('mkt.onefest.vn',html.escape(brand)),encoding='utf-8')
        if not P.get('sfx',True):
            index=dest/'index.html'
            import re
            index.write_text(re.sub(r'<!-- SFX-ONLY-BEGIN -->.*?<!-- SFX-ONLY-END -->','',index.read_text(encoding='utf-8'),flags=re.S),encoding='utf-8')
        (dest/'BRIEF.txt').write_text(P.get('brief',''),encoding='utf-8')
        # Export editable project for the agent; do not pretend brief is an automatic full rewrite.
        shutil.make_archive(str(OUT/'saas-project'),'zip',dest)
        files=[artifact('saas-project.zip')]
        if P.get('render'):
            node=NODE;cli=CLI
            env=hyperframes_env()
            subprocess.run([str(node),str(cli),'--cli-version','0.9.102','render','--quality','draft','-o',str(OUT/'result.mp4')],cwd=dest,env=env,check=True)
            files.append(artifact('result.mp4'))
        return {'files':files,'note':'Bản sao template SRT với tên miền thay thế. Brief được lưu để agent dựng nội dung mới.'}
    if kind=='land':
        return land()
    raise ValueError(kind)

def land():
    import cv2, numpy as np
    from PIL import Image,ImageDraw,ImageFilter,ImageFont
    cap=cv2.VideoCapture(P['video_path']);fps=cap.get(cv2.CAP_PROP_FPS);w=int(cap.get(3));h=int(cap.get(4))
    if not fps or not w:raise ValueError('Không đọc được video')
    points=np.array(P['points'],np.float32)*[w,h]
    if len(points)<3 or len(points)>30:raise ValueError('Cần 3–30 điểm ranh')
    duration=min(float(P.get('duration',10)),float(probe(P['video_path'])['format']['duration']))
    duration=max(.1,min(duration,120));frames=round(duration*fps)
    cmd=[str(FFMPEG),'-hide_banner','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT/'result.mp4')]
    encoder=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    prev=None;features=None;tracking=P.get('tracking',True);trace=[];fail=0
    fontpath=Path(os.environ.get('WINDIR',r'C:\Windows'))/'Fonts/arialbd.ttf'
    font=ImageFont.truetype(str(fontpath),max(18,round(w/45)))
    try:
        for i in range(frames):
            ok,frame=cap.read()
            if not ok:break
            gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
            if prev is not None and tracking:
                if features is None or len(features)<10:
                    mask=np.zeros((h,w),np.uint8);cv2.fillPoly(mask,[points.astype(np.int32)],255)
                    features=cv2.goodFeaturesToTrack(prev,maxCorners=200,qualityLevel=.01,minDistance=8,mask=mask)
                if features is not None and len(features)>=8:
                    nxt,status,_=cv2.calcOpticalFlowPyrLK(prev,gray,features,None)
                    good=status.ravel()==1;src=features[good];dst=nxt[good]
                    if len(src)>=8:
                        H,inliers=cv2.findHomography(src,dst,cv2.RANSAC,3)
                        if H is not None and int(inliers.sum())>=8:
                            new=cv2.perspectiveTransform(points.astype(np.float32).reshape(-1,1,2),H).reshape(-1,2)
                            if np.isfinite(new).all() and np.max(np.linalg.norm(new-points,axis=1))<w*.1:points=new
                            else:fail+=1
                        else:fail+=1
                        features=dst.reshape(-1,1,2)
                    else:features=None;fail+=1
                else:fail+=1
            prev=gray
            image=Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)).convert('RGBA')
            poly=[tuple(map(float,p)) for p in points];mask=Image.new('L',(w,h),120);ImageDraw.Draw(mask).polygon(poly,fill=0)
            dim=Image.new('RGBA',(w,h),(0,0,0,0));dim.putalpha(mask);image=Image.alpha_composite(image,dim)
            fill=Image.new('RGBA',(w,h));ImageDraw.Draw(fill).polygon(poly,fill=(255,180,20,24));image=Image.alpha_composite(image,fill)
            line=Image.new('RGBA',(w,h));draw=ImageDraw.Draw(line);path=poly+[poly[0]]
            lens=[math.dist(path[k],path[k+1]) for k in range(len(poly))];remaining=sum(lens)*min(1,(i/fps)/1.4);visible=[path[0]]
            for k,L in enumerate(lens):
                if remaining>=L:visible.append(path[k+1]);remaining-=L
                else:
                    u=remaining/max(.001,L);visible.append((path[k][0]+(path[k+1][0]-path[k][0])*u,path[k][1]+(path[k+1][1]-path[k][1])*u));break
            draw.line(visible,fill=(255,139,50,210),width=max(3,round(w/220)))
            image=Image.alpha_composite(image,line.filter(ImageFilter.GaussianBlur(max(3,w/150))))
            image=Image.alpha_composite(image,line)
            if P.get('label') and i/fps>1.2:
                center=points.mean(axis=0);d=ImageDraw.Draw(image);d.text(tuple(center),str(P['label'])[:80],font=font,fill='white',stroke_width=2,stroke_fill='#513414',anchor='mm')
            encoder.stdin.write(image.convert('RGB').tobytes())
            if i%max(1,round(fps))==0:trace.append({'time':i/fps,'points':points.tolist()});print(f'{i/fps:.1f}/{duration:.1f}s; tracking warnings: {fail}',flush=True)
        encoder.stdin.close();code=encoder.wait()
        if code:raise RuntimeError('FFmpeg render thất bại')
    finally:
        cap.release()
        if encoder.poll() is None:encoder.kill()
    write('tracking.json',{'keyframes':trace,'warnings':fail,'method':'LK features + RANSAC ground homography; review drift; polygon is supplied by user'})
    return {'files':[artifact('result.mp4'),artifact('tracking.json')],'tracking_warnings':fail,'probe':probe(OUT/'result.mp4')}

if __name__=='__main__':
    result=main();write('result.json',result);print('Completed',flush=True)
