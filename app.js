(function(){
var d=document,q=location.search,dl=window.dataLayer=window.dataLayer||[];
d.querySelectorAll('#nav a').forEach(function(a){a.addEventListener('click',function(){if(a.parentNode.classList.contains('dd'))return;d.getElementById('nav').classList.remove('open')})});
function msg(c,t){var m=d.createElement('p');m.className='msg '+c;m.setAttribute('role','status');m.textContent=t;var f=d.querySelector('.qf');if(f&&f.parentNode)f.parentNode.insertBefore(m,f)}
if(q.indexOf('merci=1')>-1){msg('ok','Merci, votre demande est bien envoyée. Nous revenons vers vous sous 48 h.');dl.push({event:'devis_envoye'})}
if(q.indexOf('erreur=1')>-1)msg('ko','Envoi impossible. Appelez-nous au 02 35 52 01 00.');
d.addEventListener('click',function(e){var a=e.target.closest('[data-ev]');if(a&&a.tagName==='A')dl.push({event:a.getAttribute('data-ev')==='tel'?'clic_telephone':'clic_devis'})});
})();
(function(){document.querySelectorAll('.nav .dd>a').forEach(function(a){a.addEventListener('click',function(e){if(window.innerWidth<=900){e.preventDefault();a.parentNode.classList.toggle('open')}})})})();
