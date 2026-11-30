import requests,json,time,zipfile,subprocess
from pathlib import Path
base='http://127.0.0.1:4317';records=[]
def job(payload):
    r=requests.post(base+'/api/jobs',json={'type':'hyperframes','payload':payload});r.raise_for_status();ident=r.json()['id']
    for _ in range(420):
        jobs=requests.get(base+'/api/jobs').json();j=next(x for x in jobs if x['id']==ident)
        if j['status'] in ('done','failed','cancelled'):
            print(payload['action'],j['status'],ident,flush=True);records.append(j)
            if j['status']!='done':print(j.get('error'),flush=True)
            assert j['status']=='done';return j
        time.sleep(1)
    raise TimeoutError(ident)
info=requests.get(base+'/api/hyperframes').json();assert info['runtime']['version']=='0.9.102'
cat=requests.get(base+'/hyperframes-catalog.json').json();assert len(cat['templates'])==9 and len(cat['items'])==448
created=job({'action':'create','name':'Trung Anh — HyperFrames QA','template':'blank','brief':'Runtime integration smoke test','resolution':'landscape'})
ident=created['result']['project']['id'];print('PROJECT',ident,flush=True)
preview=job({'action':'preview','project':ident});url=preview['result']['project']['previewUrl'];assert '#project/' in url
r=requests.get(url.split('#')[0]);assert r.status_code==200
check=job({'action':'check','project':ident})
render=job({'action':'render','project':ident,'quality':'draft'})
renderfolder=Path('outputs/edit-agent-hub/data')/render['id']
metadata=json.loads((renderfolder/'probe.json').read_text(encoding='utf-8'));assert any(x['codec_type']=='video' for x in metadata['streams'])
subprocess.run([r'C:\vonia\bin\ffmpeg.exe','-v','error','-i',str(renderfolder/'result.mp4'),'-f','null','-'],check=True)
export=job({'action':'export','project':ident});source=Path('outputs/edit-agent-hub/data')/export['id']/'hyperframes-project.zip'
with zipfile.ZipFile(source) as z:assert 'index.html' in z.namelist()
with source.open('rb') as f:r=requests.post(base+'/api/upload',headers={'X-Filename':'hyperframes-project.zip'},data=f)
r.raise_for_status();imported=job({'action':'import','file':r.json()['id'],'name':'QA Imported HyperFrames'})
added=job({'action':'add','project':imported['result']['project']['id'],'item':'agent-cursor'})
assert requests.get(base+'/tools/hyperframes').status_code==200
Path('outputs/edit-agent-hub/HYPERFRAMES-QA.json').write_text(json.dumps({'runtime':info['runtime'],'templates':len(cat['templates']),'items':len(cat['items']),'studioUrl':url,'project':ident,'importedProject':imported['result']['project']['id'],'renderDuration':metadata['format']['duration'],'fullDecode':'passed','jobs':records},ensure_ascii=False,indent=2),encoding='utf-8')
print('HyperFrames integration passed',flush=True)
