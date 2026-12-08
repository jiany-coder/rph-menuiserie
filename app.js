document.querySelectorAll('#nav a').forEach(function(a){a.addEventListener('click',function(){document.getElementById('nav').classList.remove('open')})});
if(location.search.indexOf('merci=1')>-1){alert('Merci, votre demande est bien envoyée. Nous revenons vers vous sous 48 h.')}
if(location.search.indexOf('erreur=1')>-1){alert('Envoi impossible. Appelez-nous au 02 35 52 01 00.')}
