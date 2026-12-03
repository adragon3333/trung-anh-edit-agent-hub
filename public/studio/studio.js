// Trung Anh Studio — separate app on studio.<domain>. Local login + video review projects.
const $=s=>document.querySelector(s);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const P={
 grid:'<rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/>',
 wand:'<path d="M15 4V2m0 14v-2M8 9h2m10 0h2M17.8 11.8 19 13m-4-4L3 21m14.8-14.8L19 5M12.2 6.2 11 5"/>',
 folder:'<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z"/>',
 users:'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7m2.5 8.5a6.5 6.5 0 0 0-3-5.5"/>',
 image:'<rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>',
 gear:'<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1Z"/>',
 help:'<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 0 1 4.9.8c0 1.7-2.4 2.2-2.4 3.7M12 17h.01"/>',
 search:'<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 bell:'<path d="M6 8a6 6 0 1 1 12 0c0 7 3 8 3 8H3s3-1 3-8M10.3 21a1.9 1.9 0 0 0 3.4 0"/>',
 side:'<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M9 4v16"/>',
 right:'<path d="m9 6 6 6-6 6"/>',
 check:'<path d="m5 12 5 5 9-10"/>',
 spark:'<path d="M12 3v3m0 12v3M3 12h3m12 0h3M6.3 6.3l2.1 2.1m7.2 7.2 2.1 2.1m0-11.4-2.1 2.1m-7.2 7.2-2.1 2.1"/><circle cx="12" cy="12" r="2.5"/>',
 send:'<path d="M21 3 10 14M21 3l-7 18-4-7-7-4Z"/>',
 out:'<path d="M15 4h3a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-3M10 17l-5-5 5-5M5 12h11"/>',
 film:'<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M7 4v16M17 4v16M3 9h4m10 0h4M3 15h4m10 0h4"/>',
 home:'<path d="M3 11 12 4l9 7v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z"/><path d="M9 21v-6h6v6"/>',
 save:'<path d="M5 3h11l5 5v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2Z"/><path d="M7 3v5h8M7 21v-7h10v7"/>',
 trash:'<path d="M4 7h16M10 11v6m4-6v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
};
const ic=(n,cls='i')=>`<svg class="${cls}" viewBox="0 0 24 24" aria-hidden="true">${P[n]}</svg>`;
Object.assign(P,{
 upload:'<path d="M12 16V4m0 0-4 4m4-4 4 4M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/>',
 play:'<path d="M7 4.5v15l12-7.5Z"/>',
 stop:'<rect x="6" y="6" width="12" height="12" rx="2"/>',
 copy:'<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>',
 down:'<path d="M12 4v12m0 0-4-4m4 4 4-4M4 20h16"/>',
 x:'<path d="M6 6l12 12M18 6 6 18"/>',
 link:'<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 alert:'<circle cx="12" cy="12" r="9"/><path d="M12 8v5m0 3h.01"/>',
 mic:'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
 music:'<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
});

const DURATIONS=[15,30,45,60];
const TONES={'chan-that':'Chân thật, gần gũi','hai-huoc':'Vui, hài hước','chuyen-gia':'Chuyên gia, nhiều số liệu','nhanh-gon':'Nhanh gọn, chốt đơn'};
const ASPECTS={'9:16':'Dọc 9:16','1:1':'Vuông 1:1','16:9':'Ngang 16:9'};
const KINDS=[{id:'review-oneshot',label:'Review Oneshot',emoji:'🛒',ready:true},{id:'unbox',label:'Đập hộp',emoji:'📦'},{id:'compare',label:'So sánh A vs B',emoji:'⚖️'}];
const STAGES=[['product','Sản phẩm','Đọc tên, giá, ảnh, thông số từ link'],['script','Kịch bản','AI viết lời đọc + prompt cảnh Muse'],['shots','Cảnh quay','Clip Muse hoặc tự dựng từ ảnh, nối 10s'],['voice','Giọng đọc & phụ đề','Giọng Linh hoặc voice của bạn + sub từng từ'],['assemble','Xuất video','Thẻ review, nhạc, SFX, render MP4']];
const STATUS={todo:['','Chưa làm'],queued:['run','Chờ chạy'],running:['run','Đang chạy'],done:['done','Xong'],failed:['fail','Lỗi']};
const NAV=[['Làm việc',[['/','Tổng quan','grid'],['/new','Tạo video','wand'],['/projects','Dự án','folder']]],['Thiết lập',[['/muse','Tài khoản Muse','users'],['/media','Nguồn media','image','Sắp có']]]];
const S={auth:null,projects:[],collapsed:localStorage.getItem('ta-side')==='1',draft:null,project:null,query:'',dirty:new Set(),poll:null,log:'',muse:null,museEdit:null,musePoll:null,museChecking:new Set()};

async function api(path,body){
 const r=await fetch(path,body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{});
 const v=await r.json().catch(()=>({error:r.statusText}));
 if(r.status===401&&v.auth){S.auth.loggedIn=false;render();throw Error(v.error)}
 if(!r.ok)throw Error(v.error||r.statusText);return v}
async function upload(id,kind,file,i){
 const r=await fetch(`/api/studio/projects/${id}/upload?kind=${kind}${i?'&i='+i:''}`,{method:'POST',headers:{'X-Filename':encodeURIComponent(file.name)},body:file});
 const v=await r.json().catch(()=>({error:r.statusText}));if(!r.ok)throw Error(v.error||r.statusText);return v}
let tt;function toast(m){const t=$('#toast');t.textContent=m;t.classList.add('show');clearTimeout(tt);tt=setTimeout(()=>t.classList.remove('show'),3400)}
const ago=t=>{const s=Date.now()/1000-t;if(s<60)return'Vừa xong';if(s<3600)return Math.floor(s/60)+' phút trước';if(s<86400)return Math.floor(s/3600)+' giờ trước';return new Date(t*1000).toLocaleDateString('vi-VN')};
const doneCount=p=>Object.values(p.stages||p.state?.stages||{}).filter(s=>s==='done').length;
const statusOf=p=>{if(p.running)return['run','Đang chạy'];const d=doneCount(p);return d===STAGES.length?['done','Đã xuất']:d?['run','Đang làm']:['draft','Bản nháp']};
const vnd=v=>v?Number(v).toLocaleString('vi-VN')+'đ':'';
function go(path){stopPoll();if(S.mpoll){clearInterval(S.mpoll);S.mpoll=null}S.museAcc=null;if(path!=='/muse'){S.muse=null;S.museEdit=null}history.pushState({},'',path);S.draft=null;S.project=null;S.dirty.clear();render();window.scrollTo(0,0)}
function busy(btn,on,label){if(!btn)return;if(on){btn.dataset.html=btn.innerHTML;btn.disabled=true;btn.innerHTML=`<span class="spin"></span>${label}`}else if(btn.dataset.html){btn.disabled=false;btn.innerHTML=btn.dataset.html}}
const badge=st=>{const [c,l]=STATUS[st]||STATUS.todo;return `<span class="status ${c}">${st==='running'?'<span class="spin sm"></span>':''}${l}</span>`};

// ---------- auth ----------
function authView(){const setup=!S.auth.configured;return `<main class="auth"><form class="card" id="f-auth">
 <div class="brand"><img src="/assets/brand.svg" alt=""><div><b>Trung Anh <span>Studio</span></b><small>Làm video review bằng AI</small></div></div>
 <h1>${setup?'Tạo mật khẩu Studio':'Đăng nhập'}</h1><p>${setup?'Lần đầu dùng: đặt mật khẩu để khoá Studio trên máy này.':'Nhập mật khẩu để vào Studio.'}</p>
 <label class="label" for="pw">Mật khẩu</label><input class="field" id="pw" type="password" required minlength="6" autocomplete="${setup?'new-password':'current-password'}" autofocus>
 ${setup?'<label class="label" for="pw2">Nhập lại mật khẩu</label><input class="field" id="pw2" type="password" required minlength="6" autocomplete="new-password">':''}
 <p class="err" id="err" role="alert"></p><button class="btn primary" type="submit">${setup?'Tạo mật khẩu & vào Studio':'Đăng nhập'}</button>
 <p class="foot">${setup?'Ít nhất 6 ký tự. Mật khẩu chỉ lưu dạng mã hoá trên máy này. ':''}Quên mật khẩu: xoá <code>data/studio/auth.json</code> rồi tạo lại, dự án vẫn giữ nguyên.</p></form></main>`}

// ---------- shell ----------
function shell(crumbs,body){const path=location.pathname;
 const active=href=>href==='/'?path==='/':path.startsWith(href);
 return `<div class="shell ${S.collapsed?'collapsed':''}" id="shell"><aside class="side" aria-label="Điều hướng Studio">
 <a class="brand" href="/" data-go><img src="/assets/brand.svg" alt=""><div><b>Trung Anh <span>Studio</span></b><small>Không gian làm việc · Local</small></div></a>
 <nav class="nav">${NAV.map(([g,items])=>`<div class="nav-group">${g}</div>`+items.map(([href,label,icon,tag])=>`<a href="${href}" data-go class="${active(href)?'on':''}" ${active(href)?'aria-current="page"':''}>${ic(icon)}<span>${label}</span>${tag?`<span class="tag">${tag}</span>`:''}</a>`).join('')).join('')}</nav>
 <div class="side-foot nav"><a href="/settings" data-go class="${active('/settings')?'on':''}">${ic('gear')}Cài đặt</a><a href="/help" data-go class="${active('/help')?'on':''}">${ic('help')}Trợ giúp</a>
 <div class="me"><div class="avatar">TA</div><div><b>Trung Anh</b><small>Studio · Local</small></div><button class="out" id="logout" title="Đăng xuất" aria-label="Đăng xuất">${ic('out')}</button></div></div></aside>
 <section class="main"><header class="top"><button class="toggle" id="toggle" aria-label="Ẩn/hiện thanh bên">${ic('side')}</button>
 <div class="crumbs">${crumbs.map((c,i)=>i<crumbs.length-1?`<a href="${c[1]}" data-go>${esc(c[0])}</a>${ic('right')}`:`<b>${esc(c[0])}</b>`).join('')}</div>
 <div class="top-right"><label class="search">${ic('search')}<span class="sr">Tìm dự án</span><input id="q" placeholder="Tìm dự án…" value="${esc(S.query)}" autocomplete="off"><kbd>⌘K</kbd></label>
 <span class="pill">Local</span><button class="icon-btn" aria-label="Thông báo" title="Chưa có thông báo">${ic('bell')}</button><div class="avatar" title="Trung Anh">TA</div></div></header>
 <div class="content">${body}</div></section></div>`}

// ---------- overview / list ----------
function rowItem(p){const [cls,label]=statusOf(p);return `<a class="row" href="/projects/${p.id}" data-go><span class="thumb" ${p.thumb?`style="background-image:url('${p.thumb}')"`:''}>${p.thumb?'':ic('film')}</span><div><b>${esc(p.name)}</b><small>${p.product_url?esc(p.product_url.replace(/^https?:\/\/(www\.)?/,'')):'Chưa có link sản phẩm'} · ${p.settings.duration}s · ${p.settings.aspect}</small></div><span class="status ${cls}">${label}</span><span class="when">${ago(p.updated)}</span></a>`}
function overview(){const ps=S.projects,running=ps.filter(p=>p.running||statusOf(p)[1]==='Đang làm').length,done=ps.filter(p=>statusOf(p)[0]==='done').length;
 return shell([['Tổng quan','/']],`<div class="hello"><h1>Chào Trung Anh 👋</h1><p>Dán link sản phẩm, chọn độ dài, Studio viết kịch bản và ráp thành video review.</p></div>
 <div class="stats"><div class="stat"><b>${ps.length}</b><span>Dự án video</span></div><div class="stat"><b>${running}</b><span>Đang làm</span></div><div class="stat"><b>${done}</b><span>Đã xuất video</span></div></div>
 <div class="grid2"><div class="card"><div class="card-head"><h3>Dự án gần đây</h3><a class="link" href="/projects" data-go>Xem tất cả</a></div>
 ${ps.length?`<div class="rows">${ps.slice(0,6).map(rowItem).join('')}</div>`:`<div class="empty">Chưa có dự án nào.<br><br><a class="btn primary" href="/new" data-go>${ic('wand')}Tạo video đầu tiên</a></div>`}</div>
 <div class="card"><h3>Quy trình 5 bước</h3><p class="lead">Bấm Tạo video là Studio tự chạy hết. Mở dự án để sửa từng bước và chạy lại.</p>
 <ol class="steps">${STAGES.map(([k,h,d],i)=>`<li class="step"><span class="num">${i+1}</span><div><b>${h}</b><small>${d}</small></div></li>`).join('')}</ol></div></div>`)}
function projectsPage(){const q=S.query.trim().toLowerCase();const ps=S.projects.filter(p=>!q||`${p.name} ${p.product_url}`.toLowerCase().includes(q));
 return shell([['Tổng quan','/'],['Dự án','/projects']],`<div class="card"><div class="card-head"><div><h3>Tất cả dự án</h3><p class="lead">${S.projects.length} dự án${q?` · ${ps.length} khớp “${esc(S.query)}”`:''}</p></div><a class="btn primary" href="/new" data-go>${ic('wand')}Tạo video</a></div>
 ${ps.length?`<div class="rows">${ps.map(rowItem).join('')}</div>`:`<div class="empty">${q?'Không có dự án khớp từ khoá.':'Chưa có dự án nào.'}</div>`}</div>`)}

// ---------- new video ----------
function newDraft(){return {name:'',product_url:'',notes:'',kind:'review-oneshot',settings:{duration:30,aspect:'9:16',tone:'chan-that',voice:'tts'}}}
function durOpts(d){return DURATIONS.map(x=>`<button type="button" class="opt ${d.settings.duration===x?'on':''}" data-dur="${x}" aria-pressed="${d.settings.duration===x}"><span class="ico">${x}s</span><div><b>${x} giây</b><small>${Math.ceil(x/10)} cảnh × 10s</small></div><span class="box">${d.settings.duration===x?ic('check'):''}</span></button>`).join('')}
function settingsCard(d,title='Thiết lập video'){return `<div class="card" id="settings-card"><h3>${title}</h3><p class="lead">Loại video, độ dài, giọng</p>
 <span class="label">Loại video</span><div class="chips">${KINDS.map(k=>`<button type="button" class="chip ${d.kind===k.id?'on':''}" ${k.ready?`data-kind="${k.id}"`:'disabled title="Sắp có"'}>${k.emoji} ${k.label}${k.ready?'':' <span class="n">· sắp có</span>'}</button>`).join('')}</div>
 <span class="label">Độ dài</span>${durOpts(d)}
 <label class="label" for="tone">Giọng điệu kịch bản</label><select class="field" id="tone">${Object.entries(TONES).map(([k,v])=>`<option value="${k}" ${d.settings.tone===k?'selected':''}>${v}</option>`).join('')}</select>
 <span class="label">Giọng đọc</span><div class="seg" role="radiogroup" aria-label="Giọng đọc"><button type="button" class="${d.settings.voice!=='upload'?'on':''}" data-voice="tts">Giọng máy (Linh)</button><button type="button" class="${d.settings.voice==='upload'?'on':''}" data-voice="upload">Tải voice lên</button></div></div>`}
function previewCard(d){const n=Math.ceil(d.settings.duration/10),r={'9:16':'','1:1':'r11','16:9':'r169'}[d.settings.aspect],img=d.preview_img;
 return `<div class="card" id="preview"><h3>Xem trước</h3><div class="seg" role="tablist" aria-label="Khổ hình">${Object.entries(ASPECTS).map(([k,v])=>`<button type="button" role="tab" class="${d.settings.aspect===k?'on':''}" data-aspect="${k}" aria-selected="${d.settings.aspect===k}">${v}</button>`).join('')}</div>
 <div class="preview-wrap"><div class="phone ${r}"><div class="screen" ${img?`style="background-image:linear-gradient(#0003,#000a),url('${img}')"`:''}><span class="badge">REVIEW · ${d.settings.duration}S</span><div><div class="cap">${esc(TONES[d.settings.tone].split(',')[0])}</div><h4>${esc(d.name||'Tên sản phẩm của bạn')}</h4><div class="small">${d.product_url?esc(d.product_url.replace(/^https?:\/\/(www\.)?/,'').slice(0,40)):'Dán link để lấy dữ liệu'}</div></div></div></div></div>
 <div class="scenes" aria-label="${n} cảnh">${Array.from({length:n},(_,i)=>`<span>${i*10}–${Math.min((i+1)*10,d.settings.duration)}s</span>`).join('')}</div>
 <dl class="kv"><dt>Cảnh</dt><dd>${n} × 10s</dd><dt>Giọng điệu</dt><dd>${TONES[d.settings.tone]}</dd><dt>Giọng đọc</dt><dd>${d.settings.voice==='upload'?'Voice của bạn':'Giọng máy Linh'}</dd></dl></div>`}
function newPage(){S.draft??=newDraft();const d=S.draft;
 return shell([['Tổng quan','/'],['Tạo video','/new']],`<div class="compose">${settingsCard(d)}
 <div class="stack"><div class="card"><label class="sr" for="name">Tên dự án</label><textarea class="bare" id="name" rows="1" maxlength="120" placeholder="Tên dự án, ví dụ: Review tai nghe AirPods 5">${esc(d.name)}</textarea>
 <label class="label" for="url">Link sản phẩm</label><input class="field" id="url" type="url" value="${esc(d.product_url)}" placeholder="https://cellphones.com.vn/…  ·  TGDĐ, web riêng, Shopee…">
 <label class="label" for="notes">Ghi chú cho kịch bản</label><textarea class="field" id="notes" maxlength="20000" placeholder="Điểm muốn nhấn mạnh, trải nghiệm thật của bạn, ưu đãi, có phải link tiếp thị liên kết không…">${esc(d.notes)}</textarea><div class="counter" id="count">${(d.notes||'').length}/20000</div></div>
 <div class="card"><h3>Studio sẽ làm gì?</h3><ol class="steps">${STAGES.map(([k,h,desc],i)=>`<li class="step"><span class="num">${i+1}</span><div><b>${h}</b><small>${desc}</small></div></li>`).join('')}</ol></div></div>
 <div class="stack">${previewCard(d)}</div></div>
 <div class="bar"><span class="meta">${ic('film')}${Math.ceil(d.settings.duration/10)} cảnh × 10s · ${ASPECTS[d.settings.aspect]}</span><span class="grow"></span><button class="btn" id="draft">${ic('save')}Lưu nháp</button><button class="btn primary" id="create">${ic('spark')}Tạo video</button></div>`)}

// ---------- project ----------
const fileUrl=(rel)=>S.project.files?.[rel];
const imgUrl=n=>`/api/studio/projects/${S.project.id}/file/media/${n}`;
function stepHead(key,i,actions=''){const st=S.project.state.stages[key],err=S.project.state.errors[key];
 return `<div class="step-head"><span class="num ${st}">${st==='done'?ic('check'):i}</span><div><h3>${STAGES[i-1][1]}</h3><small>${STAGES[i-1][2]}</small></div>${badge(st)}<span class="grow"></span>${actions}</div>${err?`<div class="alert">${ic('alert')}<span>${esc(err)}</span></div>`:''}`}
function runBtn(step,label,icon='play'){const running=S.project.state.running;return `<button class="btn sm" data-run="${step}" ${running?'disabled':''}>${ic(icon)}${label}</button>`}
function productStats(pr){const c=[];
 if(pr.site==='tiktok')c.push(['TikTok Shop','src']);else if(pr.method==='paste')c.push(['Từ nội dung dán','src']);
 if(pr.price)c.push([(pr.price_max?'Từ ':'')+vnd(pr.price)+(pr.price_max?' – '+vnd(pr.price_max):''),'']);
 if(pr.discount)c.push([pr.discount,'']);
 if(pr.rating)c.push([`${String(pr.rating).replace('.',',')}★ · ${(pr.review_count||0).toLocaleString('vi-VN')} đánh giá`,'']);
 if(pr.sold)c.push([`Đã bán ${Number(pr.sold).toLocaleString('vi-VN')}`,'']);
 if(pr.shop)c.push([`Shop: ${pr.shop}${pr.shop_rating?` (${pr.shop_rating}★)`:''}`,'']);
 return c.length?`<div class="pstats">${c.map(([t,k])=>`<span class="pstat ${k}">${esc(t)}</span>`).join('')}</div>`:''}
function productPanel(){const p=S.project,pr=p.product||{},failed=p.state.stages.product==='failed';
 const openPaste=pr.blocked||failed||(pr.page_text&&!pr.page_text_used);
 return `<section class="card panel" id="panel-product">${stepHead('product',1,runBtn('product','Lấy dữ liệu','link'))}
 <label class="label" for="purl">Link sản phẩm</label><input class="field" id="purl" type="url" value="${esc(p.product_url)}" placeholder="https://shop.tiktok.com/… · TGDĐ, CellphoneS, web riêng…" data-dirty="product">
 ${productStats(pr)}
 ${pr.variants&&pr.variants.length?`<p class="hint">${pr.variants.map(esc).join(' · ')}</p>`:''}
 <details class="paste" ${openPaste?'open':''}><summary>${ic('copy')}Trang cần đăng nhập (Shopee…)? Dán nội dung trang</summary>
  <p class="hint">Mở trang sản phẩm trên trình duyệt của bạn, bấm <kbd>Cmd</kbd>+<kbd>A</kbd> rồi <kbd>Cmd</kbd>+<kbd>C</kbd>, dán vào đây, bấm <b>Lưu</b> rồi <b>Lấy dữ liệu</b>. AI sẽ tách tên, giá, thông số, đánh giá. Ảnh thì tải lên ở dưới.</p>
  <label class="sr" for="ppaste">Nội dung trang</label><textarea class="field" id="ppaste" rows="4" placeholder="Dán toàn bộ nội dung trang sản phẩm…" data-dirty="product">${esc(pr.page_text||'')}</textarea>
  ${pr.page_text?`<p class="hint">${pr.page_text.length.toLocaleString('vi-VN')} ký tự · ${pr.page_text_used?'đã đọc':'chưa đọc, bấm Lấy dữ liệu'}</p>`:''}</details>
 <div class="two"><div><label class="label" for="pname">Tên sản phẩm</label><input class="field" id="pname" value="${esc(pr.name)}" data-dirty="product"></div><div><label class="label" for="pbrand">Thương hiệu</label><input class="field" id="pbrand" value="${esc(pr.brand)}" data-dirty="product"></div></div>
 <div class="two"><div><label class="label" for="pprice">Giá bán (đ)</label><input class="field" id="pprice" inputmode="numeric" value="${pr.price?Math.round(pr.price):''}" data-dirty="product"></div><div><label class="label" for="pold">Giá gốc (đ)</label><input class="field" id="pold" inputmode="numeric" value="${pr.old_price?Math.round(pr.old_price):''}" data-dirty="product"></div></div>
 <label class="label" for="pdesc">Mô tả</label><textarea class="field" id="pdesc" rows="3" data-dirty="product">${esc(pr.description)}</textarea>
 <label class="label" for="pspecs">Thông số / điểm nổi bật <small>(mỗi dòng một ý)</small></label><textarea class="field" id="pspecs" rows="4" data-dirty="product">${esc((pr.specs||[]).join('\n'))}</textarea>
 <label class="label" for="previews">Đánh giá của người mua <small>(mỗi dòng một đánh giá · AI dùng để nêu khen/chê thật)</small></label><textarea class="field" id="previews" rows="3" data-dirty="product">${esc((pr.reviews||[]).join('\n'))}</textarea>
 <span class="label">Ảnh sản phẩm <small>(${(pr.images||[]).length}) · bỏ ảnh sai màu/sai mẫu · cảnh không có clip Muse sẽ dựng từ ảnh này</small></span>
 <div class="thumbs">${(pr.images||[]).map(n=>`<figure><img src="${imgUrl(n)}" alt="${esc(n)}" loading="lazy"><button class="x" data-rmimg="${esc(n)}" aria-label="Bỏ ảnh ${esc(n)}">${ic('x')}</button></figure>`).join('')}<label class="add">${ic('upload')}<span>Tải ảnh</span><input type="file" accept="image/*" multiple data-up="image" hidden></label></div>
 <div class="panel-foot"><button class="btn primary sm" data-save="product">${ic('save')}Lưu sản phẩm</button></div></section>`}
function scriptPanel(){const p=S.project,sc=p.script;
 return `<section class="card panel" id="panel-script">${stepHead('script',2,runBtn('script',sc?'Viết lại bằng AI':'Viết kịch bản bằng AI','spark'))}
 <label class="label" for="pnotes">Ghi chú cho AI</label><textarea class="field" id="pnotes" rows="2" placeholder="Trải nghiệm thật của bạn, điểm muốn nhấn, ưu đãi, có link tiếp thị liên kết không…" data-dirty="notes">${esc(p.notes)}</textarea>
 ${sc?`<p class="hint">${sc.source==='codex'?'Viết bởi AI (Codex).':'Kịch bản mẫu, AI chưa chạy được. Nên sửa lại cho tự nhiên.'} Sửa trực tiếp rồi bấm Lưu.</p>
 ${sc.scenes.map((s,i)=>`<div class="scene"><div class="scene-h"><b>Cảnh ${i+1}</b><small>${s.start}–${s.end}s · ${s.voice.split(/\s+/).filter(Boolean).length} tiếng</small></div>
  <label class="sr" for="v${i}">Lời đọc cảnh ${i+1}</label><textarea class="field voice" id="v${i}" rows="2" data-dirty="script">${esc(s.voice)}</textarea>
  <div class="prompt"><span>Prompt Muse</span><textarea class="field mono" id="m${i}" rows="2" data-dirty="script" aria-label="Prompt Muse cảnh ${i+1}">${esc(s.muse_prompt)}</textarea><button class="icon-btn" data-copy="m${i}" title="Copy prompt">${ic('copy')}</button></div></div>`).join('')}
 <div class="two"><div><label class="label" for="spros">Ưu điểm <small>(mỗi dòng)</small></label><textarea class="field" id="spros" rows="3" data-dirty="script">${esc(sc.pros.join('\n'))}</textarea></div><div><label class="label" for="scons">Lưu ý / nhược điểm</label><textarea class="field" id="scons" rows="3" data-dirty="script">${esc(sc.cons.join('\n'))}</textarea></div></div>
 <div class="two"><div><label class="label" for="sverdict">Kết luận</label><select class="field" id="sverdict" data-dirty="script">${[['buy','Đáng mua'],['consider','Cân nhắc'],['skip','Chưa nên mua']].map(([k,v])=>`<option value="${k}" ${sc.verdict===k?'selected':''}>${v}</option>`).join('')}</select></div><div><label class="label" for="snote">Dòng phụ dưới kết luận</label><input class="field" id="snote" value="${esc(sc.verdict_note)}" data-dirty="script"></div></div>
 <div class="two"><div><label class="label" for="scta">Nút kêu gọi</label><input class="field" id="scta" value="${esc(sc.cta)}" data-dirty="script"></div><div><label class="label" for="stags">Hashtag</label><input class="field" id="stags" value="${esc(sc.hashtags.join(' '))}" data-dirty="script"></div></div>
 <label class="label" for="scap">Caption đăng bài</label><textarea class="field" id="scap" rows="2" data-dirty="script">${esc(sc.caption)}</textarea>
 <div class="panel-foot"><button class="btn primary sm" data-save="script">${ic('save')}Lưu kịch bản</button></div>`:`<div class="empty sm">Chưa có kịch bản. Bấm “Viết kịch bản bằng AI”.</div>`}</section>`}
function shotsPanel(){const p=S.project,sc=p.script,n=Math.ceil(p.settings.duration/10),wait=p.muse_wait||[];
 const accs=(S.museAcc||[]).filter(a=>a.status==='logged_in'),sel=localStorage.getItem('ta-museacc');
 return `<section class="card panel" id="panel-shots">${stepHead('shots',3,runBtn('shots','Dựng cảnh','film'))}
 <div class="musebar">${accs.length?`<label class="label" for="museacc">Tạo bằng tài khoản Muse</label><select class="field" id="museacc">${accs.map(a=>`<option value="${a.id}" ${a.id===sel?'selected':''}>${esc(a.name.split('|')[0])}</option>`).join('')}</select>`:`<p class="hint warn">Chưa có tài khoản Muse đã đăng nhập. <a class="link" href="/muse" data-go>Đăng nhập ở trang Tài khoản Muse</a> để tạo cảnh bằng Muse.</p>`}</div>
 <p class="hint">Bấm <b>Tạo trên Muse</b>: Studio copy prompt cảnh đó và mở cửa sổ Muse. Dán prompt, tạo video, bấm tải về, Studio tự nhận đúng cảnh. Từ cảnh 2, tải <b>ảnh nối</b> (khung cuối cảnh trước) lên Muse làm ảnh đầu để các cảnh liền mạch. Cảnh chưa có clip sẽ dựng từ ảnh sản phẩm.</p>
 <div class="shotlist">${Array.from({length:n},(_,i)=>{const k=i+1,up=p.scene_uploads?.[k],w=wait.includes(k),lf=i>0?p.last_frames?.[i]:null;
  return `<div class="shot ${w?'waiting':''}"><span class="num">${k}</span><div><b>Cảnh ${k}</b><small>${w?'<span class="spin sm"></span> Đang chờ clip tải về từ Muse…':up?`Clip: ${esc(up)}`:'Tự dựng từ ảnh'}${sc?.scenes[i]?.visual?' · '+esc(sc.scenes[i].visual):''}</small></div>
  <div class="shot-act">${lf?`<a class="linkimg" href="${lf}&download" title="Ảnh nối: khung cuối cảnh ${i}. Tải lên Muse làm ảnh đầu cảnh ${k}"><img src="${lf}" alt="Ảnh nối từ cảnh ${i}">Ảnh nối</a>`:''}
  ${w?`<button class="icon-btn" data-museoff="${k}" title="Thôi chờ">${ic('x')}</button>`:accs.length&&sc?`<button class="btn sm ${up?'':'primary'}" data-muse="${k}">${ic('spark')}${up?'Tạo lại':'Tạo trên Muse'}</button>`:''}
  ${up&&!w?`<button class="icon-btn" data-rmscene="${k}" title="Bỏ clip">${ic('x')}</button>`:''}<label class="btn sm">${ic('upload')}${up?'Thay':'Tải clip'}<input type="file" accept="video/*" data-up="scene" data-i="${k}" hidden></label></div></div>`}).join('')}</div>
 ${fileUrl('shots.mp4')?`<video class="mini" src="${fileUrl('shots.mp4')}" controls preload="metadata"></video>`:''}</section>`}
function museProjWatch(){const p=S.project,need=p&&(p.muse_wait||[]).length&&!p.state.running;
 if(need&&!S.mpoll)S.mpoll=setInterval(museProjTick,4000);if(!need&&S.mpoll){clearInterval(S.mpoll);S.mpoll=null}}
async function museProjTick(){const p=S.project;if(!p||!location.pathname.endsWith(p.id)){clearInterval(S.mpoll);S.mpoll=null;return}
 let v;try{v=await api('/api/studio/projects/'+p.id)}catch(e){return}
 Object.assign(p,{muse_wait:v.muse_wait,scene_uploads:v.scene_uploads,last_frames:v.last_frames,state:v.state});
 if(v.muse_got?.length){toast(v.muse_got.map(g=>`Đã nhận clip cảnh ${g.scene}`).join(' · ')+'. Bấm Dựng cảnh / Chạy tiếp để ghép.');
  if(!S.dirty.size)rerender();else{const el=$('#panel-shots');if(el)el.outerHTML=shotsPanel()}}
 museProjWatch()}
function voicePanel(){const p=S.project;
 return `<section class="card panel" id="panel-voice">${stepHead('voice',4,runBtn('voice','Tạo giọng & phụ đề','mic'))}
 <div class="seg" role="radiogroup" aria-label="Giọng đọc"><button type="button" class="${p.settings.voice!=='upload'?'on':''}" data-pvoice="tts">Giọng máy (Linh, có sẵn trên Mac)</button><button type="button" class="${p.settings.voice==='upload'?'on':''}" data-pvoice="upload">Voice của bạn</button></div>
 ${p.settings.voice==='upload'?`<div class="filebox">${ic('mic')}<span>${p.voice_upload?esc(p.voice_upload):'Chưa có file voice'}</span><label class="btn sm">${ic('upload')}${p.voice_upload?'Thay':'Tải voice'}<input type="file" accept="audio/*" data-up="voice" hidden></label></div><p class="hint">Voice nên đọc đúng kịch bản bước 2 để phụ đề khớp.</p>`:'<p class="hint">Đọc toàn bộ lời ở bước 2, tự tăng tốc nhẹ nếu dài hơn thời lượng. Sau đó Whisper lấy mốc từng từ để làm phụ đề.</p>'}
 ${fileUrl('audio/voice.wav')?`<audio src="${fileUrl('audio/voice.wav')}" controls preload="metadata"></audio>`:''}</section>`}
function assemblePanel(){const p=S.project;
 return `<section class="card panel" id="panel-assemble">${stepHead('assemble',5,runBtn('assemble','Render video','play'))}
 <p class="hint">Ráp cảnh + giọng + phụ đề chạy chữ + thẻ giá, ưu/nhược, kết luận. Thêm SFX chuyển cảnh, chuẩn âm lượng −14 LUFS.</p>
 <div class="filebox">${ic('music')}<span>${p.bgm_upload?'Nhạc nền: '+esc(p.bgm_upload):'Nhạc nền (tuỳ chọn)'}</span>${p.bgm_upload?`<button class="icon-btn" data-rmbgm title="Bỏ nhạc nền">${ic('x')}</button>`:''}<label class="btn sm">${ic('upload')}${p.bgm_upload?'Thay':'Tải nhạc'}<input type="file" accept="audio/*" data-up="bgm" hidden></label></div></section>`}
function resultCard(){const p=S.project,v=fileUrl('renders/final.mp4'),r={'9:16':'','1:1':'r11','16:9':'r169'}[p.settings.aspect];
 return `<div class="card" id="result"><div class="card-head"><h3>Video</h3>${v?`<a class="link" href="${v}&download" download>Tải MP4</a>`:''}</div>
 ${v?`<div class="preview-wrap"><div class="phone ${r}"><video class="screen vid" src="${v}" controls playsinline poster="${fileUrl('renders/cover.jpg')||''}"></video></div></div>
 ${p.post?`<label class="label" for="post">Caption đăng bài</label><textarea class="field" id="post" rows="4" readonly>${esc(p.post)}</textarea><button class="btn sm full" data-copy="post">${ic('copy')}Copy caption</button>`:''}`
 :`<div class="preview-wrap"><div class="phone ${r}"><div class="screen" ${p.product?.images?.[0]?`style="background-image:linear-gradient(#0003,#000a),url('${imgUrl(p.product.images[0])}')"`:''}><span class="badge">REVIEW · ${p.settings.duration}S</span><div><h4>${esc(p.product?.name||p.name)}</h4><div class="small">${p.product?.price?vnd(p.product.price):'Video sẽ hiện ở đây khi render xong'}</div></div></div></div></div>`}</div>`}
function progressCard(){const st=S.project.state;
 return `<div class="card" id="progress"><div class="card-head"><h3>Tiến độ</h3><small class="muted">${doneCount(S.project)}/5</small></div><ol class="steps">${STAGES.map(([k,h],i)=>`<li class="step ${st.stages[k]}"><a href="#panel-${k}" class="num ${st.stages[k]}">${st.stages[k]==='done'?ic('check'):i+1}</a><div><b>${h}</b></div>${badge(st.stages[k])}</li>`).join('')}</ol>
 ${st.running||S.log?`<details class="log" ${st.running?'open':''}><summary>Nhật ký</summary><pre id="logbox">${esc(S.log.split('\n').slice(-14).join('\n'))}</pre></details>`:''}</div>`}
function projectPage(id){const p=S.project;if(!p||p.id!==id)return shell([['Dự án','/projects'],['Đang tải…','#']],'<div class="empty"><span class="spin"></span> Đang mở dự án…</div>');
 const st=p.state,next=STAGES.map(s=>s[0]).filter(k=>st.stages[k]!=='done');
 return shell([['Dự án','/projects'],[p.name,'#']],`<div class="compose proj"><div class="stack">${settingsCard(p,'Thiết lập')}${progressCard()}</div>
 <div class="stack">${productPanel()}${scriptPanel()}${shotsPanel()}${voicePanel()}${assemblePanel()}</div>
 <div class="stack sticky">${resultCard()}</div></div>
 <div class="bar"><span class="meta">${st.running?`<span class="spin"></span>Đang chạy: ${STAGES.find(s=>s[0]===st.current)?.[1]||'…'}`:ic('save')+'Sửa '+ago(p.updated)}</span><span class="grow"></span>
 <button class="btn danger ghosty" id="del">${ic('trash')}Xoá</button>${st.running?`<button class="btn" id="cancel">${ic('stop')}Dừng</button>`:`<button class="btn" data-run="all-redo">${ic('play')}Chạy lại tất cả</button><button class="btn primary" data-run="next" ${next.length?'':'disabled'}>${ic('spark')}${next.length?'Chạy tiếp '+next.length+' bước':'Đã xong'}</button>`}</div>`)}
// ---------- Muse accounts ----------
const MST={new:['draft','Chưa đăng nhập'],logging_in:['run','Đang đăng nhập'],needs_check:['draft','Cần kiểm tra'],logged_in:['done','Đã đăng nhập'],logged_out:['fail','Hết phiên'],error:['fail','Lỗi']};
function museStatus(a){if(S.museChecking.has(a.id))return `<span class="status run"><span class="spin sm"></span>Đang kiểm tra</span>`;const [c,l]=MST[a.status]||MST.new;return `<span class="status ${c}">${a.status==='logging_in'?'<span class="spin sm"></span>':''}${l}</span>`}
function museRow(a){
 if(S.museEdit===a.id)return `<form class="mrow edit" data-maccount="${a.id}"><span class="mav">${esc(a.name.slice(0,1).toUpperCase())}</span>
  <div class="medit"><label class="sr" for="me-name">Tên</label><input class="field" id="me-name" value="${esc(a.name)}" maxlength="40" required>
  <label class="sr" for="me-note">Ghi chú</label><input class="field" id="me-note" value="${esc(a.note)}" maxlength="200" placeholder="Ghi chú (email, gói, hạn dùng…)">
</div>
  <div class="mact"><button class="btn sm" type="button" data-medit="">Huỷ</button><button class="btn primary sm" type="submit">${ic('save')}Lưu</button></div></form>`;
 return `<div class="mrow"><span class="mav">${esc(a.name.slice(0,1).toUpperCase())}</span>
 <div class="minfo"><b>${esc(a.name)}</b><small>${a.note?esc(a.note):'Không ghi chú'}${a.last_check?' · kiểm tra '+ago(a.last_check).toLowerCase():''}</small>${a.status_detail&&a.status!=='new'?`<small class="mdetail" title="${esc(a.status_detail)}">${esc(a.status_detail)}</small>`:''}</div>
 <div class="mstate">${museStatus(a)}</div>
 <div class="mact">${a.window_open?`<button class="btn primary sm" data-mclose="${a.id}">${ic('check')}Xong, đóng cửa sổ</button>`:`<button class="btn ${a.status==='logged_in'?'':'primary'} sm" data-mopen="${a.id}">${ic('link')}${a.status==='logged_in'?'Mở lại':'Đăng nhập'}</button><button class="btn sm" data-mcheck="${a.id}" ${S.museChecking.has(a.id)?'disabled':''}>${ic('spark')}Kiểm tra</button>`}
 <button class="icon-btn" data-medit="${a.id}" title="Sửa" aria-label="Sửa ${esc(a.name)}">${ic('gear')}</button><button class="icon-btn" data-mdel="${a.id}" title="Xoá" aria-label="Xoá ${esc(a.name)}">${ic('trash')}</button></div></div>`}
function musePage(){const m=S.muse;
 if(!m){loadMuse();return shell([['Tổng quan','/'],['Tài khoản Muse','/muse']],'<div class="empty"><span class="spin"></span> Đang tải…</div>')}
 const acc=m.accounts,ok=acc.filter(a=>a.status==='logged_in').length,open=acc.filter(a=>a.window_open).length;
 return shell([['Tổng quan','/'],['Tài khoản Muse','/muse']],`<div class="hello"><h1>Tài khoản Muse</h1><p>Mỗi tài khoản có một hồ sơ Chrome riêng. Bạn tự đăng nhập trong cửa sổ đó; Studio chỉ giữ phiên, không lưu mật khẩu.</p></div>
 <div class="stats"><div class="stat"><b>${acc.length}</b><span>Tài khoản</span></div><div class="stat"><b>${ok}</b><span>Đã đăng nhập</span></div><div class="stat"><b>${open}</b><span>Cửa sổ đang mở</span></div></div>
 <div class="grid2 muse">
 <div class="card"><div class="card-head"><div><h3>Danh sách tài khoản</h3><p class="lead">Dùng ở bước 3 của dự án: chọn tài khoản rồi bấm “Tạo trên Muse” cho từng cảnh.</p></div></div>
  ${acc.length?`<div class="mrows">${acc.map(museRow).join('')}</div>`:`<div class="empty sm">Chưa có tài khoản nào. Thêm tài khoản ở khung bên phải.</div>`}</div>
 <div class="mside">
 <form class="card" id="f-mcfg"><h3>Kết nối Muse</h3><p class="lead">Link trang Muse bạn dùng để đăng nhập và tạo video.</p>
  <label class="label" for="murl">Link Muse</label><input class="field" id="murl" type="url" placeholder="https://…" value="${esc(m.config.url)}" required>
  ${m.config.chrome?'':'<p class="hint warn">Không tìm thấy Google Chrome trên máy. Cần Chrome để mở cửa sổ đăng nhập.</p>'}
  <button class="btn primary sm full" type="submit">${ic('save')}Lưu link</button></form>
 <form class="card" id="f-madd"><h3>Thêm tài khoản</h3>
  <label class="label" for="ma-name">Tên gợi nhớ</label><input class="field" id="ma-name" maxlength="40" placeholder="vd: muse.trunganh1@gmail.com" required>
  <p class="hint">Chỉ nhập email hoặc tên gợi nhớ, <b>không nhập mật khẩu</b>.</p><label class="label" for="ma-note">Ghi chú <small>(tuỳ chọn)</small></label><input class="field" id="ma-note" maxlength="200" placeholder="Gói, hạn dùng, máy…">
  <button class="btn primary sm full" type="submit">${ic('users')}Thêm tài khoản</button></form>
 <div class="card"><h3>Cách đăng nhập</h3><ol class="howto"><li>Lưu <b>Link Muse</b>, thêm tài khoản.</li><li>Bấm <b>Đăng nhập</b>: một cửa sổ Chrome riêng mở ra. Đăng nhập như bình thường (Google, mã OTP, captcha… bạn tự làm). Nếu có ô <b>Ghi nhớ đăng nhập</b> thì tick để phiên không mất khi đóng cửa sổ.</li><li>Xong bấm <b>Xong, đóng cửa sổ</b>. Studio tự kiểm tra phiên và báo <b>Đã đăng nhập</b>.</li><li>Phiên hết hạn thì trạng thái chuyển <b>Hết phiên</b>; bấm Đăng nhập lại.</li></ol></div>
 </div></div>`)}
async function loadMuse(){try{S.muse=await api('/api/studio/muse');rerender();museWatch()}catch(e){toast(e.message)}}
function museWatch(){const need=S.muse?.accounts.some(a=>a.window_open);if(need&&!S.musePoll)S.musePoll=setInterval(museTick,3000);if(!need&&S.musePoll){clearInterval(S.musePoll);S.musePoll=null}}
async function museTick(){if(location.pathname!=='/muse'){clearInterval(S.musePoll);S.musePoll=null;return}
 const before=new Map(S.muse.accounts.map(a=>[a.id,a.window_open])),old=JSON.stringify(S.muse);let next;try{next=await api('/api/studio/muse')}catch(e){return}
 if(JSON.stringify(next)===old)return;S.muse=next;
 const typing=document.activeElement?.closest?.('#f-madd,#f-mcfg,.mrow.edit');if(!S.museEdit&&!typing)rerender();museWatch();
 for(const a of S.muse.accounts)if(before.get(a.id)&&!a.window_open&&a.status==='needs_check')museCheck(a.id)}
async function museCheck(id){if(S.museChecking.has(id))return;S.museChecking.add(id);rerender();
 try{const a=await api(`/api/studio/muse/accounts/${id}/check`,{});toast(a.status==='logged_in'?`${a.name}: đã đăng nhập.`:`${a.name}: ${MST[a.status]?.[1]||a.status}.`)}catch(e){toast(e.message)}
 S.museChecking.delete(id);await loadMuse()}
function placeholder(title,crumb,text){return shell([['Tổng quan','/'],[crumb,'#']],`<div class="card"><h3>${title}</h3><p class="lead">${text}</p></div>`)}
function settingsPage(){return shell([['Tổng quan','/'],['Cài đặt','/settings']],`<div class="grid2"><form class="card" id="f-pass"><h3>Đổi mật khẩu</h3><p class="lead">Các phiên đăng nhập khác sẽ bị đăng xuất.</p>
 <label class="label" for="old">Mật khẩu hiện tại</label><input class="field" id="old" type="password" required autocomplete="current-password">
 <label class="label" for="new1">Mật khẩu mới</label><input class="field" id="new1" type="password" required minlength="6" autocomplete="new-password">
 <label class="label" for="new2">Nhập lại mật khẩu mới</label><input class="field" id="new2" type="password" required minlength="6" autocomplete="new-password">
 <p class="err" id="err" role="alert"></p><button class="btn primary" type="submit">Đổi mật khẩu</button></form>
 <div class="card"><h3>Về Studio</h3><p class="lead">Studio chạy trên máy của bạn, tách riêng khỏi trang giới thiệu cho khách.</p><dl class="kv"><dt>Địa chỉ Studio</dt><dd>${esc(location.host)}</dd><dt>Trang khách</dt><dd><a class="link" href="${siteUrl()}">${esc(siteUrl().replace(/^https?:\/\//,''))}</a></dd><dt>Viết kịch bản</dt><dd>Codex CLI (tài khoản ChatGPT trên máy)</dd><dt>Giọng đọc</dt><dd>macOS “Linh” hoặc voice tải lên</dd><dt>Dữ liệu</dt><dd><code>data/studio/</code></dd></dl><br><button class="btn danger" id="logout2">${ic('out')}Đăng xuất</button></div></div>`)}
function siteUrl(){return `${location.protocol}//${location.hostname.replace(/^studio\./,'')}${location.port?':'+location.port:''}/`}

// ---------- render ----------
function render(){
 const app=$('#app');app.className='';
 if(!S.auth.loggedIn){stopPoll();app.innerHTML=authView();document.title='Đăng nhập — Trung Anh Studio';return}
 const path=location.pathname.replace(/\/+$/,'')||'/';let html,title;
 const m=path.match(/^\/projects\/([a-f0-9]{12})$/);
 if(path==='/'){html=overview();title='Tổng quan'}
 else if(path==='/new'){html=newPage();title='Tạo video'}
 else if(path==='/projects'){html=projectsPage();title='Dự án'}
 else if(m){html=projectPage(m[1]);title=S.project?.name||'Dự án';if(!S.project||S.project.id!==m[1])loadProject(m[1])}
 else if(path==='/muse'){html=musePage();title='Tài khoản Muse'}
 else if(path==='/media'){html=placeholder('Nguồn media','Nguồn media','Thư viện ảnh, video, nhạc nền và SFX dùng chung cho các dự án. Sắp có.');title='Nguồn media'}
 else if(path==='/settings'){html=settingsPage();title='Cài đặt'}
 else if(path==='/help'){html=placeholder('Trợ giúp','Trợ giúp','1. Tạo video: điền tên, dán link sản phẩm, chọn độ dài, bấm Tạo video. Studio tự chạy 5 bước. 2. Nếu sàn chặn đọc link: nhập tên, giá, mô tả, tải ảnh ở bước 1 rồi bấm Chạy tiếp. 3. Muốn cảnh đẹp hơn: copy prompt Muse ở bước 2, tạo clip 10s trong Muse, tải lên ở bước 3, rồi chạy lại bước 3 và 5. 4. Sửa lời đọc ở bước 2 → chạy lại bước 4 và 5.');title='Trợ giúp'}
 else{html=shell([['Tổng quan','/'],['Không tìm thấy','#']],'<div class="empty">Trang không tồn tại.</div>');title='Không tìm thấy'}
 app.innerHTML=html;document.title=title+' — Trung Anh Studio';
 const name=$('#name');if(name)autosize(name);
}
function autosize(t){t.style.height='auto';t.style.height=t.scrollHeight+'px'}
function rerender(){const y=scrollY,f=document.activeElement?.id;render();scrollTo(0,y);if(f)document.getElementById(f)?.focus?.({preventScroll:true})}
function readDraft(){const d=S.draft;d.name=$('#name').value;d.product_url=$('#url').value.trim();d.notes=$('#notes').value;d.settings.tone=$('#tone').value;return d}
function refreshPreview(){const el=$('#preview');if(el&&S.draft)el.outerHTML=previewCard(S.draft)}
async function loadProjects(){S.projects=await api('/api/studio/projects')}
async function loadProject(id){try{if(!S.museAcc)S.museAcc=(await api('/api/studio/muse').catch(()=>({accounts:[]}))).accounts;S.project=await api('/api/studio/projects/'+id);S.dirty.clear();if(S.project.state.running){S.log=(await api(`/api/studio/projects/${id}/log`)).log;startPoll()}else S.log='';rerender();museProjWatch()}catch(e){toast(e.message)}}

// ---------- saving + running ----------
async function saveSettings(){const p=S.project;const v=await api('/api/studio/projects/'+p.id,{settings:p.settings,notes:$('#pnotes')?.value??p.notes,product_url:$('#purl')?.value.trim()??p.product_url});Object.assign(p,{settings:v.settings,notes:v.notes,product_url:v.product_url,updated:v.updated});S.dirty.delete('notes');S.dirty.delete('settings')}
async function saveProduct(){const p=S.project;await saveSettings();
 p.product=await api(`/api/studio/projects/${p.id}/product`,{name:$('#pname').value,brand:$('#pbrand').value,price:$('#pprice').value,old_price:$('#pold').value,description:$('#pdesc').value,specs:$('#pspecs').value,reviews:$('#previews').value,page_text:$('#ppaste').value});S.dirty.delete('product')}
async function saveScript(){const p=S.project;if(!p.script)return;
 p.script=await api(`/api/studio/projects/${p.id}/script`,{scenes:p.script.scenes.map((_,i)=>({voice:$('#v'+i).value,muse_prompt:$('#m'+i).value})),pros:$('#spros').value,cons:$('#scons').value,verdict:$('#sverdict').value,verdict_note:$('#snote').value,cta:$('#scta').value,hashtags:$('#stags').value.split(/\s+/).filter(Boolean),caption:$('#scap').value});S.dirty.delete('script')}
async function saveDirty(){if(S.dirty.has('product'))await saveProduct();if(S.dirty.has('script'))await saveScript();if(S.dirty.has('notes')||S.dirty.has('settings'))await saveSettings()}
async function runSteps(steps){const p=S.project;await saveDirty();await api(`/api/studio/projects/${p.id}/run`,{steps});S.log='';await loadProject(p.id);startPoll()}
function startPoll(){if(S.poll)return;S.poll=setInterval(poll,1500)}
function stopPoll(){clearInterval(S.poll);S.poll=null}
async function poll(){const p=S.project;if(!p||!location.pathname.endsWith(p.id))return stopPoll();
 try{const r=await api(`/api/studio/projects/${p.id}/log`);S.log=r.log;const before=JSON.stringify(p.state.stages);p.state=r.state;
  if(!r.state.running){stopPoll();const keep=S.dirty.size?null:p.id;await loadProjects();if(keep)return loadProject(keep);rerender();return}
  const pr=$('#progress');if(pr)pr.outerHTML=progressCard();const lb=$('#logbox');if(lb)lb.scrollTop=lb.scrollHeight;
  if(JSON.stringify(r.state.stages)!==before){for(const [k] of STAGES){const head=$(`#panel-${k} .step-head .status`);if(head)head.outerHTML=badge(r.state.stages[k])}const meta=$('.bar .meta');if(meta)meta.innerHTML=`<span class="spin"></span>Đang chạy: ${STAGES.find(s=>s[0]===r.state.current)?.[1]||'…'}`
   if(!S.dirty.size){const y=scrollY;await loadProject(p.id);scrollTo(0,y)}}
 }catch(e){stopPoll()}}

// ---------- events ----------
document.addEventListener('click',async e=>{
 const a=e.target.closest('a[data-go]');
 if(a&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey&&e.button===0){e.preventDefault();const href=a.getAttribute('href');if(href!=='#'){if(S.dirty.size&&!confirm('Có thay đổi chưa lưu. Rời trang?'))return;go(href)}return}
 const b=e.target.closest('button');if(!b)return;
 try{
  if(b.id==='toggle'){if(matchMedia('(max-width:900px)').matches){$('#shell').classList.toggle('open')}else{S.collapsed=!S.collapsed;localStorage.setItem('ta-side',S.collapsed?'1':'0');$('#shell').classList.toggle('collapsed',S.collapsed)}}
  if(b.id==='logout'||b.id==='logout2'){await api('/api/studio/logout',{});S.auth.loggedIn=false;history.replaceState({},'','/');render();toast('Đã đăng xuất.')}
  const d=S.project&&location.pathname.startsWith('/projects/')?S.project:S.draft;
  if(b.dataset.dur&&d){d.settings.duration=+b.dataset.dur;if(d===S.draft)readDraft();else{S.dirty.add('settings');await saveSettings();toast('Đã đổi độ dài. Chạy lại từ bước 2 để khớp.')}rerender()}
  if(b.dataset.aspect&&d){d.settings.aspect=b.dataset.aspect;if(d===S.draft){readDraft();refreshPreview()}}
  if(b.dataset.kind&&d){d.kind=b.dataset.kind}
  if((b.dataset.voice||b.dataset.pvoice)&&d){d.settings.voice=b.dataset.voice||b.dataset.pvoice;if(d===S.draft){readDraft();rerender()}else{S.dirty.add('settings');await saveSettings();rerender()}}
  if(b.id==='draft'||b.id==='create'){const d=readDraft();if(!d.name.trim()){$('#name').focus();throw Error('Hãy đặt tên dự án.')}busy(b,true,b.id==='create'?'Đang tạo…':'Đang lưu…');const p=await api('/api/studio/projects',{name:d.name,product_url:d.product_url,notes:d.notes,kind:d.kind,settings:d.settings});
   if(b.id==='create')await api(`/api/studio/projects/${p.id}/run`,{steps:STAGES.map(s=>s[0])});await loadProjects();
   if(b.id==='draft'){toast('Đã lưu nháp.');go('/projects')}else{toast('Đã tạo dự án. Studio đang chạy 5 bước…');go('/projects/'+p.id)}}
  if(b.dataset.save==='product'){busy(b,true,'Đang lưu…');await saveProduct();rerender();toast('Đã lưu sản phẩm.')}
  if(b.dataset.save==='script'){busy(b,true,'Đang lưu…');await saveScript();await saveSettings();rerender();toast('Đã lưu kịch bản. Chạy lại bước 4 và 5 để áp dụng.')}
  if(b.dataset.run){const keys=STAGES.map(s=>s[0]);let steps=b.dataset.run==='next'?keys.filter(k=>S.project.state.stages[k]!=='done'):b.dataset.run==='all-redo'?keys:[b.dataset.run];
   if(b.dataset.run==='all-redo'&&!confirm('Chạy lại cả 5 bước? Kịch bản sẽ được AI viết lại.'))return;
   busy(b,true,'Đang bắt đầu…');await runSteps(steps);toast('Đang chạy…')}
  if(b.id==='cancel'){await api(`/api/studio/projects/${S.project.id}/cancel`,{});stopPoll();await loadProject(S.project.id);toast('Đã dừng.')}
  if(b.dataset.mopen){busy(b,true,'Đang mở…');await api(`/api/studio/muse/accounts/${b.dataset.mopen}/open`,{});toast('Đã mở cửa sổ Chrome. Đăng nhập xong thì bấm “Xong, đóng cửa sổ”.');await loadMuse()}
  if(b.dataset.mclose){busy(b,true,'Đang đóng…');await api(`/api/studio/muse/accounts/${b.dataset.mclose}/close`,{});await loadMuse();museCheck(b.dataset.mclose)}
  if(b.dataset.mcheck){museCheck(b.dataset.mcheck)}
  if(b.dataset.medit!==undefined){S.museEdit=b.dataset.medit||null;rerender();if(S.museEdit)$('#me-name')?.focus()}
  if(b.dataset.mdel){const a=S.muse.accounts.find(x=>x.id===b.dataset.mdel);if(a&&confirm(`Xoá tài khoản "${a.name}"?\nHồ sơ Chrome (phiên đăng nhập) của tài khoản này sẽ bị xoá vĩnh viễn. Tài khoản Muse thật không bị ảnh hưởng.`)){busy(b,true,'');await api(`/api/studio/muse/accounts/${a.id}/delete`,{});toast('Đã xoá tài khoản.');await loadMuse()}}
  if(b.dataset.muse){const k=+b.dataset.muse,p=S.project,acc=$('#museacc')?.value;if(!acc)throw Error('Chọn tài khoản Muse đã đăng nhập.');localStorage.setItem('ta-museacc',acc);
   const prompt=p.script?.scenes[k-1]?.muse_prompt||'';if(prompt)await navigator.clipboard.writeText(prompt).catch(()=>{});busy(b,true,'Đang mở…');
   const r=await api(`/api/studio/projects/${p.id}/muse`,{account:acc,scene:k});p.muse_wait=[...(p.muse_wait||[]).filter(x=>x!==k),k];
   toast(`${prompt?'Đã copy prompt cảnh '+k+'. ':''}${r.already_open?'Chuyển sang cửa sổ Muse đang mở':'Cửa sổ Muse đang mở'}: dán prompt, tạo video rồi bấm tải về.`);const el=$('#panel-shots');if(el)el.outerHTML=shotsPanel();museProjWatch()}
  if(b.dataset.museoff){const p=S.project;p.muse_wait=(await api(`/api/studio/projects/${p.id}/muse`,{scene:+b.dataset.museoff,cancel:true})).muse_wait;const el=$('#panel-shots');if(el)el.outerHTML=shotsPanel();museProjWatch()}
  if(b.dataset.copy){const el=$('#'+b.dataset.copy);await navigator.clipboard.writeText(el.value);toast('Đã copy.')}
  if(b.dataset.rmimg){S.project.product=await api(`/api/studio/projects/${S.project.id}/product`,{images:S.project.product.images.filter(x=>x!==b.dataset.rmimg)});rerender()}
  if(b.dataset.rmscene){await api(`/api/studio/projects/${S.project.id}/remove`,{kind:'scene',index:+b.dataset.rmscene});await loadProject(S.project.id)}
  if(b.dataset.rmbgm!==undefined){await api(`/api/studio/projects/${S.project.id}/remove`,{kind:'bgm'});await loadProject(S.project.id)}
  if(b.id==='del'&&confirm(`Xoá dự án "${S.project.name}"?\nDự án được chuyển vào data/studio/trash, có thể lấy lại bằng tay.`)){busy(b,true,'Đang xoá…');await api('/api/studio/projects/'+S.project.id+'/delete',{});await loadProjects();go('/projects');toast('Đã chuyển dự án vào thùng rác.')}
 }catch(err){toast(err.message);busy(b,false)}});
document.addEventListener('change',async e=>{const t=e.target;
 if(t.id==='tone'){const d=location.pathname.startsWith('/projects/')?S.project:S.draft;if(!d)return;d.settings.tone=t.value;if(d===S.draft){readDraft();refreshPreview()}else{S.dirty.add('settings');await saveSettings().catch(x=>toast(x.message))}}
 if(t.dataset.up&&t.files?.length){const p=S.project,label=t.closest('label');try{label?.classList.add('loading');for(const f of t.files)await upload(p.id,t.dataset.up,f,t.dataset.i);toast('Đã tải lên.');await saveDirty();await loadProject(p.id)}catch(x){toast(x.message);label?.classList.remove('loading')}}});
document.addEventListener('input',e=>{const t=e.target;
 if(t.id==='q'){S.query=t.value;if(location.pathname!=='/projects'){history.pushState({},'','/projects');S.project=null;render();const q=$('#q');q.focus();q.setSelectionRange(q.value.length,q.value.length)}else{const pos=t.selectionStart;render();const q=$('#q');q.focus();q.setSelectionRange(pos,pos)}}
 if(t.dataset.dirty)S.dirty.add(t.dataset.dirty);
 if(['name','url','notes'].includes(t.id)&&S.draft){readDraft();if(t.id==='name')autosize(t);if(t.id==='notes')$('#count').textContent=t.value.length+'/20000';else refreshPreview()}});
document.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){const q=$('#q');if(q){e.preventDefault();q.focus();q.select()}}if(e.key==='Enter'&&e.target.id==='name')e.preventDefault()});
document.addEventListener('submit',async e=>{e.preventDefault();const f=e.target,btn=f.querySelector('button[type=submit]'),err=$('#err');
 try{
  if(f.id==='f-auth'){const setup=!S.auth.configured,pw=$('#pw').value;if(setup&&pw!==$('#pw2').value)throw Error('Hai mật khẩu chưa khớp.');busy(btn,true,'Đang kiểm tra…');await api(setup?'/api/studio/setup':'/api/studio/login',{password:pw});S.auth={configured:true,loggedIn:true};await loadProjects();render();toast(setup?'Đã tạo mật khẩu Studio.':'Chào mừng trở lại!')}
  if(f.id==='f-mcfg'){busy(btn,true,'Đang lưu…');S.muse.config=await api('/api/studio/muse/config',{url:$('#murl').value.trim()});toast('Đã lưu link Muse.');rerender()}
  if(f.id==='f-madd'){busy(btn,true,'Đang thêm…');await api('/api/studio/muse/accounts',{name:$('#ma-name').value,note:$('#ma-note').value});toast('Đã thêm tài khoản. Bấm Đăng nhập để mở cửa sổ Chrome.');await loadMuse()}
  if(f.dataset.maccount){busy(btn,true,'Đang lưu…');await api(`/api/studio/muse/accounts/${f.dataset.maccount}`,{name:$('#me-name').value,note:$('#me-note').value});S.museEdit=null;toast('Đã lưu.');await loadMuse()}
  if(f.id==='f-pass'){if($('#new1').value!==$('#new2').value)throw Error('Hai mật khẩu mới chưa khớp.');busy(btn,true,'Đang đổi…');await api('/api/studio/password',{old:$('#old').value,new:$('#new1').value});f.reset();busy(btn,false);err.textContent='';toast('Đã đổi mật khẩu.')}
 }catch(x){if(err)err.textContent=x.message;else toast(x.message);busy(btn,false)}});
window.addEventListener('popstate',()=>{stopPoll();S.draft=null;S.project=null;S.dirty.clear();render()});
window.addEventListener('beforeunload',e=>{if(S.dirty.size){e.preventDefault();e.returnValue=''}});

(async()=>{try{S.auth=await api('/api/studio/auth');if(S.auth.loggedIn)await loadProjects();render()}catch(e){$('#app').innerHTML=`<main class="auth"><div class="card"><h1>Không kết nối được Studio</h1><p>${esc(e.message)}</p><button class="btn primary" onclick="location.reload()">Thử lại</button></div></main>`}})();
