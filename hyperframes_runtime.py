"""Real local HyperFrames CLI adapter. Never opens native browser windows."""
import json,os,re,shutil,socket,subprocess,time,uuid,zipfile
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

from runtime_config import ROOT, BASE, NODE, CLI, SRT_SOURCE, hyperframes_env
HOME=ROOT/'data/hyperframes/projects';HOME.mkdir(parents=True,exist_ok=True)
VERSION='0.9.102'

def env():
    return hyperframes_env()

def command(args,cwd,report=None,check=True):
    print('HyperFrames:',*map(str,args),flush=True)
    r=subprocess.run([str(NODE),str(CLI),'--cli-version',VERSION,*map(str,args)],cwd=cwd,env=env(),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding='utf-8',errors='replace',creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    print(r.stdout,flush=True)
    if report:
        text=r.stdout
        if Path(report).suffix=='.json':
            value=None
            decoder=json.JSONDecoder()
            for match in re.finditer(r'[\{\[]',text):
                try:
                    candidate,_=decoder.raw_decode(text[match.start():])
                    if isinstance(candidate,(dict,list)):value=candidate;break
                except ValueError:pass
            text=json.dumps(value if value is not None else {'exitCode':r.returncode,'output':text},ensure_ascii=False,indent=2)
        Path(report).write_text(text,encoding='utf-8')
    if check and r.returncode:raise RuntimeError('HyperFrames thất bại:\n'+r.stdout[-3000:])
    return r

def write_meta(folder,meta):
    p=folder/'hub-project.json';temp=p.with_suffix('.tmp');temp.write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8');temp.replace(p)

def get_project(ident):
    if not re.fullmatch('[a-f0-9]{12}',ident or ''):raise ValueError('ID project không hợp lệ')
    folder=HOME/ident
    meta=json.loads((folder/'hub-project.json').read_text(encoding='utf-8'))
    composition=(folder/meta.get('root','.')).resolve()
    if not composition.is_relative_to(folder.resolve()) or not (composition/'index.html').is_file():raise ValueError('Thiếu index.html hợp lệ')
    return folder,composition,meta

def projects():
    values=[]
    for p in HOME.glob('*/hub-project.json'):
        meta=json.loads(p.read_text(encoding='utf-8'));meta['path']=str((p.parent/meta.get('root','.')).resolve());meta['previewRunning']=False
        if meta.get('port'):
            try:
                with socket.create_connection(('127.0.0.1',meta['port']),timeout=.1):meta['previewRunning']=True
            except OSError:pass
        values.append(meta)
    return sorted(values,key=lambda x:x['created'],reverse=True)

def status():
    return {'version':VERSION,'cli':CLI.exists(),'node':NODE.exists(),'repository':'https://github.com/heygen-com/hyperframes','license':'Apache-2.0','repoPath':str(ROOT/'vendor/hyperframes-source.json'),'projectRoot':str(HOME),'blocks':210,'components':238,'templates':9}

def run_task(payload,out):
    action=payload.get('action');files=[];project=None
    def artifact(name):return {'name':name,'url':f'/files/{out.name}/{name}','id':f'{out.name}/{name}'}
    if action=='create':
        ident=uuid.uuid4().hex[:12];folder=HOME/ident;template=payload.get('template','blank')
        allowed={'blank','warm-grain','play-mode','swiss-grid','vignelli','decision-tree','kinetic-type','product-promo','nyt-graph','srt'}
        if template not in allowed:raise ValueError('Template không hỗ trợ')
        if template=='srt':shutil.copytree(SRT_SOURCE,folder,ignore=shutil.ignore_patterns('.hyperframes','*check*.json'))
        else:
            resolution=payload.get('resolution','landscape')
            if resolution not in ('landscape','portrait','square'):raise ValueError('Tỷ lệ không hợp lệ')
            args=['init',ident,'--skip-skills','--non-interactive','--resolution',resolution,'--skill=hyperframes']
            if template!='blank':args+=['--example',template]
            command(args,HOME,out/'init.log')
        meta={'id':ident,'name':str(payload.get('name') or template)[:120],'template':template,'created':time.time(),'root':'.','brief':str(payload.get('brief',''))[:20000]}
        write_meta(folder,meta);(folder/'BRIEF.txt').write_text(meta['brief'],encoding='utf-8')
        project=meta
    elif action=='import':
        ident=uuid.uuid4().hex[:12];folder=HOME/ident;target=folder/'source';target.mkdir(parents=True)
        with zipfile.ZipFile(payload['file_path']) as archive:
            entries=archive.infolist()
            if len(entries)>5000 or sum(e.file_size for e in entries)>1024**3:raise ValueError('ZIP quá lớn')
            for entry in entries:
                p=(target/entry.filename).resolve()
                if not p.is_relative_to(target.resolve()) or (entry.external_attr>>16)&0o170000==0o120000:raise ValueError('ZIP có đường dẫn không hợp lệ')
                if entry.is_dir():p.mkdir(parents=True,exist_ok=True)
                else:
                    p.parent.mkdir(parents=True,exist_ok=True)
                    with archive.open(entry) as source,p.open('wb') as dest:shutil.copyfileobj(source,dest)
        indexes=sorted(target.rglob('index.html'),key=lambda x:len(x.parts))
        if not indexes or len(indexes)>1 and len(indexes[0].parts)==len(indexes[1].parts):raise ValueError('ZIP cần một index.html gốc rõ ràng')
        meta={'id':ident,'name':str(payload.get('name') or 'Project nhập')[:120],'template':'import','created':time.time(),'root':str(indexes[0].parent.relative_to(folder))}
        write_meta(folder,meta);project=meta
    else:
        folder,cwd,meta=get_project(payload.get('project'))
        if action=='preview':
            port=meta.get('port')
            if not port:
                with socket.socket() as sock:sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
            r=command(['preview','--background','--no-open','--port',port,'--json'],cwd,out/'preview.log')
            url=f'http://127.0.0.1:{port}'
            # Verify actual readiness; do not offer a dead Studio URL.
            with urlopen(url,timeout=15) as response:
                if response.status!=200:raise ValueError('Preview chưa sẵn sàng')
            meta.update(port=port,previewUrl=url+'/#project/'+quote(cwd.name,safe=''))
            write_meta(folder,meta);project=meta;files.append(artifact('preview.log'))
        elif action=='stop':
            command(['preview','--stop','--json'],cwd,out/'stop.log');meta.pop('previewUrl',None);meta.pop('port',None);write_meta(folder,meta);project=meta
        elif action=='check':
            command(['check','--json'],cwd,out/'check.json');files.append(artifact('check.json'));project=meta
        elif action=='render':
            quality=payload.get('quality','draft')
            if quality not in ('draft','looks','delivery'):raise ValueError('Chất lượng không hợp lệ')
            command(['check','--json'],cwd,out/'check.json')
            command(['render','--quality',quality,'-o',out/'result.mp4'],cwd,out/'render.log')
            from server import probe
            metadata=probe(out/'result.mp4');(out/'probe.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2),encoding='utf-8')
            files+=[artifact('result.mp4'),artifact('check.json'),artifact('probe.json')];project=meta
        elif action=='export':
            shutil.make_archive(str(out/'hyperframes-project'),'zip',cwd);files.append(artifact('hyperframes-project.zip'));project=meta
        elif action=='add':
            items=json.loads((ROOT/'public/hyperframes-catalog.json').read_text(encoding='utf-8'))['items']
            name=payload.get('item')
            if name not in {x['name'] for x in items}:raise ValueError('Component không có trong catalog')
            command(['add',name,'--json'],cwd,out/'add.json');files.append(artifact('add.json'));project=meta
        else:raise ValueError('Thao tác HyperFrames không hỗ trợ')
    return {'files':files,'project':project,'note':'Project HyperFrames đã cập nhật; preview không tự mở cửa sổ trình duyệt.'}
