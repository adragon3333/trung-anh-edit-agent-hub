"""Integration smoke check against the running localhost server; keeps reviewable outputs."""
import json, time, subprocess, wave
from pathlib import Path
import requests
from server import BASE, ROOT, FFMPEG, FFPROBE, PORT

URL=f'http://127.0.0.1:{PORT}'
QA=ROOT/'data/qa';QA.mkdir(exist_ok=True)
report={}
def req(path,payload=None):
    r=requests.post(URL+path,json=payload) if payload else requests.get(URL+path)
    r.raise_for_status();return r.json()
def upload(path):
    with Path(path).open('rb') as f:r=requests.post(URL+'/api/upload',headers={'X-Filename':Path(path).name},data=f)
    r.raise_for_status();return r.json()['id']
def job(kind,payload):return req('/api/jobs',{'type':kind,'payload':payload})['id']
def wait(ident):
    for _ in range(600):
        v=next(j for j in req('/api/jobs') if j['id']==ident)
        if v['status'] in ('done','failed','cancelled'):
            report[ident]=v
            print(ident,v['type'],v['status'],flush=True)
            if v['status']!='done':print(v.get('error'),flush=True)
            assert v['status']=='done'
            return v
        time.sleep(1)
    raise TimeoutError(ident)
def ff(*args):subprocess.run([str(FFMPEG),'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)

status=req('/api/status');assert status['threads']==134;report['status']=status
catalog=req('/api/catalog');a=next(a for a in catalog if a['source']=='Threads')
r=requests.get(URL+a['url'],headers={'Range':'bytes=0-99'});assert r.status_code==206 and len(r.content)==100
ff('-f','lavfi','-i','testsrc2=s=640x360:r=24:d=3','-c:v','libx264','-pix_fmt','yuv420p',QA/'video.mp4')
video=upload(QA/'video.mp4')
ear=wait(job('earshot',{'want':'a crisp mouse click','duration':.05,'seed':4}))
gen='generated-'+ear['id']
mix=job('mix',{'video':video,'keep_original':False,'cues':[{'asset':gen,'ms':500,'db':-4},{'asset':a['id'],'ms':1500,'db':-6}]})
land=job('land',{'video':video,'points':[[.15,.2],[.75,.25],[.8,.8],[.2,.75]],'label':'MINH HỌA','duration':2,'tracking':True})
ff('-i',ROOT/'projects/demo/voice-reference.mp3','-t','4','-ar','16000',QA/'voice.wav')
voice=upload(QA/'voice.wav')
sub=job('subtitles',{'file':voice,'language':'vi'})
for ident in [mix,land]:wait(ident)
subresult=wait(sub)
trans=req('/files/'+sub+'/transcript.json');assert trans['segments'] and trans['segments'][0]['words']
burn=job('burn',{'video':video,'transcript':sub+'/transcript.json'})
wait(burn)
# Translation smoke test with non-private synthetic text, rather than user transcript.
(QA/'test.json').write_text(json.dumps({'segments':[{'start':0,'end':2,'text':'Xin chào các bạn.'}]}),encoding='utf-8')
translation=job('translate',{'transcript':upload(QA/'test.json'),'target':'en'})
wait(translation)
for ident in [mix,land,burn]:
    file=ROOT/'data'/ident/'result.mp4'
    ff('-i',file,'-f','null','-')
    if ident==mix:
        meta=json.loads(subprocess.check_output([str(FFPROBE),'-v','error','-show_streams','-of','json',str(file)]))
        assert {s['codec_type'] for s in meta['streams']}=={'video','audio'}
        assert abs(float(meta['streams'][0]['duration'])-float(meta['streams'][1]['duration']))<.1
        ff('-i',file,'-vn','-c:a','pcm_s16le',QA/'mix.wav')
        import numpy as np
        with wave.open(str(QA/'mix.wav')) as f: samples=np.frombuffer(f.readframes(f.getnframes()),dtype=np.int16)
        assert np.max(np.abs(samples.astype(float)))>100
        report['mix_peak_dbfs']=float(20*np.log10(np.max(np.abs(samples.astype(float)))/32768))
        assert report['mix_peak_dbfs']<0
(ROOT/'QA-REPORT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('All integration checks passed',flush=True)
