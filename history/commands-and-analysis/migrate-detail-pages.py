from pathlib import Path
root=Path('outputs/edit-agent-hub/public')
p=root/'app.js';s=p.read_text(encoding='utf-8');s="import {routes,routeNames} from './routes.js';\nimport {threadsTile} from './audio-cards.js';\n"+s
old="function openStudio(id){state.active=id;renderPanel();if(!$('#studio').open)$('#studio').showModal()}"
new="""function openStudio(id,{fromHistory=false,replace=false}={}){if(!routes[id])id='home';document.dispatchEvent(new Event('hub-audio-stop'));if(!fromHistory&&location.pathname!==routes[id])history[replace?'replaceState':'pushState']({page:id},'',routes[id]);state.active=id;const tool=id!=='home';document.body.classList.toggle('is-tool',tool);$('#home-page').hidden=tool;$('#studio').hidden=!tool;document.title=routeNames[id]+' — Trung Anh Học AI';$('#detail-title').textContent=routeNames[id];if(tool)renderPanel();window.scrollTo?.({top:0,behavior:'instant'});document.dispatchEvent(new CustomEvent('hub-route',{detail:id}));}"""
assert old in s;s=s.replace(old,new)
old='`<button data-open="${id}" class="${id===state.active?\'active\':\'\'}">${label}</button>`'
new='`<a href="${routes[id]}" data-open="${id}" class="${id===state.active?\'active\':\'\'}" ${id===state.active?\'aria-current="page"\':\'\'}>${label}</a>`'
assert old in s;s=s.replace(old,new)
s=s.replace("assets.map(a=>soundCard(a,true)).join('')","assets.map(a=>threadsTile(a,{favorite:state.favorites.includes(a.id),selected:state.cues.some(c=>c.asset===a.id)})).join('')")
s=s.replace("if(b?.dataset.open){e.preventDefault();openStudio(b.dataset.open)}","if(b?.dataset.open){if(e.ctrlKey||e.metaKey||e.shiftKey||e.button===1)return;e.preventDefault();openStudio(b.dataset.open)}")
s=s.replace("if(e.target.id==='close-studio')$('#studio').close();","if(e.target.id==='close-studio')openStudio('home');")
old="if(b?.dataset.play){const a=state.catalog.find(a=>a.id===b.dataset.play);if(playing)playing.pause();playing=new Audio(a.url);playing.play().catch(x=>toast(x.message))}"
new="""if(b?.dataset.play){const a=state.catalog.find(a=>a.id===b.dataset.play);if(playing?._assetId===a.id&&!playing.paused){playing.pause();markAudio(null);return}document.dispatchEvent(new Event('hub-audio-stop'));playing=new Audio(a.url);playing._assetId=a.id;playing.onended=()=>markAudio(null);playing.onpause=()=>markAudio(null);playing.play().then(()=>markAudio(a.id)).catch(x=>toast(x.message))}"""
assert old in s;s=s.replace(old,new)
s+="\nfunction markAudio(id){document.querySelectorAll('[data-audio-asset]').forEach(el=>{const active=el.dataset.audioAsset===id;el.classList.toggle('is-playing',active);el.querySelector('[data-play]')?.setAttribute('aria-pressed',String(active));const caption=el.querySelector('.sound-art-caption');if(caption)caption.textContent=active?'Đang phát · Bấm để dừng':'Nghe demo';})}\ndocument.addEventListener('hub-audio-stop',()=>{playing?.pause();markAudio(null)});\n"
p.write_text(s,encoding='utf-8')
p=root/'index.html';s=p.read_text(encoding='utf-8').replace('<main>','<main id="home-page">',1)
start=s.index('<dialog id="studio">');end=s.index('<div class="studio-layout">',start)
s=s[:start]+'''<section id="studio" class="detail-page" hidden aria-label="Trang công cụ"><div class="detail-breadcrumb"><a href="/" data-open="home">Trang chủ</a><span>/</span><span id="detail-title">Studio</span><button id="close-studio">Về thư viện</button></div>'''+s[end:]
s=s.replace('</section></div></dialog>','</section></div></section>')
s=s.replace('<script type="module" src="/storefront.js"></script><script type="module" src="/earshot-library.js"></script>','<link rel="stylesheet" href="/detail-pages.css"><script type="module" src="/page-shell.js"></script>')
assert '<dialog' not in s
p.write_text(s,encoding='utf-8')
p=root/'storefront.js';s=p.read_text(encoding='utf-8').replace("!$('#studio').open","!document.body.classList.contains('is-tool')")
p.write_text(s,encoding='utf-8')
