"""Mirror the official 922 small demo MP3s for instant local preview playback."""
import concurrent.futures,hashlib,json,threading,time
from pathlib import Path
from urllib.parse import quote
import requests,soundfile as sf,re

ROOT=Path('outputs/edit-agent-hub/public').resolve()
DEST=ROOT/'assets/earshot-previews';DEST.mkdir(parents=True,exist_ok=True)
source=json.loads(Path('work/earshot-site-sounds.json').read_text(encoding='utf-8'))
assert {x[0] for x in source['sounds']}=={x['id'] for x in json.loads((ROOT/'earshot-catalog.json').read_text(encoding='utf-8'))}
local=threading.local();results={};failures=[];started=time.time()
def download(row):
    ident=row[0]
    if not re.fullmatch(r'[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)+',ident):raise ValueError('Invalid ID: '+ident)
    path=DEST/(ident+'.mp3')
    path.parent.mkdir(parents=True,exist_ok=True)
    url='https://leonxlnx.github.io/earshot-site/sounds/'+quote(ident,safe='/')+'.mp3'
    if not getattr(local,'session',None):local.session=requests.Session()
    last=None
    for attempt in range(3):
        try:
            if not path.exists():
                response=local.session.get(url,timeout=30);response.raise_for_status()
                if len(response.content)<128 or 'audio' not in response.headers.get('Content-Type',''):raise ValueError('Not audio')
                temp=path.with_suffix('.part');temp.write_bytes(response.content)
                sf.info(temp);temp.replace(path)
            info=sf.info(path)
            if info.duration<=0:raise ValueError('Empty preview')
            return ident,{'url':'/assets/earshot-previews/'+ident+'.mp3','duration':round(info.duration,4),'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'origin':url,'peaks':row[5],'cut':bool(row[6]&4),'group':source['groups'][row[1]]['key']}
        except Exception as e:last=e;time.sleep(.4*(attempt+1))
    raise RuntimeError(ident+': '+str(last))
def save():
    result={'source':'https://leonxlnx.github.io/earshot-site/','earshot':source['earshot'],'how':source['how'],'total':922,'ready':len(results),'sounds':results,'failed':failures,'elapsed_s':round(time.time()-started,2)}
    tmp=ROOT/'earshot-previews.tmp';tmp.write_text(json.dumps(result,ensure_ascii=False),encoding='utf-8');tmp.replace(ROOT/'earshot-previews.json')
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    futures={pool.submit(download,row):row[0] for row in source['sounds']}
    for future in concurrent.futures.as_completed(futures):
        try:ident,value=future.result();results[ident]=value
        except Exception as e:failures.append(futures[future]+': '+str(e))
        count=len(results)+len(failures)
        if count%40==0 or count==922:
            save();print(f'{count}/922 checked; {len(results)} ready; {len(failures)} errors',flush=True)
save()
assert len(results)==922,failures
print(f'Completed: {sum(x["bytes"] for x in results.values())/1024**2:.2f} MiB; {time.time()-started:.1f}s',flush=True)
