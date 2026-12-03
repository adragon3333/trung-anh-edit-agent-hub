import './storefront.js';
import './earshot-library.js';
import './hyperframes-hub.js';
import {openStudio} from './app.js';
import {routes,routeId} from './routes.js';
function enhance(root=document){root.querySelectorAll('button[data-open]').forEach(button=>{const a=document.createElement('a');for(const attr of button.attributes)a.setAttribute(attr.name,attr.value);a.href=routes[button.dataset.open]||'/';a.innerHTML=button.innerHTML;button.replaceWith(a)})}
enhance();
// Studio runs on its own subdomain: studio.localhost locally, studio.<domain> when deployed.
const host=location.hostname.replace(/^www\./,''),local=['localhost','127.0.0.1'].includes(host);
const studioUrl=`${location.protocol}//studio.${local?'localhost':host}${location.port?':'+location.port:''}/`;
document.querySelectorAll('[data-studio-link]').forEach(a=>a.href=studioUrl);
const observer=new MutationObserver(records=>{for(const record of records)for(const node of record.addedNodes)if(node.nodeType===1){if(node.matches?.('button[data-open]'))enhance(node.parentElement||document);else if(node.querySelectorAll)enhance(node)}});
observer.observe(document.body,{childList:true,subtree:true});
const footer=document.querySelector('.store-footer');document.querySelector('#studio').after(footer);
openStudio(routeId(location.pathname),{fromHistory:true});
window.addEventListener('popstate',()=>openStudio(routeId(location.pathname),{fromHistory:true}));
document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.button===1)return;const href=a.getAttribute('href');if(href?.startsWith('#')&&document.body.classList.contains('is-tool')){e.preventDefault();openStudio('home');if(href.length>1){history.replaceState({},'','/'+href);document.querySelector(href)?.scrollIntoView({behavior:'smooth'})}}});
document.addEventListener('click',e=>{if(e.target.closest('#search-submit')&&document.body.classList.contains('is-tool')){openStudio('home');document.querySelector('#skills').scrollIntoView({behavior:'smooth'})}});
// Delegation preserves hover previews after route buttons are upgraded to links.
document.addEventListener('pointerover',e=>{const el=e.target.closest('.product-media'),v=el?.querySelector('video');if(!v||el.contains(e.relatedTarget))return;if(!matchMedia('(prefers-reduced-motion: reduce)').matches){v.src ||=v.dataset.src;v.play().then(()=>el.classList.add('is-playing')).catch(()=>{})}});
document.addEventListener('pointerout',e=>{const el=e.target.closest('.product-media'),v=el?.querySelector('video');if(!v||el.contains(e.relatedTarget))return;v.pause();el.classList.remove('is-playing')});
