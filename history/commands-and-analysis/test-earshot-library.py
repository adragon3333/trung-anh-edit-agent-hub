import requests,json,time
from pathlib import Path
base='http://127.0.0.1:4317'
rows=requests.get(base+'/earshot-catalog.json').json()
assert len(rows)==922 and len({x['id'] for x in rows})==922
ids=['success/rise','tick/wood','pad/warm','kick/soft']
jobs=[]
for sound in ids:
    r=requests.post(base+'/api/jobs',json={'type':'earshot','payload':{'sound':sound,'want':sound,'seed':0}})
    r.raise_for_status();jobs.append(r.json()['id'])
done={}
for i in range(120):
    for j in requests.get(base+'/api/jobs').json():
        if j['id'] in jobs and j['status'] in ('done','failed'):done[j['id']]=j
    if len(done)==len(jobs):break
    time.sleep(1)
for j in done.values():
    print(j['sound'],j['status'],j.get('error',''),flush=True)
    assert j['status']=='done'
    assert j['result']['probe']['streams'][0]['codec_type']=='audio'
assert len(done)==4
assets=requests.get(base+'/api/catalog').json()
for sound in ids:
    a=next(a for a in assets if a.get('sound')==sound)
    assert a['source']=='Earshot'
    r=requests.get(base+a['url'],headers={'Range':'bytes=0-43'})
    assert r.status_code==206 and r.content[:4]==b'RIFF'
bad=requests.post(base+'/api/jobs',json={'type':'earshot','payload':{'sound':'does/not-exist'}})
assert bad.status_code==400
report={'catalog':len(rows),'domains':{d:sum(d in x['domains'] for x in rows) for d in ['ui','motion','game','ambience','music']},'generated_ids':ids,'job_ids':jobs,'exact_id_generation':'passed','wav_range_and_source_separation':'passed','invalid_id':'rejected'}
Path('outputs/edit-agent-hub/EARSHOT-LIBRARY-QA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('Earshot library integration passed',flush=True)
