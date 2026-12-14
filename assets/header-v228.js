(()=>{function fix(){const h=document.querySelector('#smsUnifiedHeaderV105 .sms-unified-header-v105__inner');if(!h||h.querySelector('.sms228-socials'))return;const n=document.createElement('nav');n.className='sms228-socials';n.setAttribute('aria-label','Follow Sprinkle Me Silly');const data=[['Facebook','https://www.facebook.com/sprinklemesillycakes/','32d3ba20d0714a0eb8893b008820b4df'],['Instagram','https://www.instagram.com/sprinklemesillycakes/','cdd6d626c36a4dfab16999e169162561'],['Pinterest','https://pin.it/2Ybcwlsc0','467db6a86a8143caa067c80f9710732e']];data.forEach(([name,url,id])=>{const a=document.createElement('a');a.href=url;a.target='_blank';a.rel='noopener noreferrer';a.setAttribute('aria-label','Sprinkle Me Silly on '+name);a.title='Follow on '+name;const img=document.createElement('img');img.src='https://static.wixstatic.com/media/c93ae9_'+id+'~mv2.png';img.alt='';img.width=48;img.height=48;img.draggable=false;a.append(img);n.append(a)});h.querySelector('.sms-unified-header-v105__brand')?.after(n)}fix();document.addEventListener('DOMContentLoaded',fix);new MutationObserver(fix).observe(document.documentElement,{childList:true,subtree:true});})();
;(()=>{function smsSimplifyHeader(){
const root=document.getElementById('smsUnifiedHeaderV105');
if(root&&!root.dataset.smsSimplified){
root.dataset.smsSimplified='true';
const allowed=new Map([['portfolio.html','Gallery'],['flavor-shop.html','Flavors'],['faq.html','FAQs'],['order.html','Request a Cake']]);
root.querySelectorAll('.sms-unified-header-v105__desktop a,.sms-unified-header-v105__mobile a,.sms-unified-menu-drawer-v105 a').forEach(a=>{
const label=allowed.get(a.getAttribute('href'));if(!label){a.remove();return;}
const text=[...a.childNodes].find(n=>n.nodeType===3&&n.nodeValue.trim());if(text)text.nodeValue=label+(a.children.length?' ':'');else a.textContent=label;
});
}
document.querySelectorAll('.sms-sweet-ticker').forEach(el=>{el.hidden=true;el.style.setProperty('display','none','important')});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',smsSimplifyHeader);else smsSimplifyHeader();
})();
;(()=>{function smsRestoreRoundBrand(){const logo=document.querySelector("#smsUnifiedHeaderV105 .sms-unified-header-v105__brand img");if(!logo)return;const known="https://static.wixstatic.com/media/c93ae9_1609c3dced334c3abb223064727ed269~mv2.png";const replacement="https://static.wixstatic.com/media/c93ae9_ffefe40ef4774d27b1e0faff1f4b57f9~mv2.jpg";if(logo.getAttribute("src")===known){logo.src=replacement;logo.style.borderRadius="50%";}}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",smsRestoreRoundBrand);else smsRestoreRoundBrand();})();