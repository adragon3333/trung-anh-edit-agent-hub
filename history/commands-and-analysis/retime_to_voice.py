from pathlib import Path
import re,json,math
P=Path(__file__).resolve().parents[1]/'outputs/srt-hyperframes'
B=Path(__file__).parent/'before-voice-sync'
duration=1264/30
slots=[('hook',0,6.85),('brand',6.5,5.35),('register',11.5,9.65),('repay',20.8,10.10),('rules',30.55,7.15),('outro',37.35,duration-37.35)]
anchor=[]
def a(t,label,selector):anchor.append({'timeMs':round(t*1000),'voice':label,'selector':selector})
def write_scene(n,markup,anim):
    f=P/'compositions'/f'{n}.html'
    s=(B/'compositions'/f'{n}.html').read_text(encoding='utf8')
    s=markup(s)
    _,start,dur=next(r for r in slots if r[0]==n)
    s=re.sub(r'(data-composition-id="'+n+r'" data-duration=")[^"]+',lambda m:m[1]+f'{dur:.6f}',s)
    # Retain all seek-safe reusable helpers, replace only authored animation calls.
    begin=s.index("tl.fromTo('#"+n+"-canvas'") if n!='hook' else s.index("tl.to('#hook-canvas'")
    end=s.index("window.__timelines['"+n+"']",begin)
    trans=''
    if n!='hook':trans=f"tl.fromTo('#{n}-canvas',{{scale:.94,opacity:0,filter:'blur(10px)'}},{{scale:1,opacity:1,filter:'blur(0px)',duration:.35,ease:'power3.out'}},0);"
    if n!='outro':trans+=f"tl.to('#{n}-canvas',{{scale:1.06,opacity:0,filter:'blur(10px)',duration:.35,ease:'power2.in'}},{dur-.35:.6f});"
    f.write_text(s[:begin]+trans+'\n'+anim+'\n'+s[end:],encoding='utf8')

def hookmarkup(s):
    s=s.replace('<div style="position:absolute;left:100px;top:145px;width:630px">','<div id="hook-hello" style="position:absolute;left:100px;top:99px;font-size:25px;font-weight:700;color:#B8C8E5">Chào anh em!</div><div style="position:absolute;left:100px;top:145px;width:630px">')
    s=s.replace('...đừng để bị khóa<br><span class="red">tháng mới!</span>','...đừng tự khóa<br><span class="red">suất nạp!</span>')
    s=s.replace('<span class="red">5 ngày cuối tháng:</span><br>Nộp bill truy thu đúng hạn','<span class="red">Tự khóa suất…</span><br>không ai giành đâu!')
    return s
write_scene('hook',hookmarkup,"""
tl.fromTo('#hook-title',{opacity:1,y:20},{opacity:1,y:0,duration:.5,ease:'power3.out'},0);
enter('#hook-hello',0,.25);enter('#hook-pill',.92,.3);
tl.fromTo('#hook-calendar',{opacity:0,y:35,rotation:7},{opacity:1,y:0,rotation:3,duration:.5,ease:'power3.out'},1.05);
tl.fromTo('#hook-note',{opacity:0,y:-20,rotation:-5},{opacity:1,y:0,rotation:-2,duration:.35,ease:'power3.out'},3.65);
enter('#hook-payoff',3.8,.35);
tl.to('#hook-note',{x:4,duration:.06,repeat:3,yoyo:true,ease:'sine.inOut'},4.35);
tl.fromTo('#hook-warning',{opacity:0,y:24,rotation:0},{opacity:1,y:0,rotation:-3,duration:.35,ease:'power3.out'},5.02);
""")
a(0,'Chào anh em','#hook-hello');a(1,'Mỗi tháng hai đợt nạp','#hook-calendar');a(3.82,'Quên là tự khóa suất','#hook-payoff');a(5.12,'Không ai giành đâu','#hook-warning')

write_scene('brand',lambda s:s,"""
enter('#brand-mark',.08,.4,{scale:.8});
['#brand-pill1','#brand-pill2','#brand-pill3','#brand-pill4'].forEach((s,i)=>{enter(s,.35+i*.08,.35);tl.to(s,{y:i%2?5:-5,duration:1.4,ease:'sine.inOut',repeat:1,yoyo:true},1)});
['a','b'].forEach((s,i)=>tl.fromTo('#brand-ring-'+s,{scale:.6,opacity:.6},{scale:1.4,opacity:0,duration:1.6,ease:'power2.out'},.1+i*.35));
enter('#brand-entry h2',.25,.4);enter('#brand-nav',2.5,.3);
tl.fromTo('#brand-entry h2',{color:'#F5F8FF'},{color:'#85B2FF',duration:.3,repeat:1,yoyo:true},.5);
tl.fromTo('#brand-cursor',{x:1080,y:590,opacity:0},{opacity:1,duration:.2},2.1);
moveTarget('#brand-nav',2.4);clickTarget('#brand-nav',3.1);
""")
a(6.56,'Vào Marketing chấm Onefest chấm vê en','#brand-entry h2');a(9.6,'Chọn mục ba','#brand-nav')

def regmarkup(s):
    s=s.replace('<div class="card" style="flex:1;padding:19px"><div class="label">Tổng nạp cả tháng','<div id="register-total-card" class="card" style="flex:1;padding:19px"><div class="label">Tổng nạp cả tháng')
    s=s.replace('<div class="card" style="flex:1;padding:19px;border-color:#22C55E55">','<div id="register-support-card" class="card" style="flex:1;padding:19px;border-color:#22C55E55">')
    s=s.replace('<div class="card" style="flex:1;padding:19px;border-color:#EF444455">','<div id="register-due-card" class="card" style="flex:1;padding:19px;border-color:#EF444455">')
    return s
write_scene('register',regmarkup,"""
enter('#register-f1',.02,.28);enter('#register-f2',.55,.3);enter('#register-f3',2,.3);
tl.fromTo('#register-cursor',{x:1080,y:550,opacity:0},{opacity:1,duration:.15},.35);
moveTarget('#register-month',.55);clickTarget('#register-month',1.1);
tl.to('#register-form',{opacity:0,y:-10,duration:.25},3.6);enter('#register-calc',3.9,.28);
moveTarget('#register-amount',3.85);clickTarget('#register-amount',4.35);
tl.to('#register-amount',{backgroundColor:'#2563EB',borderColor:'#85B2FF',duration:.15},4.35);
function amount(selector,max,t,d){const state={v:0};tl.fromTo(state,{v:0},{v:max,duration:d,ease:'power2.out',onUpdate:()=>{document.querySelector(selector).textContent=Math.round(state.v).toLocaleString('vi-VN')+'đ';}},t)}
amount('#register-total',2000000,4.4,.46);amount('#register-support',1000000,5.65,.45);amount('#register-due',1000000,6.78,.5);
[['#register-total-card',4.4],['#register-support-card',5.1],['#register-due-card',6.4]].forEach(([sel,t])=>tl.fromTo(sel,{scale:1},{scale:1.035,duration:.16,repeat:1,yoyo:true,ease:'power2.out'},t));
enter('#register-sendrow',7.45,.28);moveTarget('#register-send',7.4);clickTarget('#register-send',8.36);pop('#register-loaded',8.65);
""")
for t,label,sel in [(11.56,'Đăng nhập','#register-f1'),(12.12,'Chọn tháng và khối kinh doanh','#register-f2'),(13.62,'Email cần đổi','#register-f3'),(15.85,'Nạp hai triệu','#register-amount'),(17.15,'Công ty hỗ trợ một triệu','#register-support'),(18.28,'Anh em trả một triệu','#register-due'),(19.86,'Bấm Gửi đăng ký','#register-send')]:a(t,label,sel)

write_scene('repay',lambda s:s,"""
enter('#repay-history',.02,.25);tl.fromTo('#repay-alert',{backgroundColor:'#E11D481B'},{backgroundColor:'#E11D4838',duration:.6,repeat:2,yoyo:true},.2);
tl.fromTo('#repay-cursor',{x:1100,y:550,opacity:0},{opacity:1,duration:.15},1.55);
moveTarget('#repay-open',1.8);clickTarget('#repay-open',2.48);
tl.to('#repay-history',{opacity:0,duration:.2},2.78);enter('#repay-qr',3.15,.3,{x:32});
moveTarget('#repay-copy',3.9);clickTarget('#repay-copy',4.5);enter('#repay-copied',4.6,.15);
tl.to('#repay-copied',{opacity:0,y:-16,duration:.15},5.12);tl.to('#repay-qr',{opacity:0,x:-24,duration:.2},5.15);
enter('#repay-bill',5.25,.25);moveTarget('#repay-send',5.28);clickTarget('#repay-send',6.1);
pop('#repay-status',6.38);enter('#repay-unlock',6.48,.3);enter('#repay-accounting',8.1,.3);
tl.to('#repay-cursor',{opacity:0,duration:.15},6.6);
""")
for t,label,sel in [(20.88,'Năm ngày cuối tháng','#repay-alert'),(22.04,'Vào Lịch sử của tôi','#repay-history'),(23.28,'Chọn Nộp truy thu','#repay-open'),(24.38,'Quét QR','#repay-qr'),(25.3,'Chuyển đúng nội dung','#repay-copy'),(26.1,'Đính bill','#repay-bill'),(26.9,'Gửi xác nhận','#repay-send'),(27.28,'Mở khóa tháng mới ngay','#repay-unlock'),(28.94,'Kế toán kiểm tra bill sau','#repay-accounting')]:a(t,label,sel)

def rulemarkup(s):
    s=s.replace('<b>“Gửi lại bill”</b>','<span id="rules-resend" class="button" style="font-size:17px;padding:6px 12px;margin-top:3px">Gửi lại bill</span>')
    # Reuse the existing authored SVG cursor actor for the new narrated resend action.
    reg=(B/'compositions/register.html').read_text(encoding='utf8')
    actor=re.search(r'<svg id="register-cursor"[\s\S]*?<div id="register-ring"[\s\S]*?</div>',reg)[0].replace('register-cursor','rules-cursor').replace('register-ring','rules-ring')
    s=s.replace('</div></div></div><script>',actor+'</div></div></div><script>')
    return s
write_scene('rules',rulemarkup,"""
enter('#rules-left',.01,.3,{x:-40});tl.fromTo('tbody tr',{opacity:0,y:16},{opacity:1,y:0,duration:.3,stagger:.05,ease:'power3.out'},.1);
tl.fromTo('#rules-left h3',{color:'#F5F8FF'},{color:'#4ADE80',duration:.25,repeat:1,yoyo:true},.3);
enter('#rules-right',1.15,.3,{x:40});enter('#rules-note1',1.3,.3);
tl.fromTo('#rules-note1',{backgroundColor:'#E11D4800'},{backgroundColor:'#E11D4826',duration:.3,repeat:1,yoyo:true},2);
enter('#rules-note2',3.55,.3);enter('#rules-note3',5.1,.3);
tl.fromTo('#rules-cursor',{x:1150,y:600,opacity:0},{opacity:1,duration:.15},4.65);
moveTarget('#rules-resend',5.05);clickTarget('#rules-resend',5.69);tl.to('#rules-cursor',{opacity:0,duration:.15},6.25);
""")
a(30.58,'Hỗ trợ năm mươi phần trăm','#rules-left');a(31.98,'Thiếu bill vẫn khóa tháng mới','#rules-note1');a(34.28,'Bill bị trả? Bình tĩnh','#rules-note2');a(36.24,'Bấm Gửi lại bill','#rules-resend')

def outromarkup(s):
    s=s.replace('<p id="outro-credit"','<div id="outro-deal" style="position:absolute;left:300px;right:300px;top:543px;font-size:24px;font-weight:700;color:#4ADE80">Chốt deal mỏi tay!</div><p id="outro-credit"')
    return s
write_scene('outro',outromarkup,"""
tl.fromTo('#outro-backdrop',{scale:1},{scale:.93,duration:.6,ease:'power3.out'},0);
enter('#outro-mark',.08,.35,{scale:.85});enter('#outro-credit',.4,.3);
enter('#outro-line1',1.2,.28);enter('#outro-line2',2.2,.28);
enter('#outro-cta',3.15,.25);pop('#outro-deal',3.35);
""")
a(37.48,'SRT Đông Bắc','#outro-mark');a(38.62,'Đăng ký đúng đợt','#outro-line1');a(39.64,'Nộp bill đúng hạn','#outro-line2');a(40.72,'Chốt deal mỏi tay','#outro-deal')

s=(B/'index.html').read_text(encoding='utf8')
s=re.sub(r'<!-- AUDIO-MASTER-BEGIN -->[\s\S]*?<!-- AUDIO-MASTER-END -->','',s)
for n,start,dur in slots:
    pat=r'<div id="'+n+r'"[^>]*>'
    tag=re.search(pat,s)[0]
    tag=re.sub(r'data-start="[^"]+"',f'data-start="{start:.6f}"',tag)
    tag=re.sub(r'data-duration="[^"]+"',f'data-duration="{dur:.6f}"',tag)
    s=re.sub(pat,lambda _:tag,s,count=1)
s=s.replace('data-duration="40"',f'data-duration="{duration:.6f}"').replace('v:1,duration:40,','v:1,duration:'+f'{duration:.6f}'+',')
(P/'index.html').write_text(s,encoding='utf8')
data={'referenceDurationSeconds':42.109375,'videoDurationSeconds':duration,'fps':30,'frames':1264,'voiceStartSeconds':0,'exportAudioStreams':0,'slots':[{'scene':n,'start':start,'duration':dur}for n,start,dur in slots],'anchors':anchor,'method':'Local multilingual Whisper word timestamps, matched against the supplied approved narration. Scene timing and individual GSAP animations authored around spoken phrases. Voice reference is not included in the render or source archive.'}
(P/'voice-sync.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
(P/'VOICE-SYNC.md').write_text('# Căn hình theo voice\n\nVideo chỉ có hình và animation, không có audio stream. Đặt file voice gốc vào giây 0, tốc độ 100%; không cắt bỏ khoảng đầu file. Voice dài 42,109375s; video dài 42,133333s (1.264 frame, 30fps), phần đuôi dư dưới 1 frame.\n\n| Mốc (ms) | Câu đọc | Chuyển động |\n|---:|---|---|\n'+''.join(f'| {r["timeMs"]} | {r["voice"]} | `{r["selector"]}` |\n'for r in anchor),encoding='utf8')
print(json.dumps(data,ensure_ascii=False,indent=2))
