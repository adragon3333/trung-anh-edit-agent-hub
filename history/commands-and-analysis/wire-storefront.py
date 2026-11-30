from pathlib import Path
p=Path('outputs/edit-agent-hub/public/app.js');s=p.read_text(encoding='utf-8')
s=s.replace('function renderCards(){','function renderCards(){if(window.renderStorefrontCards){window.renderStorefrontCards();return;}')
old="async function submit(type,payload){try{"
new="async function submit(type,payload){const btn=document.activeElement;const original=btn instanceof HTMLButtonElement?btn.innerHTML:null;if(original!==null){btn.disabled=true;btn.setAttribute('aria-busy','true');btn.innerHTML='<span class=\"busy-spinner\"></span>Đang gửi tác vụ…';}try{"
assert old in s;s=s.replace(old,new)
old="return r.id}catch(e){toast(e.message)}}"
new="return r.id}catch(e){toast(e.message)}finally{if(original!==null){btn.disabled=false;btn.removeAttribute('aria-busy');btn.innerHTML=original}}}"
assert old in s;s=s.replace(old,new)
old="const r=await fetch('/api/upload',{method:'POST',headers:{'X-Filename':encodeURIComponent(file.name)},body:file});const v=await r.json();if(!r.ok)throw Error(v.error);"
new="const v=await window.uploadWithProgress(file,note);"
assert old in s;s=s.replace(old,new)
s=s.replace('await refreshJobs()}catch(e){toast(\'Chưa kết nối được server local: \'+e.message)}}','await refreshJobs();return true}catch(e){toast(\'Chưa kết nối được server local: \'+e.message);return false}}')
assert 'init();setInterval(refreshJobs,4000);' in s
s=s.replace('init();setInterval(refreshJobs,4000);','export const ready=init();setInterval(refreshJobs,4000);\nexport {state,groups,openStudio,api,toast,renderCards};')
p.write_text(s,encoding='utf-8')
