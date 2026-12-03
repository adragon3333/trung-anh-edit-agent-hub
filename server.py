"""Local Edit Agent Hub. Standard-library HTTP server, loopback only."""
import json, os, re, shutil, subprocess, sys, threading, time, uuid, zipfile, hashlib
from pathlib import Path
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs, unquote

import studio_api, studio_muse
from runtime_config import ROOT, BASE, THREADS, FFMPEG, FFPROBE, PYTHON, MODEL, DEMO, POSTER
DATA = ROOT / 'data'
DATA.mkdir(exist_ok=True)
PORT = int(os.environ.get('EDIT_HUB_PORT', '4317'))
STUDIO_HOST = os.environ.get('EDIT_HUB_STUDIO_HOST', 'studio.localhost').lower()
ASSETS = {}
JOBS = {}
LOCK = threading.RLock()
SLOTS = threading.Semaphore(2)

def save_json(path, value):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')
    tmp.replace(path)

def load_catalog():
    catalog = []
    manifest = THREADS / 'assets/library/resources-manifest.json'
    if manifest.exists():
        for i, a in enumerate(json.loads(manifest.read_text(encoding='utf-8-sig'))['assets']):
            if a['kind'] != 'sound_effect': continue
            path = THREADS / a['local']
            if not path.is_file(): continue
            ident = 'threads-' + str(i)
            ASSETS[ident] = path
            catalog.append({'id': ident, 'name': a.get('metadata', {}).get('name', path.stem),
                'source': 'Threads', 'variant': a.get('variant', 'preview'), 'url': '/media/' + ident,
                'origin': a.get('url'), 'bytes': path.stat().st_size})
    previews=ROOT/'public/earshot-previews.json'
    if previews.exists():
        for sound,info in json.loads(previews.read_text(encoding='utf-8'))['sounds'].items():
            p=ROOT/'public'/info['url'].lstrip('/')
            if not p.is_file():continue
            ident='earshot-preview-'+hashlib.sha256(sound.encode()).hexdigest()[:20]
            ASSETS[ident]=p
            catalog.append({'id':ident,'name':sound,'sound':sound,'source':'Earshot','variant':'preview','url':'/media/'+ident,'duration':info['duration'],'cut':info.get('cut',False),'origin':info['origin']})
    for p in DATA.glob('*/result.wav'):
        ident = 'generated-' + p.parent.name
        ASSETS[ident] = p
        meta = json.loads((p.parent/'job.json').read_text(encoding='utf-8'))
        catalog.append({'id': ident, 'name': meta['payload'].get('sound') or meta['payload'].get('want', p.name), 'sound':meta['payload'].get('sound'), 'source':'Earshot', 'variant':'generated', 'url':'/media/'+ident})
    return catalog

CATALOG = load_catalog()
for p in DATA.glob('*/job.json'):
    j = json.loads(p.read_text(encoding='utf-8'))
    if j['status'] in ('queued','running'): j['status']='interrupted'; j['error']='Server đã dừng. Có thể chạy lại tác vụ.'
    JOBS[j['id']] = j
ASSETS['saas-demo'] = DEMO
ASSETS['poster'] = POSTER

def resolve_file(ident):
    p = ASSETS.get(ident)
    if p and p.exists(): return p
    # Only registered uploads/outputs, never arbitrary paths from the browser.
    if re.fullmatch(r'[a-f0-9]{12}/[\w.\-]+', ident):
        p = DATA / ident
        if p.is_file(): return p
    raise ValueError('Không tìm thấy file. Hãy tải tệp lên trước.')

def probe(path):
    r = subprocess.run([str(FFPROBE), '-v','error','-show_format','-show_streams','-of','json',str(path)], capture_output=True, text=True)
    if r.returncode: raise ValueError('Không đọc được media: ' + r.stderr[-500:])
    return json.loads(r.stdout)

def execute(job):
    with SLOTS:
        if job['status']=='cancelled': return
        execute_worker(job)

def execute_worker(job):
    folder = DATA/job['id']
    with LOCK:
        job['status']='running'; save_json(folder/'job.json', job)
    env=os.environ.copy(); env['PATH']=str(FFMPEG.parent)+os.pathsep+env.get('PATH','')
    env['PYTHONUTF8']='1'; env['NUMBA_CACHE_DIR']=str(DATA/'numba-cache')
    try:
        with (folder/'log.txt').open('w', encoding='utf-8') as log:
            p=subprocess.Popen([str(PYTHON),str(ROOT/'worker.py'),str(folder/'job.json')], cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
            with LOCK: job['_process']=p
            code=p.wait()
        with LOCK:
            if job['status']=='cancelled': return
            job.pop('_process',None)
            if code: raise RuntimeError((folder/'log.txt').read_text(encoding='utf-8', errors='replace')[-2200:])
            result=json.loads((folder/'result.json').read_text(encoding='utf-8'))
            job['status']='done'; job['result']=result
            if job['type']=='earshot':
                ident='generated-'+job['id']; ASSETS[ident]=folder/'result.wav'
                CATALOG.append({'id':ident,'name':job['payload'].get('sound') or job['payload'].get('want','Earshot'),'sound':job['payload'].get('sound'),'source':'Earshot','variant':'generated','url':'/media/'+ident})
    except Exception as e:
        with LOCK: job.pop('_process',None); job['status']='failed'; job['error']=str(e)
    finally:
        with LOCK: save_json(folder/'job.json',{k:v for k,v in job.items() if not k.startswith('_')})

def create_job(kind, payload):
    if kind not in ('earshot','subtitles','translate','export','burn','mix','land','saas','hyperframes'): raise ValueError('Tác vụ không hỗ trợ')
    payload={k:v for k,v in payload.items() if not k.endswith('_path')}
    if kind=='earshot' and payload.get('sound'):
        designs=json.loads((ROOT/'public/earshot-catalog.json').read_text(encoding='utf-8'))
        if payload['sound'] not in {d['id'] for d in designs}:raise ValueError('ID thiết kế Earshot không tồn tại')
    for key in ('file','video','voice','bgm','transcript'):
        if payload.get(key): payload[key+'_path']=str(resolve_file(payload[key]))
    cues=payload.get('cues',[])
    if len(cues)>200: raise ValueError('Tối đa 200 cue cho một bản mix')
    for cue in cues: cue['path']=str(resolve_file(cue['asset']))
    with LOCK:
        if kind=='hyperframes' and payload.get('project') and any(j['type']=='hyperframes' and j['payload'].get('project')==payload['project'] and j['status'] in ('queued','running') for j in JOBS.values()):
            raise ValueError('Project này đang có tác vụ HyperFrames. Hãy đợi tác vụ hiện tại xong.')
        ident=uuid.uuid4().hex[:12]; folder=DATA/ident; folder.mkdir()
        job={'id':ident,'type':kind,'payload':payload,'status':'queued','created':time.time()}
        if kind=='earshot':job['sound']=payload.get('sound')
        save_json(folder/'job.json',job)
        JOBS[ident]=job
    threading.Thread(target=execute,args=(job,),daemon=True).start()
    return job

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args): pass
    def json(self,value,status=200,headers=()):
        body=json.dumps(value,ensure_ascii=False,default=str).encode()
        self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(body)))
        for k,v in headers:self.send_header(k,v)
        self.end_headers();self.wfile.write(body)
    def studio_token(self):
        return studio_api.token_from_cookie(self.headers.get('Cookie'))
    def studio_get(self,path):
        token=self.studio_token()
        if path=='/api/studio/auth':return self.json({'configured':studio_api.configured(),'loggedIn':studio_api.valid(token)})
        if not studio_api.valid(token):return self.json({'error':'Cần đăng nhập Studio','auth':True},401)
        if path=='/api/studio/projects':return self.json(studio_api.list_projects())
        if path=='/api/studio/muse':return self.json(studio_muse.list_accounts())
        m=re.fullmatch(r'/api/studio/projects/([a-f0-9]{12})',path)
        if m:return self.json(studio_api.get_project(m[1]))
        m=re.fullmatch(r'/api/studio/projects/([a-f0-9]{12})/log',path)
        if m:return self.json({'log':studio_api.run_log(m[1]),'state':studio_api.read_state(m[1])})
        m=re.fullmatch(r'/api/studio/projects/([a-f0-9]{12})/file/(.+)',path)
        if m:
            try:return self.send_file(studio_api.project_file(m[1],m[2]),download='download' in parse_qs(urlparse(self.path).query,keep_blank_values=True))
            except FileNotFoundError as e:return self.json({'error':str(e)},404)
        return self.json({'error':'Không tìm thấy API'},404)
    def studio_post(self,path,body):
        token=self.studio_token()
        try:
            if path=='/api/studio/setup':
                t=studio_api.setup(body.get('password'));return self.json({'ok':True},headers=[('Set-Cookie',studio_api.cookie_header(t))])
            if path=='/api/studio/login':
                t=studio_api.login(body.get('password'));return self.json({'ok':True},headers=[('Set-Cookie',studio_api.cookie_header(t))])
            if path=='/api/studio/logout':
                studio_api.logout(token);return self.json({'ok':True},headers=[('Set-Cookie',studio_api.cookie_header('',clear=True))])
            if not studio_api.valid(token):return self.json({'error':'Cần đăng nhập Studio','auth':True},401)
            if path=='/api/studio/password':
                studio_api.change_password(token,body.get('old'),body.get('new'));return self.json({'ok':True})
            if path=='/api/studio/projects':return self.json(studio_api.create_project(body),201)
            if path=='/api/studio/muse/config':return self.json(studio_muse.save_config(body))
            if path=='/api/studio/muse/accounts':return self.json(studio_muse.add_account(body),201)
            m=re.fullmatch(r'/api/studio/muse/accounts/([a-f0-9]{8})(?:/(open|close|check|delete))?',path)
            if m and m[2]=='open':return self.json(studio_muse.open_login(m[1]))
            if m and m[2]=='close':return self.json(studio_muse.close_window(m[1]))
            if m and m[2]=='check':return self.json(studio_muse.check_account(m[1]))
            if m and m[2]=='delete':return self.json(studio_muse.delete_account(m[1]))
            if m:return self.json(studio_muse.update_account(m[1],body))
            m=re.fullmatch(r'/api/studio/projects/([a-f0-9]{12})/muse',path)
            if m:
                if body.get('cancel'):return self.json({'muse_wait':studio_api.muse_unwait(m[1],body.get('scene',0))})
                studio_api.muse_wait(m[1],body.get('scene',0))
                return self.json(studio_muse.open_login(str(body.get('account') or ''),project=m[1]))
            m=re.fullmatch(r'/api/studio/projects/([a-f0-9]{12})(?:/(delete|run|cancel|product|script|remove))?',path)
            if m and m[2]=='delete':studio_api.cancel_run(m[1]);studio_api.trash_project(m[1]);return self.json({'ok':True})
            if m and m[2]=='run':return self.json({'steps':studio_api.start_run(m[1],body.get('steps') or [])})
            if m and m[2]=='cancel':studio_api.cancel_run(m[1]);return self.json({'ok':True})
            if m and m[2]=='product':return self.json(studio_api.save_product(m[1],body))
            if m and m[2]=='script':return self.json(studio_api.save_script(m[1],body))
            if m and m[2]=='remove':studio_api.remove_upload(m[1],body.get('kind'),body.get('index'));return self.json({'ok':True})
            if m:return self.json(studio_api.update_project(m[1],body))
            return self.json({'error':'Không tìm thấy API'},404)
        except studio_api.AuthError as e:return self.json({'error':str(e)},401)
        except FileNotFoundError as e:return self.json({'error':str(e)},404)
    def safe(self):
        origin=self.headers.get('Origin')
        return not origin or origin in (f'http://localhost:{PORT}',f'http://127.0.0.1:{PORT}',f'http://{STUDIO_HOST}:{PORT}')
    def is_studio(self):
        # Studio app lives on its own origin (subdomain), separate from the client-facing site.
        return self.headers.get('Host','').split(':')[0].lower()==STUDIO_HOST
    def studio_static(self,path):
        if path.startswith('/static/'):
            p=(ROOT/'public/studio'/path[8:]).resolve()
            if not p.is_relative_to(ROOT/'public/studio'):raise ValueError('Đường dẫn không hợp lệ')
            return self.send_file(p)
        if path.startswith('/assets/'):
            p=(ROOT/'public'/path.lstrip('/')).resolve()
            if not p.is_relative_to(ROOT/'public/assets'):raise ValueError('Đường dẫn không hợp lệ')
            return self.send_file(p)
        return self.send_file(ROOT/'public/studio/index.html')
    def do_GET(self):
        path=unquote(urlparse(self.path).path)
        try:
            studio=self.is_studio()
            if path.startswith('/api/studio/'):
                if not studio:return self.json({'error':'Studio chỉ mở tại http://'+STUDIO_HOST+':'+str(PORT)},404)
                return self.studio_get(path)
            if studio and not path.startswith(('/api/','/media/','/files/')):return self.studio_static(path)
            if path.startswith('/studio/'):raise ValueError('Không tìm thấy trang')
            if path.rstrip('/') in ('/studio','/skills/saas','/skills/land','/sounds/threads','/sounds/earshot','/tools/subtitles','/tools/mixer','/tools/hyperframes'):
                return self.send_file(ROOT/'public/index.html')
            if path=='/api/hyperframes':
                from hyperframes_runtime import status,projects
                return self.json({'runtime':status(),'projects':projects()})
            if path=='/api/catalog': return self.json(CATALOG)
            if path=='/api/jobs':
                with LOCK: return self.json([{k:v for k,v in j.items() if k not in ('payload','_process')} for j in sorted(JOBS.values(),key=lambda j:j['created'],reverse=True)])
            if path=='/api/status': return self.json({'threads':sum(x['source']=='Threads' for x in CATALOG),'earshot':PYTHON.exists(),'ffmpeg':FFMPEG.exists(),'whisper':MODEL.exists(),'groups':6})
            if path.startswith('/api/log/'):
                ident=path.split('/')[-1]
                if not re.fullmatch('[a-f0-9]{12}',ident):raise ValueError('ID không hợp lệ')
                p=DATA/ident/'log.txt'
                return self.json({'log':p.read_text(encoding='utf-8',errors='replace')[-8000:] if p.exists() else ''})
            if path.startswith('/media/'): return self.send_file(resolve_file(path[7:]))
            if path.startswith('/files/'):
                return self.send_file(resolve_file(path[7:]),download='download' in parse_qs(urlparse(self.path).query,keep_blank_values=True))
            if path.startswith('/skill/'):
                name=path.split('/')[-1]
                if name not in ('earshot','editvelobds'): raise ValueError('Skill không tồn tại')
                return self.send_file(ROOT/'skills'/name/'SKILL.md')
            p=(ROOT/'public'/('index.html' if path=='/' else path.lstrip('/'))).resolve()
            if not p.is_relative_to(ROOT/'public'): raise ValueError('Đường dẫn không hợp lệ')
            return self.send_file(p)
        except (ValueError,FileNotFoundError) as e: self.json({'error':str(e)},404)
        except (ConnectionResetError,ConnectionAbortedError,BrokenPipeError): pass
    def send_file(self,p,download=False):
        import mimetypes
        size=p.stat().st_size; start=0;end=size-1
        r=self.headers.get('Range','')
        if r:
            match=re.fullmatch(r'bytes=(\d+)-(\d*)',r)
            if not match: self.send_error(416);return
            start=int(match[1]);end=min(int(match[2]) if match[2] else end,end)
            if start>end: self.send_error(416);return
        self.send_response(206 if r else 200)
        self.send_header('Content-Type',mimetypes.guess_type(p.name)[0] or 'application/octet-stream')
        self.send_header('Accept-Ranges','bytes');self.send_header('Content-Length',str(end-start+1))
        if 'earshot-previews' in p.parts:
            self.send_header('Cache-Control','public, max-age=31536000, immutable')
        if r:self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
        if download:self.send_header('Content-Disposition','attachment; filename="'+p.name+'"')
        self.end_headers()
        with p.open('rb') as f:
            f.seek(start);remain=end-start+1
            while remain:
                b=f.read(min(remain,1024*256))
                if not b:break
                self.wfile.write(b);remain-=len(b)
    def do_POST(self):
        if not self.safe():return self.json({'error':'Origin không hợp lệ'},403)
        try:
            length=int(self.headers.get('Content-Length',0))
            if length>2*1024**3:raise ValueError('File tối đa 2 GB')
            path=urlparse(self.path).path
            m=re.fullmatch(r'/api/studio/projects/([a-f0-9]{12})/upload',path)
            if m:
                if not self.is_studio() or self.headers.get('Origin') not in (None,f'http://{STUDIO_HOST}:{PORT}'):return self.json({'error':'Origin không hợp lệ'},403)
                if not studio_api.valid(self.studio_token()):return self.json({'error':'Cần đăng nhập Studio','auth':True},401)
                q=parse_qs(urlparse(self.path).query)
                return self.json(studio_api.save_upload(m[1],q.get('kind',[''])[0],q.get('i',['0'])[0],unquote(self.headers.get('X-Filename','')),length,self.rfile))
            if path=='/api/upload':
                ident=uuid.uuid4().hex[:12];folder=DATA/ident;folder.mkdir()
                name=re.sub(r'[^\w.\-]','_',unquote(self.headers.get('X-Filename','input.mp4')))
                p=folder/name
                with p.open('wb') as f:
                    remaining=length
                    while remaining:
                        b=self.rfile.read(min(1024*1024,remaining))
                        if not b: raise ValueError('Upload bị ngắt')
                        f.write(b);remaining-=len(b)
                return self.json({'id':ident+'/'+name,'name':name,'url':'/files/'+ident+'/'+name,'probe':probe(p) if p.suffix.lower() not in ('.json','.srt','.vtt','.ass','.zip') else {}})
            if length>2*1024*1024:raise ValueError('JSON quá lớn')
            body=json.loads(self.rfile.read(length) or b'{}')
            if path.startswith('/api/studio/'):
                if not self.is_studio():return self.json({'error':'Studio chỉ mở tại http://'+STUDIO_HOST+':'+str(PORT)},404)
                if self.headers.get('Origin') not in (None,f'http://{STUDIO_HOST}:{PORT}'):return self.json({'error':'Origin không hợp lệ'},403)
                return self.studio_post(path,body)
            if path=='/api/jobs':
                job=create_job(body['type'],body.get('payload',{}));return self.json({'id':job['id']},201)
            if path=='/api/cancel':
                with LOCK:
                    job=JOBS[body['id']]
                    if job['status'] in ('queued','running'):
                        job['status']='cancelled'; p=job.pop('_process',None)
                        if p: subprocess.run(['taskkill','/PID',str(p.pid),'/T','/F'],capture_output=True)
                        save_json(DATA/job['id']/'job.json',job)
                return self.json({'ok':True})
            if path=='/api/transcript':
                p=resolve_file(body['id'])
                if p.name!='transcript.json': raise ValueError('Không phải transcript')
                if len(body['segments'])>20000: raise ValueError('Quá nhiều đoạn')
                value=json.loads(p.read_text(encoding='utf-8'));value['segments']=body['segments'];save_json(p,value)
                return self.json({'ok':True})
            self.json({'error':'Không tìm thấy API'},404)
        except Exception as e:self.json({'error':str(e)},400)

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    print(f'Trung Anh Học AI Studio: http://localhost:{PORT}',flush=True)
    ThreadingHTTPServer(('127.0.0.1',PORT),Handler).serve_forever()
