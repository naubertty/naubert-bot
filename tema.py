"""Tema azul e marrom (Escola Paroquial Padre Pio): icones, animacoes e interacoes."""

def _svg(d):
    return ('<svg class="svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/></svg>')

ICONES = {k: _svg(d) for k, d in {
    "dashboard": "M4 4h6v8H4zM14 4h6v5h-6zM14 13h6v7h-6zM4 16h6v4H4z",
    "turmas": "M9 11a4 4 0 100-8 4 4 0 000 8zM2 21v-1a5 5 0 015-5h4a5 5 0 015 5v1M16 4a4 4 0 010 7M19 15a5 5 0 013 5",
    "diario": "M12 6C9 4 6 4 3 5v14c3-1 6-1 9 1 3-2 6-2 9-1V5c-3-1-6-1-9 1zM12 6v14",
    "planejamento": "M4 5h16v16H4zM4 10h16M8 3v4M16 3v4",
    "avaliacoes": "M12 15a6 6 0 100-12 6 6 0 000 12zM8.5 14L7 22l5-3 5 3-1.5-8",
    "calendario": "M4 5h16v16H4zM4 10h16M8 3v4M16 3v4M8 14h.01M12 14h.01M16 14h.01M8 18h.01M12 18h.01",
    "comunicados": "M3 6h18v12H3zM3 7l9 7 9-7",
    "batepapo": "M21 12a9 9 0 01-13 8l-5 1 1-5a9 9 0 1117-4z",
    "tutorial": "M12 22a10 10 0 100-20 10 10 0 000 20zM9.5 9a2.5 2.5 0 115 .5c-.8.7-2 1-2 2.5M12 17h.01",
    "notas": "M4 20l4-1L20 7l-3-3L5 16zM14 7l3 3",
    "preencher": "M4 20l4-1L20 7l-3-3L5 16zM14 7l3 3M4 20h16",
    "boletim": "M2 9l10-5 10 5-10 5zM6 11v6c3 3 9 3 12 0v-6",
    "escolas": "M3 21V10l9-7 9 7v11zM9 21v-6h6v6",
    "importar": "M12 16V4M7 9l5-5 5 5M4 20h16",
}.items()}

CSS_TEMA = """
:root{--azul:#1769b5;--azul-e:#0f4c87;--marrom:#6b4226;--marrom-e:#4a2c18;--areia:#f3ece5}
@view-transition{navigation:auto}
body{background:#f8f9fb}
aside{background:#174a75;transition:width .25s ease,padding .25s ease}
.svg{width:18px;height:18px;flex-shrink:0}
.ic{display:inline-flex}
nav a{border-radius:8px;transition:background .15s}
nav a:hover{transform:none}
nav a.ativo{background:rgba(255,255,255,.18);color:#fff;box-shadow:inset 3px 0 0 #fff}
.hamb{background:none;border:0;box-shadow:none;padding:6px 9px;color:var(--azul-e);font-size:20px}
.hamb:hover{background:#eef4fa}
body.recolhido aside{width:68px}
body.recolhido :is(aside .logo>span+span,nav a span+span,.nav-grupo){display:none}
h2,h2.titulo-secao,.caixa h2{color:#17324e}
.hero-escola h2{color:#fff}
button,.btn{border-radius:8px;background:var(--azul);box-shadow:none;transition:background .15s}
button:hover,.btn:hover{background:var(--azul-e);transform:none}
button:active,.btn:active{transform:scale(.97)}
.btn-sec{background:#eef4fa;color:var(--azul-e);border-color:#cfdce9}.btn-sec:hover{background:#e0ebf5}
.btn-perigo{background:#b91c1c}.btn-demo{background:#fff;color:var(--azul-e);border-radius:10px}
.avatar{background:var(--azul)}
.selo-escola,.banner-escola{background:#eef4fa;color:var(--azul-e);border-color:#cfdce9}
.login-lado{background:var(--azul-e)}
.hero-escola{background:var(--azul-e);border-bottom:0}
.card-stat,.card-turma,.tutorial-card,.caixa,.mes-card{border-radius:10px;box-shadow:0 1px 3px rgba(23,50,80,.05)}
.card-stat,.card-turma,.tutorial-card{transition:none}
.card-stat:hover,.card-turma:hover,.tutorial-card:hover{transform:none;box-shadow:0 4px 14px rgba(23,50,80,.07)}
.acesso a{border:1px solid #dbe7f3;color:#17233b;min-height:132px;background:#fff;box-shadow:none}
.acesso a:nth-child(even){background:#fff}
.acesso a:hover{transform:none;box-shadow:0 4px 14px rgba(23,50,80,.07);border-color:#9fd0ff}
.acesso :is(b,small,.seta){color:inherit}.acesso b{color:#102a4c}.acesso small{color:#7b8aa0}.acesso .icone,.acesso .conta{background:#e3f1ff;color:#1769b5}
.acesso .seta{color:#9fb2c8;transition:none}.acesso a:hover .seta{transform:none}
.mes-head{background:var(--azul)}.mes-card:nth-child(even) .mes-head{background:var(--azul-e)}
.tutorial-card summary{min-height:150px}
.table-rolagem{overflow-x:auto}
dialog{margin:auto;width:min(560px,92vw);border:0;border-radius:12px;padding:28px;box-shadow:0 24px 60px rgba(0,0,0,.3);color:#17233b}
dialog[open]{animation:surgir .3s ease}
dialog::backdrop{background:rgba(30,18,10,.6)}
.prog{height:8px;border-radius:9px;background:var(--areia);margin:16px 0}
.prog i{display:block;height:100%;border-radius:9px;background:var(--azul);transition:width .35s}
.passo{min-height:110px;font-size:17px;line-height:1.6;animation:surgir .3s ease}
.acoes{display:flex;justify-content:space-between;gap:10px;margin-top:16px}
button:disabled{opacity:.4;pointer-events:none}
@keyframes surgir{from{opacity:0;transform:translateY(12px)}}
.conteudo>*{animation:none}
:focus-visible{outline:3px solid #7db8ec;outline-offset:2px}
@media(max-width:900px){aside{width:68px}nav a .ic{display:inline-flex}.nav-grupo{display:none}.topo .dir>div:not(.avatar),.selo-escola{display:none}.conteudo{padding:16px}.tutorial-grid{grid-template-columns:1fr}.caixa{overflow-x:auto}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

JS_TEMA = """<script>(function(){
var b=document.body,h=document.querySelector('.hamb');
function ler(){try{return localStorage.getItem('menu')}catch(e){return null}}
if(ler()==='1')b.classList.add('recolhido');
if(h)h.onclick=function(){var r=b.classList.toggle('recolhido');try{localStorage.setItem('menu',r?'1':'0')}catch(e){}};
document.querySelectorAll('nav a').forEach(function(a){a.title=a.textContent.trim()});
if(!matchMedia('(prefers-reduced-motion: reduce)').matches)document.querySelectorAll('.card-stat .num').forEach(function(n){
 var t=n.textContent.trim(),v=+t,i=0;if(!/^\\d+$/.test(t)||!v)return;
 (function f(){i++;n.textContent=Math.round(v*i/30);if(i<30)requestAnimationFrame(f)})()});
document.querySelectorAll('details.tutorial-card').forEach(function(c){
 c.querySelector('summary').addEventListener('click',function(ev){
  ev.preventDefault();var passos=c.querySelectorAll('li'),i=0,d=document.createElement('dialog');
  d.innerHTML='<h2></h2><small></small><div class="prog"><i></i></div><p class="passo"></p><div class="acoes"><button class="btn-sec">Anterior</button><button class="btn-sec">Fechar</button><button></button></div>';
  var q=function(s){return d.querySelector(s)},bt=d.querySelectorAll('button');
  q('h2').textContent=c.querySelector('h3').textContent;
  function ver(){q('small').textContent='Passo '+(i+1)+' de '+passos.length;q('i').style.width=(i+1)/passos.length*100+'%';
   var p=q('.passo');p.textContent=passos[i].textContent;p.style.animation='none';p.offsetWidth;p.style.animation='';
   bt[0].disabled=!i;bt[2].textContent=i===passos.length-1?'Concluir':'Próximo'}
  bt[0].onclick=function(){i--;ver()};bt[1].onclick=function(){d.close()};
  bt[2].onclick=function(){if(i===passos.length-1)d.close();else{i++;ver()}};
  d.onclose=function(){d.remove()};b.appendChild(d);ver();d.showModal()})});
})();</script>"""
