import json,time,statistics
from pathlib import Path
import requests,soundfile as sf
root=Path('outputs/edit-agent-hub/public');meta=json.loads((root/'earshot-previews.json').read_text(encoding='utf-8'))
assert meta['ready']==922 and not meta['failed']
for sound,item in meta['sounds'].items():
    p=root/item['url'].lstrip('/')
    assert p.is_file() and sf.info(p).duration>0
assets=requests.get('http://127.0.0.1:4317/api/catalog').json()
previews=[a for a in assets if a['source']=='Earshot' and a['variant']=='preview']
assert len(previews)==922
times=[]
for a in previews[::max(1,len(previews)//20)]:
    start=time.perf_counter();r=requests.get('http://127.0.0.1:4317'+a['url'],headers={'Range':'bytes=0-8191'})
    times.append((time.perf_counter()-start)*1000)
    assert r.status_code==206 and r.content
    assert 'immutable' in r.headers.get('Cache-Control','')
result={'previewsReady':922,'sizeMiB':round(sum(x['bytes'] for x in meta['sounds'].values())/1024**2,2),'audioHeadersValidated':922,'rangeRequestsTested':len(times),'medianLocalResponseMs':round(statistics.median(times),2),'maxLocalResponseMs':round(max(times),2),'browserCache':'immutable 1 year','note':'HTTP response latency, not measured speaker output latency'}
Path('outputs/edit-agent-hub/INSTANT-DEMO-QA.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
