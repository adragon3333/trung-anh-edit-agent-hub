from pathlib import Path
root=Path('outputs/edit-agent-hub')
css=root/'public/storefront.css';s=css.read_text(encoding='utf-8')
s+='\n.store-nav>.brand-link>span{display:block}.page-loader [hidden],.search-results[hidden]{display:none!important}\n'
css.write_text(s,encoding='utf-8')
for name in ['README.md','AGENTS.md','server.py','launch.py']:
    p=root/name;s=p.read_text(encoding='utf-8').replace('Edit House','Trung Anh Học AI').replace('Edit Agent Hub:', 'Trung Anh Học AI Studio:')
    p.write_text(s,encoding='utf-8')
html=root/'public/index.html';s=html.read_text(encoding='utf-8')
error="""<script>function showBootError(){const p=document.getElementById('page-loader');if(p&&!p.classList.contains('is-complete')){document.getElementById('loading-label').textContent='Chưa tải được giao diện. Anh hãy thử tải lại.';document.getElementById('retry-loading').hidden=false;document.getElementById('retry-loading').onclick=()=>location.reload()}}window.addEventListener('error',showBootError);window.addEventListener('unhandledrejection',showBootError);</script>"""
s=s.replace('<script type="module" src="/storefront.js"></script>',error+'<script type="module" src="/storefront.js"></script>')
html.write_text(s,encoding='utf-8')
