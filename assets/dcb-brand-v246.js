(()=>{
'use strict';
const key='dcb-studio-profile-v1';
const fonts={rounded:'"Fredoka", "Trebuchet MS", sans-serif',modern:'"DM Sans", Arial, sans-serif',classic:'Georgia, serif',elegant:'"Palatino Linotype", Palatino, serif',bold:'"Trebuchet MS", sans-serif',handwritten:'"Comic Sans MS", cursive'};
const color=(v,f)=>/^#[a-f\d]{6}$/i.test(v)?v:f;
function clean(p){return {studioName:String(p?.studioName||'').trim().slice(0,60),accent:color(p?.accent,'#ce3c89'),nameColor:color(p?.nameColor,'#653c59'),font:Object.hasOwn(fonts,p?.font)?p.font:'rounded',logo:typeof p?.logo==='string'&&p.logo.length<400000&&/^data:image\/(png|jpeg|webp);base64,/i.test(p.logo)?p.logo:'',version:2};}
function load(){try{return clean(JSON.parse(localStorage.getItem(key)||'null'))}catch{return clean(null)}}
window.dcbBrand={current:load,clean,fonts};
const params=new URLSearchParams(location.search),experience=params.get('experience'),decorator=experience==='decorator';
if(['playground','decorator'].includes(experience)&&!params.has('embed'))document.documentElement.classList.add('dcb-product-mode');
function init(){
const form=document.getElementById('dcbStudioForm');
if(form){
const input=document.getElementById('dcbStudioName'),preview=document.getElementById('dcbStudioPreview'),name=document.getElementById('dcbPreviewName'),status=document.getElementById('dcbProfileStatus');let logo='';
const more=document.createElement('div');more.className='dcb-brand-options';more.innerHTML='<div class="dcb-brand-grid"><label>Custom studio accent<input type="color" id="dcbAccent" value="#ce3c89"></label><label>Studio name color<input type="color" id="dcbNameColor" value="#653c59"></label><label>Name font<select id="dcbNameFont"><option value="rounded">Playful rounded</option><option value="modern">Clean modern</option><option value="classic">Classic serif</option><option value="elegant">Elegant serif</option><option value="bold">Bold friendly</option><option value="handwritten">Handwritten</option></select></label></div><label>Your studio logo<input type="file" id="dcbLogoFile" accept="image/png,image/jpeg,image/webp"></label><p class="dcb-fine">PNG, JPG or WebP up to 2 MB. Your logo is resized for this browser and client sheets. It is not uploaded to a server.</p><button type="button" id="dcbRemoveLogo">Remove logo</button>';
form.querySelector('button[type=submit],button:not([type])')?.before(more);
const accent=more.querySelector('#dcbAccent'),nameColor=more.querySelector('#dcbNameColor'),font=more.querySelector('#dcbNameFont'),file=more.querySelector('#dcbLogoFile');
const logoPreview=document.createElement('img');logoPreview.className='dcb-own-logo';logoPreview.alt='Your studio logo';preview.prepend(logoPreview);
function read(){return clean({studioName:input.value,accent:accent.value,nameColor:nameColor.value,font:font.value,logo})}
function paint(){const p=read();name.textContent=p.studioName||'Your cake studio';name.style.color=p.nameColor;name.style.fontFamily=fonts[p.font];preview.style.setProperty('--accent',p.accent);logoPreview.hidden=!p.logo;if(p.logo)logoPreview.src=p.logo;else logoPreview.removeAttribute('src');}
function populate(p){input.value=p.studioName;accent.value=p.accent;nameColor.value=p.nameColor;font.value=p.font;logo=p.logo;form.querySelectorAll('input[name=accent]').forEach(r=>r.checked=r.value===p.accent);paint();}
populate(load());form.addEventListener('input',e=>{if(e.target.matches('input[name=accent]'))accent.value=e.target.value;paint();status.textContent='Preview updated. Save to use this branding in your studio.';});
form.addEventListener('submit',e=>{e.preventDefault();if(!form.reportValidity())return;const p=read();if(!p.studioName){input.focus();status.textContent='Add your studio name first.';return;}try{localStorage.setItem(key,JSON.stringify(p));status.textContent='Your branding is saved on this browser. Open a design to start.';}catch{status.textContent='This browser could not save your branding. Try a smaller logo or continue without one.';}});
file.onchange=async()=>{const f=file.files?.[0];if(!f)return;try{if(f.size>2000000||(!['image/png','image/jpeg','image/webp'].includes(f.type)&&!(f.type===''&&/\.(png|jpe?g|webp)$/i.test(f.name))))throw Error('Choose a PNG, JPG or WebP under 2 MB.');const url=URL.createObjectURL(f),img=new Image();try{await new Promise((resolve,reject)=>{const timer=setTimeout(()=>reject(Error('This image took too long to read. Try a smaller PNG or JPG.')),12000);img.onload=()=>{clearTimeout(timer);resolve();};img.onerror=()=>{clearTimeout(timer);reject(Error('This image could not be read.'));};img.src=url;});const ratio=Math.min(1,640/img.naturalWidth,320/img.naturalHeight),c=document.createElement('canvas');c.width=Math.max(1,Math.round(img.naturalWidth*ratio));c.height=Math.max(1,Math.round(img.naturalHeight*ratio));c.getContext('2d').drawImage(img,0,0,c.width,c.height);const data=c.toDataURL('image/png');if(data.length>380000)throw Error('This logo is too detailed for browser storage. Try a simpler or smaller image.');logo=data;paint();status.textContent='Logo preview ready. Save your studio setup to keep it.';}finally{URL.revokeObjectURL(url);}}catch(e){status.textContent=e.message;}finally{file.value='';}};
more.querySelector('#dcbRemoveLogo').onclick=()=>{logo='';paint();status.textContent='Logo removed from preview. Save your setup to keep this change.';};
document.getElementById('dcbResetProfile').onclick=()=>{try{localStorage.removeItem(key);populate(clean(null));status.textContent='Studio branding reset. Your cake projects are unchanged.';}catch{status.textContent='This browser could not reset its branding.';}};
}
document.querySelectorAll('.sms131-studio-launcher,.sms131-studio-foot,.sms-studio-invite a').forEach(a=>a.href='dream-cake-builder.html');
if(!document.documentElement.classList.contains('dcb-product-mode'))return;
const p=load(),header=document.createElement('header');header.className='dcb-builder-top';header.style.setProperty('--accent',decorator?p.accent:'#ce3c89');
const inner=document.createElement('div');inner.className='dcb-builder-top-inner';const brand=document.createElement('a');brand.className='dcb-builder-brand';brand.href=decorator?'decorator-workspace.html':'dream-cake-builder.html';
const img=document.createElement('img');img.src=decorator&&p.logo?p.logo:'https://static.wixstatic.com/media/c93ae9_1381c04e777043a7bf532835afdb4335~mv2.png';img.alt=decorator&&p.logo?p.studioName+' logo':'Dream Cake Builder';img.width=90;img.height=75;
const words=document.createElement('span'),title=document.createElement('strong'),sub=document.createElement('small');title.textContent=decorator?(p.studioName||'Your decorator studio'):'Dream Cake Playground';title.style.color=decorator?p.nameColor:'#653c59';title.style.fontFamily=decorator?fonts[p.font]:fonts.rounded;sub.textContent=decorator?'Design · Price · Present · Prepare':'Dream it. Remix it. Make it yours.';words.append(title,sub);brand.append(img,words);
const links=document.createElement('nav');links.className='dcb-builder-links';links.setAttribute('aria-label','Dream Cake Builder navigation');for(const [label,href]of decorator?[['Studio branding','decorator-workspace.html'],['Choose your experience','dream-cake-builder.html']]:[['Choose your experience','dream-cake-builder.html'],['Decorator tools','decorator-workspace.html']]){const a=document.createElement('a');a.href=href;a.textContent=label;links.append(a);}
inner.append(brand,links);header.append(inner);document.body.prepend(header);
if(!decorator)document.title='Dream Cake Playground | Dream Cake Builder';
if(decorator){document.title=(p.studioName||'Decorator Studio')+' | Dream Cake Builder';document.documentElement.classList.add('dcb-decorator');}
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
