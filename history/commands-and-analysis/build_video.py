from pathlib import Path
import json

P=Path(__file__).resolve().parents[1]/'outputs/srt-hyperframes'
font='\n'.join(f"@font-face{{font-family:'Be Vietnam Pro';font-style:normal;font-weight:{w};src:url('assets/fonts/be-vietnam-{i}.ttf')}}" for i,w in enumerate([400,500,600,700,800]))
css=font+'''
*{box-sizing:border-box}body,h1,h2,h3,p{margin:0}#root{position:absolute;inset:0;font-family:'Be Vietnam Pro',sans-serif;color:#F5F8FF} .stage{position:absolute;inset:0;overflow:hidden;background:transparent}
.grid{display:none;position:absolute;inset:0;background-image:linear-gradient(#ffffff09 1px,transparent 1px),linear-gradient(90deg,#ffffff09 1px,transparent 1px);background-size:48px 48px;opacity:.8;pointer-events:none}
.canvas{position:absolute;inset:0}.eyebrow{font-size:15px;font-weight:700;letter-spacing:2.5px;color:#A8BBDF}.title{font-size:36px;font-weight:800;line-height:1.3;letter-spacing:-1.4px}.sub{font-size:18px;line-height:1.6;color:#B8C8E5}.muted{color:#B8C8E5}.green{color:#4ADE80}.red{color:#FF8193}.blue{color:#85B2FF}.card{background:#0F1E3DF2;border:1px solid #ffffff20;border-radius:16px;box-shadow:0 24px 60px #00000050}.pill{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:10px 18px;border-radius:40px;font-size:17px;font-weight:600;background:#182C51;border:1px solid #ffffff26}.danger{background:#E11D481B;border-color:#E11D4880;color:#FF9AAC}.success{background:#22C55E1D;border-color:#22C55E70;color:#67EB9A}.button{display:inline-flex;align-items:center;justify-content:center;background:#2563EB;border:1px solid #6194FF;border-radius:10px;padding:13px 24px;font-size:19px;font-weight:700;color:white}.button.redbtn{background:#D9232E;border-color:#FA6770}.small{font-size:15px;line-height:1.55;color:#B8C8E5}.field{border:1px solid #ffffff21;border-radius:9px;background:#08152D;padding:13px 16px;font-size:19px}.label{font-size:16px;color:#B8C8E5;margin-bottom:10px}.badge{font-size:15px;font-weight:700;padding:7px 13px;border-radius:7px;display:inline-block}.num{font-variant-numeric:tabular-nums;white-space:nowrap}.browser{position:absolute;left:80px;top:141px;width:1120px;height:486px}.bar{height:49px;border-bottom:1px solid #ffffff15;display:flex;align-items:center;padding:0 24px;gap:9px;font-size:14px;color:#BBCBE6}.dot{width:8px;height:8px;border-radius:50%;background:#45608C}.address{margin-left:18px;letter-spacing:.2px}.step{display:inline-flex;width:29px;height:29px;align-items:center;justify-content:center;background:#2563EB;border-radius:9px;margin-right:9px;font-size:15px;color:white;font-weight:800}.cursor{position:absolute;left:0;top:0;width:35px;height:42px;z-index:30;filter:drop-shadow(0 3px 3px #0009);pointer-events:none}.ring{position:absolute;width:54px;height:54px;left:-27px;top:-27px;border:2px solid #9DC4FF;border-radius:50%;z-index:29;pointer-events:none}.toast{position:absolute;top:562px;left:430px;width:740px;padding:14px 18px;border-radius:12px;background:#103B34;border:1px solid #51D793;color:#A2F6C4;box-shadow:0 0 30px #22C55E20;font-size:18px;font-weight:700;text-align:center;z-index:25}.logo{object-fit:contain}.footerline{position:absolute;left:80px;right:80px;bottom:42px;display:flex;justify-content:space-between;color:#8CA3CA;font-size:13px}.rule{width:48px;height:4px;border-radius:3px;background:#E11D48;margin-bottom:18px}
'''

cursor=lambda n:f'''<svg id="{n}-cursor" class="cursor" viewBox="0 0 24 28" data-layout-ignore><path d="M2 1L2 22L8 17L13 27L17 25L12 16L21 16Z" fill="white" stroke="#111827" stroke-width="1.5" stroke-linejoin="round"/></svg><div id="{n}-ring" class="ring" data-layout-ignore></div>'''
helpers='''
function enter(sel,at,d=.5,extra={}){tl.fromTo(sel,{opacity:0,y:16,...extra},{opacity:1,y:0,duration:d,ease:'power3.out',...Object.fromEntries(Object.keys(extra).map(k=>[k,k==='scale'?1:0]))},at)}
function pop(sel,at){tl.fromTo(sel,{scale:0,opacity:0},{scale:1,opacity:1,duration:.36,ease:'back.out(1.7)'},at)}
function point(sel){const el=document.querySelector(sel);let x=el.offsetWidth/2,y=el.offsetHeight/2;for(let e=el;e;e=e.offsetParent){x+=e.offsetLeft;y+=e.offsetTop;}return{x,y};} function moveTarget(sel,t){const p=point(sel);move(p.x,p.y,t)} function clickTarget(sel,t){const p=point(sel);click(sel,p.x,p.y,t)} function move(x,y,t){tl.to('#ID-cursor',{x,y,duration:.55,ease:'power2.inOut'},t)}
function click(sel,x,y,t){tl.fromTo(sel,{scale:1},{scale:.95,duration:.075,repeat:1,yoyo:true,ease:'power2.out'},t);tl.fromTo('#ID-ring',{x,y,opacity:.9,scale:.25},{opacity:0,scale:1.2,duration:.45,ease:'power2.out'},t)}
'''

def scene(n,dur,markup,anim,entry=True,exit=True):
    helper=helpers.replace('ID',n)
    transition=("tl.fromTo('#"+n+"-canvas',{scale:.94,opacity:0,filter:'blur(10px)'},{scale:1,opacity:1,filter:'blur(0px)',duration:.35,ease:'power3.out'},0);" if entry else '')
    if exit: transition+=f"tl.to('#{n}-canvas',{{scale:1.06,opacity:0,filter:'blur(10px)',duration:.35,ease:'power2.in'}},{dur-.35});"
    text=f'''<template><style>{css}</style><div id="root" data-composition-id="{n}" data-duration="{dur}" data-width="1280" data-height="720"><div class="stage"><div class="grid" data-layout-ignore></div><div class="canvas" id="{n}-canvas">{markup}</div></div></div><script>(()=>{{const tl=gsap.timeline({{paused:true}});{helper}{transition}{anim}window.__timelines['{n}']=tl;}})();</script></template>'''
    (P/'compositions'/f'{n}.html').write_text(text,encoding='utf-8')

# 01 — opening warning, two physical cards.
scene('hook',4.85,'''
<div style="position:absolute;left:100px;top:145px;width:630px">
 <div class="pill danger" id="hook-pill">MỖI THÁNG 2 ĐỢT</div><h1 id="hook-title" style="font-size:54px;line-height:1.22;letter-spacing:-2px;margin-top:27px">Đăng ký<br>nạp tiền...</h1>
 <h2 id="hook-payoff" style="font-size:35px;line-height:1.4;letter-spacing:-1px;margin-top:24px">...đừng để bị khóa<br><span class="red">tháng mới!</span></h2>
</div>
<div id="hook-calendar" class="card" style="position:absolute;left:790px;top:194px;width:338px;padding:30px;background:#F0F4FC;color:#13284D">
 <div style="font-size:15px;font-weight:700;letter-spacing:2px">LỊCH NẠP HẰNG THÁNG</div><div style="font-size:68px;font-weight:800;margin:16px 0">02 <span style="font-size:24px">đợt</span></div><div style="border-top:1px solid #CBD5E1;padding-top:17px;font-size:18px;line-height:1.6">Đăng ký trước ngày nạp<br>Chủ động cho tháng mới</div>
</div>
<div id="hook-note" style="position:absolute;left:773px;top:112px;width:355px;background:#FFE5A3;color:#49330B;border-radius:10px;padding:20px 23px;font-size:20px;font-weight:700;line-height:1.5;box-shadow:0 12px 28px #0004">Quên đăng ký trước ngày nạp<br>= Tự khóa đợt!</div>
<div id="hook-warning" class="card" style="position:absolute;left:741px;top:483px;width:407px;padding:20px 24px;border-color:#E11D4866;font-size:21px;line-height:1.55"><span class="red">5 ngày cuối tháng:</span><br>Nộp bill truy thu đúng hạn</div>
<div class="footerline"><span>SRT ĐÔNG BẮC · HƯỚNG DẪN NỘI BỘ</span><span>ĐĂNG KÝ NẠP TIỀN ĐĂNG TIN</span></div>
''', '''
tl.fromTo('#hook-title',{opacity:1,y:20},{opacity:1,y:0,duration:.55,ease:'power3.out'},0);tl.fromTo('#hook-calendar',{opacity:0,y:35,rotation:7},{opacity:1,y:0,rotation:3,duration:.65,ease:'power3.out'},.15);tl.fromTo('#hook-note',{opacity:0,y:-20,rotation:-5},{opacity:1,y:0,rotation:-2,duration:.5,ease:'power3.out'},.45);enter('#hook-payoff',1.8,.55);tl.fromTo('#hook-warning',{opacity:0,y:24,rotation:0},{opacity:1,y:0,rotation:-3,duration:.5,ease:'power3.out'},2.05);
''',entry=False)

# 02 — authentic mark, system entry.
scene('brand',3.85,'''
<div id="brand-ring-a" style="position:absolute;left:440px;top:108px;width:400px;height:400px;border:1px solid #528DFF80;border-radius:50%" data-layout-ignore></div>
<div id="brand-ring-b" style="position:absolute;left:440px;top:108px;width:400px;height:400px;border:1px solid #528DFF60;border-radius:50%" data-layout-ignore></div>
<div id="brand-mark" style="position:absolute;left:420px;top:170px;width:440px;height:184px;background:#F3F7FF;border-radius:22px;padding:23px 35px;box-shadow:0 18px 80px #2355AC30"><img class="logo" src="assets/logo-srt.png" style="width:370px;height:138px"></div>
<div id="brand-pill1" class="pill" style="position:absolute;left:190px;top:167px">mkt.onefest.vn</div><div id="brand-pill2" class="pill" style="position:absolute;left:871px;top:190px">batdongsan.com.vn</div>
<div id="brand-pill3" class="pill" style="position:absolute;left:208px;top:341px">Mỗi tháng 2 đợt</div><div id="brand-pill4" class="pill success" style="position:absolute;left:906px;top:346px">Hỗ trợ 50%</div>
<div id="brand-entry" style="position:absolute;left:370px;top:400px;width:540px;text-align:center"><h2 class="title" data-var-text="system">mkt.onefest.vn</h2><div class="button" id="brand-nav" style="margin-top:25px;width:540px">3. Đăng ký nạp tiền đăng tin <span style="margin-left:20px">↗</span></div></div>
<p class="small" style="position:absolute;top:608px;left:300px;width:680px;text-align:center">Một hệ thống · Đăng ký nạp tiền & xác nhận truy thu</p>
'''+cursor('brand'),'''
enter('#brand-mark',.12,.55,{scale:.8});['#brand-pill1','#brand-pill2','#brand-pill3','#brand-pill4'].forEach((s,i)=>{enter(s,.35+i*.08);tl.to(s,{y:i%2?6:-6,duration:1.1,ease:'sine.inOut',repeat:1,yoyo:true},1)});['a','b'].forEach((s,i)=>tl.fromTo('#brand-ring-'+s,{scale:.6,opacity:.6},{scale:1.4,opacity:0,duration:1.6,ease:'power2.out'},.15+i*.35));enter('#brand-entry',.6);tl.fromTo('#brand-cursor',{x:1080,y:590,opacity:0},{opacity:1,duration:.2},1.6);moveTarget('#brand-nav',1.8);clickTarget('#brand-nav',2.5);
''')

# 03 — readable form replaces itself with amount calculator.
scene('register',11.35,'''
<div style="position:absolute;left:100px;top:66px"><div class="eyebrow">PHẦN 1 · ĐĂNG KÝ NẠP TIỀN</div><h2 class="title" style="margin-top:10px">6 bước cho một đợt nạp.</h2></div>
<div class="browser card"><div class="bar"><span class="dot"></span><span class="dot"></span><span class="dot"></span><span class="address">mkt.onefest.vn · Mục 3: Đăng ký nạp tiền đăng tin</span><span style="margin-left:auto;color:#8AB5FF">DB0123</span></div>
<div id="register-form" style="padding:27px 30px">
 <div id="register-f1" class="card" style="padding:18px 22px;margin-bottom:15px;display:flex;align-items:center;gap:24px"><div style="width:245px;font-size:19px;font-weight:700"><span class="step">1</span>Đăng nhập</div><div class="field" style="width:240px">Mã NV: DB0123</div><div class="field" style="width:180px">PIN: ••••••</div><span class="small" style="width:228px">Dùng chung trang<br>Nghiệm thu</span></div>
 <div id="register-f2" class="card" style="padding:18px 22px;margin-bottom:15px;display:flex;align-items:center;gap:24px"><div style="width:245px;font-size:19px;font-weight:700"><span class="step">2</span>Tháng & Khối KD</div><div id="register-month" class="field" style="width:240px;border-color:#6194FF">Tháng hiện tại ▾</div><div class="field" style="width:260px">Khối Đông Bắc ▾</div></div>
 <div id="register-f3" class="card" style="padding:18px 22px;display:flex;align-items:center;gap:24px"><div style="width:245px;font-size:19px;font-weight:700"><span class="step">3</span>Email BĐS</div><div><div class="field" style="width:530px">db0123@batdongsan.com.vn <span class="green" style="float:right">▣ Đã khóa</span></div><div class="small" style="margin-top:8px">Cần đổi email? Liên hệ Phòng Marketing.</div></div></div>
 <p class="small" style="margin-top:16px">Chọn tháng hiện tại hoặc tháng sau theo đợt đăng ký.</p>
</div>
<div id="register-calc" style="position:absolute;left:30px;right:30px;top:73px">
 <div style="display:flex;justify-content:space-between;align-items:center"><h3 style="font-size:23px"><span class="step">4</span>Chọn số tiền nạp từng đợt</h3><span id="register-loaded" class="badge success">✓ Đã nạp</span></div>
 <div style="display:flex;gap:13px;margin:23px 0 14px"><div class="field" style="flex:1;text-align:center">Không nạp</div><div class="field" style="flex:1;text-align:center">1.000.000</div><div class="field" id="register-amount" style="flex:1;text-align:center;font-weight:700">2.000.000</div><div class="field" style="flex:1;text-align:center">3.000.000</div></div>
 <p class="small">Chẵn theo triệu · Tổng 2 đợt tối đa 5.000.000đ/tháng</p>
 <div style="display:flex;gap:17px;margin-top:22px"><div class="card" style="flex:1;padding:19px"><div class="label">Tổng nạp cả tháng</div><div class="num" id="register-total" style="font-size:30px;font-weight:800">0đ</div></div><div class="card" style="flex:1;padding:19px;border-color:#22C55E55"><div class="label">Công ty hỗ trợ · 50%</div><div class="num green" id="register-support" style="font-size:30px;font-weight:800">0đ</div></div><div class="card" style="flex:1;padding:19px;border-color:#EF444455"><div class="label">Truy thu · Bạn chi trả</div><div class="num red" id="register-due" style="font-size:30px;font-weight:800">0đ</div></div></div>
 <div id="register-sendrow" style="display:flex;align-items:center;gap:24px;margin-top:23px"><div id="register-send" class="button"><span class="step" style="background:#ffffff25">5</span>Gửi đăng ký</div><div class="small"><b style="color:white">6 · Xem trạng thái trong Lịch sử của tôi</b><br>Trước ngày nạp: sửa bằng “Lưu thay đổi”.</div></div>
</div></div>
<div class="footerline"><span>CHỌN MỨC NẠP → XEM HỖ TRỢ → GỬI ĐĂNG KÝ</span><span>01 / 02</span></div>
'''+cursor('register'),'''
['#register-f1','#register-f2','#register-f3'].forEach((s,i)=>enter(s,.3+i*.35,.5));tl.fromTo('#register-cursor',{x:1080,y:550,opacity:0},{opacity:1,duration:.2},1);moveTarget('#register-month',1.4);clickTarget('#register-month',2.05);tl.to('#register-form',{opacity:0,y:-10,duration:.3},4.15);enter('#register-calc',4.5,.4);moveTarget('#register-amount',4.65);clickTarget('#register-amount',5.3);tl.to('#register-amount',{backgroundColor:'#2563EB',borderColor:'#85B2FF',duration:.15},5.3);
const money={v:0};tl.fromTo(money,{v:0},{v:2000000,duration:1.25,ease:'power2.out',onUpdate:()=>{document.querySelector('#register-total').textContent=Math.round(money.v).toLocaleString('vi-VN')+'đ';document.querySelector('#register-support').textContent=Math.round(money.v/2).toLocaleString('vi-VN')+'đ';document.querySelector('#register-due').textContent=Math.round(money.v/2).toLocaleString('vi-VN')+'đ';}},5.3);
enter('#register-sendrow',8.1,.35);moveTarget('#register-send',8.3);clickTarget('#register-send',9);pop('#register-loaded',9.25);
''')

# 04 — history, QR transfer details, bill unlock.
scene('repay',12.35,'''
<div style="position:absolute;left:100px;top:65px"><div class="eyebrow">PHẦN 2 · NỘP TRUY THU</div><h2 class="title" style="margin-top:10px">Gửi bill để mở khóa tháng mới.</h2></div>
<div class="browser card"><div class="bar"><span class="dot"></span><span class="dot"></span><span class="dot"></span><span class="address">mkt.onefest.vn · Lịch sử của tôi</span></div>
 <div id="repay-history" style="padding:28px 30px"><div id="repay-alert" class="danger" style="padding:14px 20px;border:1px solid #EF444466;border-radius:10px;font-size:20px">Mở trong 5 ngày cuối tháng · VD: 26/11 – 30/11</div>
 <h3 style="margin-top:34px;font-size:22px"><span class="step">1</span>Chọn tháng cần nộp</h3><div class="card" style="margin-top:23px;padding:25px;display:flex;align-items:center;gap:25px"><div><div class="small">THÁNG ĐĂNG KÝ</div><div style="font-size:25px;font-weight:700;margin-top:6px">Tháng 11</div></div><div style="margin-left:auto"><div class="small">TRUY THU</div><div class="num red" style="font-size:25px;font-weight:700;margin-top:6px">1.000.000đ</div></div><div class="badge danger">Chưa nộp truy thu</div><div id="repay-open" class="button redbtn"><span class="step" style="background:#ffffff20">2</span>Nộp truy thu</div></div></div>
 <div id="repay-qr" style="position:absolute;left:30px;top:69px;right:30px;display:flex;gap:30px"><div class="card" style="width:290px;flex:none;padding:20px;text-align:center;background:#F5F8FF;color:#173873"><div style="font-size:22px;font-weight:800;margin-bottom:12px">VietinBank</div><img src="assets/payment-qr.svg" style="width:228px;height:228px;image-rendering:pixelated"><div style="font-size:14px;margin-top:10px;color:#31466A">Quét mã để chuyển khoản</div></div><div style="flex:1;padding-top:3px"><h3 style="font-size:22px;margin-bottom:21px"><span class="step">3</span>Chuyển khoản truy thu</h3><div class="label">Số tài khoản</div><div class="num" style="font-size:30px;font-weight:800;margin-top:-5px;margin-bottom:15px">103882948478</div><div class="label">Chủ tài khoản</div><div style="font-size:23px;font-weight:700;margin-top:-5px;margin-bottom:19px">TRAN THI THANH THUY</div><div class="label">Nội dung chuyển khoản</div><div class="field" style="display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:18px;padding:11px 12px"><b>Truy thu dang tin T11 DB0123</b><span id="repay-copy" class="button" style="font-size:16px;padding:9px 12px">Sao chép</span></div><p class="small" style="margin-top:12px">Thay T11 = tháng nộp · DB0123 = Mã NV</p></div></div>
 <div id="repay-bill" style="position:absolute;left:30px;top:71px;right:30px"><div style="display:flex;gap:28px"><div class="card" style="width:340px;padding:20px"><h3 style="font-size:20px"><span class="step">4</span>Đính kèm ảnh bill</h3><div style="margin-top:16px;background:#F5F8FF;border-radius:10px;padding:18px;color:#142C51;text-align:center"><div style="color:#169654;font-size:29px">✓</div><b style="font-size:16px">GIAO DỊCH THÀNH CÔNG</b><div class="num" style="font-size:27px;font-weight:800;margin-top:11px">1.000.000đ</div><p style="font-size:12px;line-height:1.5;margin-top:9px">103882948478<br>TRAN THI THANH THUY</p></div><div class="small" style="margin-top:10px">bill-truy-thu-T11.jpg ✓</div></div><div style="flex:1;padding-top:13px"><h3 style="font-size:24px">Xác nhận đã nộp truy thu</h3><p class="sub" style="margin-top:13px">Đính kèm bill đúng giao dịch,<br>sau đó gửi xác nhận.</p><div id="repay-send" class="button" style="margin-top:24px;font-size:19px"><span class="step" style="background:#ffffff20">5</span>Gửi bill xác nhận đã nộp</div><div id="repay-status" class="badge success" style="margin-top:23px">✓ Đã gửi bill, chờ kế toán xác nhận</div><p id="repay-accounting" class="small" style="margin-top:14px">Kế toán kiểm tra → xác nhận “Đã truy thu”</p></div></div></div>
</div>
<div id="repay-copied" class="toast">✓ Đã sao chép nội dung chuyển khoản</div><div id="repay-unlock" class="toast">✓ Đã mở khóa đăng ký tháng mới!</div>
<div class="footerline"><span>CHUYỂN KHOẢN ĐÚNG NỘI DUNG · GỬI BILL ĐÚNG HẠN</span><span>02 / 02</span></div>
'''+cursor('repay'),'''
enter('#repay-history',.25,.4);tl.fromTo('#repay-alert',{backgroundColor:'#E11D481B'},{backgroundColor:'#E11D4838',duration:.7,repeat:2,yoyo:true},.5);tl.fromTo('#repay-cursor',{x:1100,y:550,opacity:0},{opacity:1,duration:.2},.8);moveTarget('#repay-open',1.35);clickTarget('#repay-open',2.1);tl.to('#repay-history',{opacity:0,duration:.25},2.7);enter('#repay-qr',3,.5,{x:32});moveTarget('#repay-copy',3.85);clickTarget('#repay-copy',4.55);enter('#repay-copied',4.65,.3);tl.to('#repay-copied',{opacity:0,y:-20,duration:.25},6.8);tl.to('#repay-qr',{opacity:0,x:-24,duration:.3},7.2);enter('#repay-bill',7.5,.45);moveTarget('#repay-send',8.55);clickTarget('#repay-send',9.3);pop('#repay-status',9.5);enter('#repay-accounting',9.65,.3);enter('#repay-unlock',9.65,.4);tl.to('#repay-cursor',{opacity:0,duration:.2},10.1);
''')

# 05 — table and non-negotiable deadlines.
rows=''.join(f'<tr id="rules-row{i}"><td>{v}.000.000đ</td><td class="green">{(v*500000):,}đ</td><td class="red">{(v*500000):,}đ</td></tr>'.replace(',','.') for i,v in enumerate(range(1,6)))
rules='''<div id="rules-left" class="card" data-hold="reading" style="position:absolute;left:80px;top:176px;width:610px;padding:25px 24px"><h3 style="font-size:23px">Bảng mức truy thu</h3><p class="small" style="margin-top:7px">Công ty hỗ trợ 50% · Tối đa 5 triệu/tháng</p><table style="width:100%;border-collapse:collapse;margin-top:23px;font-size:18px;font-variant-numeric:tabular-nums"><thead><tr style="color:#B8C8E5;font-size:14px;text-align:left"><th>TỔNG NẠP</th><th>HỖ TRỢ 50%</th><th>TRUY THU</th></tr></thead><tbody>'''+rows+'''</tbody></table></div>
<div id="rules-right" class="card" style="position:absolute;left:716px;top:176px;width:484px;padding:26px;border-color:#E11D4866"><h3 style="font-size:23px">3 lưu ý quan trọng</h3><div class="rule-note" id="rules-note1"><span class="red">01</span><div>Chưa gửi bill tháng trước<br>→ <b class="red">Khóa đăng ký tháng mới</b></div></div><div class="rule-note" id="rules-note2"><span class="red">02</span><div>Bill sai, Kế toán trả lại<br>→ Bấm <b>“Gửi lại bill”</b></div></div><div class="rule-note" id="rules-note3"><span class="red">03</span><div>Đợt đã khóa / nạp ngày khác<br>→ Liên hệ <b>Phòng Marketing /<br>Giám đốc Kinh doanh</b></div></div></div>'''
css+='''table th{padding-bottom:14px}table td{padding:14px 0;border-top:1px solid #ffffff13;font-weight:600}.rule-note{display:flex;gap:17px;padding-top:22px;margin-top:18px;border-top:1px solid #ffffff16;font-size:18px;line-height:1.6}.rule-note>span{font-weight:800;font-size:16px;padding-top:4px}'''
scene('rules',5.35,'''<div style="position:absolute;left:100px;top:65px"><div class="eyebrow">GHI NHỚ TRƯỚC KHI ĐĂNG KÝ</div><h2 class="title" style="margin-top:10px">Rõ mức tiền. Đúng thời hạn.</h2></div>'''+rules+'''<div class="footerline"><span>HỖ TRỢ 50% · TRUY THU 50%</span><span>SRT ĐÔNG BẮC</span></div>''','''enter('#rules-left',.15,.5,{x:-40});enter('#rules-right',.22,.5,{x:40});tl.fromTo('tbody tr',{opacity:0,y:16},{opacity:1,y:0,duration:.4,stagger:.05,ease:'power3.out'},.5);['#rules-note1','#rules-note2','#rules-note3'].forEach((s,i)=>enter(s,.55+i*.2,.4));''')

# 06 — previous cards recede, brand closes.
scene('outro',4,'''<div id="outro-backdrop" style="position:absolute;inset:0;opacity:.15;filter:blur(6px)" data-layout-ignore>'''+rules.replace('id="rules-','id="outro-old-')+'''</div><div id="outro-content" style="position:absolute;inset:0;text-align:center"><div id="outro-mark" style="position:absolute;left:480px;top:85px;width:320px;height:127px;background:#F3F7FF;border-radius:16px;padding:17px 25px"><img class="logo" src="assets/logo-srt.png" style="width:270px;height:95px"></div><h1 style="position:absolute;left:120px;right:120px;top:264px;font-size:52px;line-height:1.45;letter-spacing:-1.7px"><span id="outro-line1" style="display:block">Đăng ký đúng đợt.</span><span id="outro-line2" style="display:block">Nộp bill <span class="red">đúng hạn.</span></span></h1><div id="outro-cta" class="pill" style="position:absolute;left:470px;top:465px;width:340px;font-size:26px;background:#2563EB;border-color:#6FA0FF;padding:15px 25px" data-var-text="system">mkt.onefest.vn ↗</div><p id="outro-credit" class="sub" style="position:absolute;left:200px;right:200px;top:587px;font-size:17px">Phòng Marketing & Kế toán · SRT Đông Bắc</p></div>''','''tl.fromTo('#outro-backdrop',{scale:1},{scale:.93,duration:.7,ease:'power3.out'},0);enter('#outro-mark',.15,.5,{scale:.85});enter('#outro-line1',.35,.5);enter('#outro-line2',.55,.5);enter('#outro-cta',.8,.5);enter('#outro-credit',1,.4);''',exit=False)

hosts='\n'.join(f'<div id="{n}" class="clip" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{start}" data-duration="{dur}" data-width="1280" data-height="720" data-track-index="{i%2}" data-track-kind="graphics" style="position:absolute;inset:0;z-index:{i+1}"></div>' for i,(n,start,dur) in enumerate([('hook',0,4.85),('brand',4.5,3.85),('register',8,11.35),('repay',19,12.35),('rules',31,5.35),('outro',36,4)]))
index='''<!doctype html><html lang="vi" data-composition-variables='[{"id":"system","type":"string","label":"Hệ thống","default":"mkt.onefest.vn"},{"id":"brand-red","type":"color","label":"SRT Red","default":"#E11D48"}]'><head><meta charset="utf-8"><meta name="viewport" content="width=1280,height=720"><title>SRT Đông Bắc · Đăng ký nạp tiền</title><script src="assets/vendor/gsap.min.js"></script><style>html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:radial-gradient(ellipse at 75% 42%,#13316e70,transparent 55%),linear-gradient(135deg,#060D1F,#0B1A3C)}body::before{content:"";position:absolute;inset:0;background-image:linear-gradient(#ffffff09 1px,transparent 1px),linear-gradient(90deg,#ffffff09 1px,transparent 1px);background-size:48px 48px}#root{position:absolute;inset:0}.clip{position:absolute;inset:0}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="40" data-width="1280" data-height="720" data-fps="30">'''+hosts+'''</div><script>window.__timelines=window.__timelines||{};const tl=gsap.timeline({paused:true});tl.to({v:0},{v:1,duration:40,ease:'none'},0);window.__timelines['main']=tl;</script></body></html>'''
(P/'index.html').write_text(index,encoding='utf-8')
spec='''# SRT Đông Bắc — Design and frame specification

Output: 1280×720, 16:9, 30 fps, 1,200 frames, exactly 40 seconds.
Creative source: user's supplied six-scene storyboard, preserved without alternative story pitches.
Medium: internal SaaS tutorial with authored UI mockups, authentic existing SRT logo.
Palette: #060D1F → #0B1A3C, 48px grid at 4% white, navy #13316E, red #E11D48, CTA #2563EB, success #22C55E.
Typography: locally embedded Be Vietnam Pro 400–800. Main titles 36–54px; form 18–23px; notes 15–18px. All amounts use tabular numerals.
Cards: 16px radius, #0F1E3D at 95%, white 12% stroke, 24px/60px deep shadow.
Transitions: 0.35-second overlapping zoom, 10px blur, cross dissolve, power3.out arrival. UI rows 0.05–0.06s stagger, clicks 0.15s squash and 0.45s pulse. Cursor adapted from HyperFrames agent-cursor registry component.
User-prescribed exceptions to default banned motifs: navy, grid, glass, concentric rings, pill tags, three calculator metrics, repeated zoom-blur transitions, click pulses, floating brand tags.
BANNED: invented logos, emoji icons, illegible cropping, remote render-time assets, endless animation, counters with proportional figures.
Sound: silent instructional version. No voiceover was requested. Music requires a source/account and is not synthesized.

| Frames | Scene | Action |
|---|---|---|
|0–134|Hook|Two monthly rounds; missed deadline and month-end bill warning|
|135–239|Brand|SRT mark, orbit pills, click system menu|
|240–374|Register 1–3|Login, month/business unit, locked email|
|375–494|Register 4|2 million selected, 2m/1m/1m counters|
|495–569|Register 5–6|Send, history edit note, loaded badge|
|570–659|Repay 1–2|Last five days, select month, click repay|
|660–794|Repay 3|VietinBank QR and exact provided transfer details, copy toast|
|795–929|Repay 4–5|Bill preview, submit, waiting status, month unlocked|
|930–1079|Rules|Five-row 50% table, three operational reminders|
|1080–1199|Outro|Previous table blurred, logo, two commitments, system URL|

QR is an SVG VietQR bank transfer payload for bank BIN 970415 and the provided account. This is a tutorial example, matching November/DB0123 and the worked amount of 1,000,000 VND. Bill preview is an authored demonstration.
Logo source: existing local sales-nova/public/brand/srt-dong-bac.png copied without alteration.
'''
for fn in ['SPEC.md','design.md','frame.md','STORYBOARD.md']:(P/fn).write_text(spec,encoding='utf-8')
print('Built six sub-compositions and design specification:',P)




