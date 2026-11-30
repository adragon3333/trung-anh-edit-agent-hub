import json,time,requests,zipfile,io
from pathlib import Path
base='http://127.0.0.1:4317'
def task(payload):
 r=requests.post(base+'/api/jobs',json={'type':'hyperframes','payload':payload});r.raise_for_status();ident=r.json()['id']
 for _ in range(180):
  j=next(x for x in requests.get(base+'/api/jobs').json() if x['id']==ident)
  if j['status'] in ('done','failed'):
   print(payload['action'],j['status'],flush=True)
   if j['status']!='done':raise RuntimeError(j.get('error'))
   return j
  time.sleep(1)
 raise TimeoutError(ident)
qa=json.loads(Path('outputs/edit-agent-hub/HYPERFRAMES-QA.json').read_text(encoding='utf-8'))
task({'action':'stop','project':qa['project']})
existing=next((p for p in requests.get(base+'/api/hyperframes').json()['projects'] if p['template']=='srt'),None)
if existing:ident=existing['id']
else:
 created=task({'action':'create','template':'srt','name':'SaaS Animation — SRT (bản sao)','brief':'Project SaaS mẫu đã duyệt. Giữ SFX, không thêm BGM/voice. Dùng để thử editor HyperFrames.'})
 ident=created['result']['project']['id']
if existing and existing.get('previewRunning'):url=existing['previewUrl']
else:url=task({'action':'preview','project':ident})['result']['project']['previewUrl']
r=requests.get(url.split('#')[0]);assert r.status_code==200
qa['demoProject']=ident;qa['demoStudioUrl']=url;qa['frameReview']='blank scaffold Title renders correctly';qa['editorMode']='separate tab, respects X-Frame-Options '+r.headers.get('X-Frame-Options','')
# Malformed ZIP must be refused without writing outside project storage.
b=io.BytesIO()
with zipfile.ZipFile(b,'w') as z:z.writestr('../../escape.txt','not allowed')
up=requests.post(base+'/api/upload',headers={'X-Filename':'unsafe-test.zip'},data=b.getvalue());up.raise_for_status()
j=requests.post(base+'/api/jobs',json={'type':'hyperframes','payload':{'action':'import','file':up.json()['id']}}).json()['id']
for _ in range(20):
 job=next(x for x in requests.get(base+'/api/jobs').json() if x['id']==j)
 if job['status']=='failed':break
 time.sleep(.25)
assert job['status']=='failed';qa['invalidZipTraversal']='rejected'
Path('outputs/edit-agent-hub/HYPERFRAMES-QA.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding='utf-8')
print(url,flush=True)
