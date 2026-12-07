(function(){
var EMAIL='info@fongcerrud.com';var EN=document.documentElement.lang==='en';
var hd=document.querySelector('.hd'),last=0;
addEventListener('scroll',function(){var y=scrollY;hd.classList.toggle('scrolled',y>10);if(y>last&&y>200&&!document.body.classList.contains('menu'))hd.classList.add('hide');else hd.classList.remove('hide');last=y;},{passive:true});
var ov=document.getElementById('menu'),ob=document.querySelector('.burger'),cb=document.querySelector('.close');
function setMenu(o){ov.classList.toggle('open',o);document.body.classList.toggle('menu',o);document.body.style.overflow=o?'hidden':'';ob.setAttribute('aria-expanded',o);if(o)cb.focus();else ob.focus();}
ob.addEventListener('click',function(){setMenu(true)});cb.addEventListener('click',function(){setMenu(false)});
ov.querySelectorAll('nav a').forEach(function(a){a.addEventListener('click',function(){setMenu(false)})});
addEventListener('keydown',function(e){if(e.key==='Escape'&&ov.classList.contains('open'))setMenu(false)});
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});}else document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')});
setTimeout(function(){document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')})},2500);
var chips=document.querySelectorAll('.chip');
function filt(k){chips.forEach(function(c){c.setAttribute('aria-pressed',c.dataset.f===k)});document.querySelectorAll('[data-div]').forEach(function(c){c.hidden=!(k==='todos'||c.dataset.div===k)});}
chips.forEach(function(c){c.addEventListener('click',function(){filt(c.dataset.f);history.replaceState(null,'',c.dataset.f==='todos'?location.pathname:'#'+c.dataset.f)})});
function fromHash(){var h=location.hash.slice(1);filt(['apps','juegos','historias'].indexOf(h)>-1?h:'todos');}if(chips.length){fromHash();addEventListener('hashchange',fromHash);}
var ok=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
document.querySelectorAll('form[data-mail]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var m=f.querySelector('.msg'),em=f.querySelector('input[type=email]'),v=em.value.trim(),nn=f.querySelector('[name=nombre]');
 if(nn&&!nn.value.trim()){m.style.color='#E86A5A';m.textContent=(EN?'Please enter your name.':'Escribe tu nombre.');nn.focus();return;}
 if(!ok.test(v)){m.style.color='#E86A5A';m.textContent=(EN?'Please enter a valid email.':'Escribe un correo válido.');em.focus();return;}
 var body=(EN?'My email: ':'Mi correo: ')+v;var n=f.querySelector('[name=nombre]'),t=f.querySelector('[name=mensaje]');
 if(t&&!t.value.trim()){m.style.color='#E86A5A';m.textContent=(EN?'Please enter your message.':'Escribe tu mensaje.');t.focus();return;}
 if(n)body=(EN?'Name: ':'Nombre: ')+n.value.trim()+'\n'+body;if(t)body+='\n\n'+t.value.trim();
 m.style.color='#E8B65A';m.textContent=f.dataset.ok||(EN?'Done! We\'ll let you know.':'¡Listo! Te avisaremos.');
 location.href='mailto:'+EMAIL+'?subject='+encodeURIComponent(f.dataset.mail)+'&body='+encodeURIComponent(body);f.reset();});});
})();
