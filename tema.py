"""Tema visual do Professor Online: icones, animacoes e interacoes."""

def _svg(d):
    return ('<svg class="svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/></svg>')

ICONES = {k: _svg(d) for k, d in {
    "alerta": "M12 9v4M12 17h.01M10.3 3.9L1.8 18a2 2 0 001.7 3h17a2 2 0 001.7-3L13.7 3.9a2 2 0 00-3.4 0z",
    "cadeado": "M6 11h12v10H6zM8 11V7a4 4 0 118 0v4",
    "olho": "M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12zM12 9a3 3 0 110 6 3 3 0 010-6z",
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
    "usuarios": "M16 7a4 4 0 11-8 0 4 4 0 018 0zM4 21v-1a8 8 0 0116 0v1M19 8l2 2 4-4",
    "ano-letivo": "M4 5h16v16H4zM4 10h16M8 3v4M16 3v4M8 15l3 3 5-6",
    "perfil": "M12 12a4 4 0 100-8 4 4 0 000 8zM4 21a8 8 0 0116 0",
    "sair": "M9 21H5a2 2 0 01-2-2V5a2 2 0 012-2h4M16 17l5-5-5-5M21 12H9",
    "sino": "M18 8a6 6 0 10-12 0c0 7-3 9-3 9h18s-3-2-3-9zM13.7 21a2 2 0 01-3.4 0",
    "seguranca": "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z",
    "sol": "M12 17a5 5 0 100-10 5 5 0 000 10zM12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4",
    "auditoria": "M6 3h9l5 5v13H6zM15 3v5h5M9 13h8M9 17h8",
}.items()}

CSS_TEMA = """
:root{
  --brand:#0f9d6e;--brand-e:#0b7a55;--brand-s:#e6f6ef;--brand-l:#a7e3cc;
  --ok:#059669;--ok-s:#ecfdf5;--warn:#d97706;--warn-s:#fffbeb;--danger:#dc2626;--danger-s:#fef2f2;
  --ink:#0f172a;--ink-2:#334155;--muted:#64748b;--line:#e3e8ef;--bg:#f4f6f9;--card:#ffffff;
  --side:#0a6b4c;--side-2:#0c8a61;
  --r:16px;--r-s:10px;--sh:0 1px 2px rgba(15,23,42,.04),0 4px 14px rgba(15,23,42,.05);
  --sh-h:0 2px 4px rgba(15,23,42,.05),0 14px 30px rgba(15,157,110,.14);
  --ease:cubic-bezier(.2,.7,.2,1);
}
*,*::before,*::after{box-sizing:border-box}
*{margin:0;padding:0}
html{-webkit-text-size-adjust:100%}
body{font-family:system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;background:var(--bg);color:var(--ink);font-size:15px;line-height:1.5;letter-spacing:-.005em;min-height:100vh}
body.app{display:flex}
input,select,textarea,button{font-family:inherit}
h1,h2,h3{letter-spacing:-.01em}
a{color:var(--brand);text-decoration:none}
a:hover{text-decoration:underline}
.svg{width:18px;height:18px;flex-shrink:0}
.ic{display:inline-flex;align-items:center;justify-content:center}
/* ---------- barra lateral (verde) ---------- */
aside{position:sticky;top:0;height:100vh;overflow-y:auto;flex-shrink:0;width:236px;background:linear-gradient(180deg,var(--side),var(--side-2));color:#fff;padding:18px 12px;transition:width .3s var(--ease),padding .3s var(--ease)}
.logo{display:flex;align-items:center;gap:11px;padding:4px 8px 18px;margin-bottom:6px;border-bottom:1px solid rgba(255,255,255,.14)}
.logo-icone{width:36px;height:36px;border-radius:10px;background:#fff;display:flex;align-items:center;justify-content:center;color:var(--brand-e);flex-shrink:0}
.logo-icone .svg{width:19px;height:19px}
.logo b{font-size:15.5px;color:#fff;display:block;line-height:1.15}
.logo small{color:rgba(255,255,255,.72);font-size:12px}
.nav-grupo{font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:rgba(255,255,255,.6);padding:14px 12px 6px}
nav a{display:flex;align-items:center;gap:12px;color:rgba(255,255,255,.9);padding:10px 12px;border-radius:10px;font-size:14px;font-weight:500;margin:2px 0;transition:background .15s,color .15s}
nav a .svg{width:19px;height:19px;color:rgba(255,255,255,.9)}
nav a:hover{background:rgba(255,255,255,.12);color:#fff;text-decoration:none}
nav a.ativo{background:rgba(255,255,255,.22);color:#fff;font-weight:700}
aside .rodape{margin-top:auto;border-top:1px solid rgba(255,255,255,.14);padding-top:10px}
/* ---------- area principal ---------- */
main{min-width:0;flex:1}
.topo{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:14px;padding:14px 28px;background:rgba(245,247,251,.82);backdrop-filter:saturate(1.4) blur(12px);-webkit-backdrop-filter:saturate(1.4) blur(12px);border-bottom:1px solid var(--line)}
.topo h1{font-size:19px;font-weight:700;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hamb{background:#fff!important;color:var(--ink-2)!important;border:1px solid var(--line)!important;box-shadow:var(--sh);padding:8px 10px!important;border-radius:11px!important;font-size:16px}
.hamb:hover{background:var(--brand-s)!important;color:var(--brand)!important}
.selo-escola{background:#fff;color:var(--ink-2);border:1px solid var(--line);font-size:12.5px;font-weight:600;padding:6px 12px;border-radius:999px;box-shadow:var(--sh);max-width:380px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.topo .dir{margin-left:auto;display:flex;align-items:center;gap:14px}
.topo .dir a{width:38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:#fff;border:1px solid var(--line);box-shadow:var(--sh);color:var(--ink-2);text-decoration:none;font-size:16px;transition:transform .2s var(--ease)}
.topo .dir a:hover{transform:translateY(-2px);color:var(--brand)}
.avatar{width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,#34d399,#0f9d6e);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:13px;box-shadow:0 4px 12px rgba(15,157,110,.3);flex-shrink:0}
.conteudo{padding:28px;max-width:1280px;margin:0 auto}
.conteudo>*{animation:subir .5s var(--ease) backwards}
.conteudo>:nth-child(2){animation-delay:.05s}.conteudo>:nth-child(3){animation-delay:.1s}.conteudo>:nth-child(n+4){animation-delay:.15s}
h2{font-size:18px;font-weight:700;color:var(--ink);margin:0 0 4px}
h2.titulo-secao{font-size:16px;color:var(--ink-2);margin:26px 0 12px}
.sub{color:var(--muted);font-size:13.5px;margin:0 0 14px}
small{color:var(--muted)}
/* ---------- caixas e cartoes ---------- */
.caixa{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:20px 22px;box-shadow:var(--sh);margin-bottom:18px}
.caixa.empty{text-align:center;color:var(--muted);padding:40px}
.caixa h2{font-size:16px}
.grid2,.grid3{display:grid;gap:18px}
.grid2{grid-template-columns:repeat(auto-fit,minmax(340px,1fr))}
.grid3{grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}
.cards-topo{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin-bottom:6px}
.card-stat{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:18px 20px;box-shadow:var(--sh);position:relative;overflow:hidden;transition:transform .25s var(--ease),box-shadow .25s}
.card-stat::after{content:"";position:absolute;right:-30px;top:-30px;width:110px;height:110px;border-radius:50%;background:radial-gradient(circle,rgba(79,70,229,.10),transparent 70%)}
.card-stat:hover{transform:translateY(-3px);box-shadow:var(--sh-h)}
.card-stat small{font-size:12.5px;font-weight:600;text-transform:uppercase;letter-spacing:.05em}
.card-stat .num{font-size:30px;font-weight:800;color:var(--ink);line-height:1.15;margin:4px 0 2px;font-variant-numeric:tabular-nums}
.card-stat span{display:block;color:var(--muted);font-size:12.5px}
.card-stat .barra{margin-top:10px}
.stat-topo{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}
.icone,.icone-azul,.icone-a,.conv-icone{width:44px;height:44px;border-radius:13px;display:inline-flex;align-items:center;justify-content:center;font-size:20px;background:var(--brand-s);color:var(--brand);flex-shrink:0;transition:transform .3s var(--ease)}
.card-stat:hover .icone-azul{transform:rotate(-6deg) scale(1.06)}
.icone-a{background:var(--ok-s);color:var(--ok)}
.hero-escola{display:flex;align-items:center;gap:18px;padding:24px 26px;border-radius:20px;background:linear-gradient(120deg,#4f46e5 0%,#6d5dfc 45%,#0ea5e9 100%);color:#fff;box-shadow:0 14px 34px rgba(79,70,229,.28);margin-bottom:18px;position:relative;overflow:hidden}
.hero-escola::after{content:"";position:absolute;right:-60px;bottom:-80px;width:260px;height:260px;border-radius:50%;background:rgba(255,255,255,.12)}
.hero-escola .icone-azul{background:rgba(255,255,255,.2);color:#fff;width:52px;height:52px;font-size:24px}
.hero-escola h2{color:#fff;font-size:22px}
.hero-escola p{color:rgba(255,255,255,.85);margin:2px 0 0;font-size:13.5px}
.hero-escola .ano{margin-left:auto;background:rgba(255,255,255,.18);border:1px solid rgba(255,255,255,.3);padding:7px 14px;border-radius:999px;font-weight:700;font-size:13px;white-space:nowrap;position:relative;z-index:1}
.hero-escola>*{position:relative;z-index:1}
/* acesso rapido */
.acesso{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}
.acesso a{display:flex;flex-direction:column;gap:6px;padding:18px;border-radius:var(--r);background:var(--card);border:1px solid var(--line);box-shadow:var(--sh);color:var(--ink);text-decoration:none;position:relative;transition:transform .25s var(--ease),box-shadow .25s,border-color .25s;min-height:150px}
.acesso a:hover{transform:translateY(-4px);box-shadow:var(--sh-h);border-color:var(--brand-l);text-decoration:none}
.acesso a>.icone{margin-bottom:6px}
.acesso b{font-size:15px;color:var(--ink)}
.acesso small{color:var(--muted);font-size:12.5px;line-height:1.4}
.acesso .conta{position:absolute;top:16px;right:16px;background:var(--brand-s);color:var(--brand-e);font-size:11.5px;font-weight:700;padding:3px 9px;border-radius:999px;border:0}
.acesso .seta{position:absolute;right:18px;bottom:14px;color:var(--brand);font-size:22px;transition:transform .25s var(--ease)}
.acesso a:hover .seta{transform:translateX(5px)}
/* ---------- tabelas ---------- */
table{width:100%;border-collapse:separate;border-spacing:0;font-size:14px}
th{text-align:left;font-size:11.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);font-weight:700;padding:10px 12px;background:#f8fafc;border-bottom:1px solid var(--line)}
th:first-child{border-radius:10px 0 0 10px}th:last-child{border-radius:0 10px 10px 0}
td{padding:12px;border-bottom:1px solid #eef1f6;vertical-align:middle}
tr:last-child td{border-bottom:0}
tbody tr:hover td,tr:hover td{background:#fafbff}
.table-rolagem{overflow-x:auto}
/* ---------- etiquetas e barras ---------- */
.tag{display:inline-flex;align-items:center;gap:4px;background:var(--ok-s);color:var(--ok);border:0;font-size:12px;font-weight:700;padding:3px 10px;border-radius:999px;white-space:nowrap}
.tag::before{content:"";width:6px;height:6px;border-radius:50%;background:currentColor}
.tag-amarela{background:var(--warn-s);color:#b45309}
.tag-vermelha{background:var(--danger-s);color:var(--danger)}
.tag-cinza{background:#f1f5f9;color:var(--muted)}
.tag-azul{background:var(--brand-s);color:var(--brand-e)}
.barra{height:8px;border-radius:999px;background:#eef1f7;overflow:hidden;min-width:90px}
.barra i{display:block;height:100%;border-radius:999px;background:linear-gradient(90deg,#6366f1,#22c55e);transform-origin:left;animation:crescer .9s var(--ease) backwards}
.barra i.media{background:linear-gradient(90deg,#f59e0b,#fbbf24)}
.barra i.baixa{background:linear-gradient(90deg,#ef4444,#f87171)}
.barra+small{display:block;margin-top:4px;font-weight:600;color:var(--ink-2)}
/* ---------- botoes ---------- */
button,.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--brand);color:#fff;border:0;border-radius:11px;padding:10px 18px;font-size:14px;font-weight:600;font-family:inherit;cursor:pointer;text-decoration:none;box-shadow:0 2px 6px rgba(79,70,229,.25);transition:transform .15s var(--ease),background .2s,box-shadow .2s}
button:hover,.btn:hover{background:var(--brand-e);color:#fff;text-decoration:none;transform:translateY(-1px);box-shadow:0 6px 16px rgba(79,70,229,.3)}
button:active,.btn:active{transform:scale(.97)}
.btn-sec,button.btn-sec{background:#fff;color:var(--ink-2);border:1px solid var(--line);box-shadow:var(--sh)}
.btn-sec:hover{background:var(--brand-s);color:var(--brand-e);border-color:var(--brand-l);box-shadow:var(--sh)}
.btn-perigo{background:var(--danger);box-shadow:none}.btn-perigo:hover{background:#b91c1c}
.btn-demo{background:#fff;color:var(--brand)}
button:disabled{opacity:.45;pointer-events:none}
/* ---------- formularios ---------- */
label{font-size:13px;font-weight:600;color:var(--ink-2)}
input,select,textarea{font:inherit;font-size:14px;color:var(--ink);background:#fff;border:1px solid #d5dcea;border-radius:var(--r-s);padding:10px 12px;outline:none;transition:border-color .2s,box-shadow .2s;width:100%}
input:focus,select:focus,textarea:focus{border-color:var(--brand);box-shadow:0 0 0 4px rgba(79,70,229,.15)}
input[type=checkbox],input[type=radio]{width:auto;accent-color:var(--brand)}
.form-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px 16px;align-items:end}
.form-cheio{grid-column:1/-1}
.filtro-barra{display:flex;gap:10px;flex-wrap:wrap;align-items:end;margin-bottom:14px}
.search-box{position:relative}
.tabs{display:flex;gap:6px;background:#eef1f7;padding:5px;border-radius:12px;width:fit-content;margin-bottom:16px;flex-wrap:wrap}
.tab{padding:8px 14px;border-radius:9px;font-size:13.5px;font-weight:600;color:var(--muted);text-decoration:none}
.tab.ativa{background:#fff;color:var(--brand);box-shadow:var(--sh)}
.tab.inativa:hover{color:var(--ink)}
/* ---------- alertas e avisos ---------- */
.erro{background:var(--danger-s);color:#991b1b;border:1px solid #fecaca;padding:12px 14px;border-radius:var(--r-s);font-size:14px;margin-bottom:14px}
.ok{background:var(--ok-s);color:#065f46;border:1px solid #a7f3d0;padding:12px 14px;border-radius:var(--r-s);font-size:14px;margin-bottom:14px}
.banner-escola{background:var(--brand-s);color:var(--brand-e);border:1px solid var(--brand-l);padding:12px 16px;border-radius:var(--r-s);margin-bottom:14px}
.mini-lista{list-style:none;padding:0;margin:0}
.mini-lista li{padding:11px 0;border-bottom:1px solid #eef1f6;font-size:14px;line-height:1.45}
.mini-lista li:last-child{border-bottom:0}
.alerta-lista{list-style:none;padding:0;margin:10px 0 0}
.alerta-lista li{padding:10px 12px;border-radius:var(--r-s);background:var(--warn-s);margin-bottom:8px;font-size:13.5px;border-left:3px solid var(--warn)}
.vazio-icone{font-size:34px;color:var(--brand-l);margin-bottom:6px}
.empty{color:var(--muted);text-align:center;padding:26px}
/* ---------- turmas ---------- */
.grid-turmas{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px;margin-top:14px}
.card-turma{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:18px;box-shadow:var(--sh);transition:transform .25s var(--ease),box-shadow .25s,border-color .25s;border-top:4px solid var(--brand)}
.card-turma:nth-child(3n+2){border-top-color:#0ea5e9}.card-turma:nth-child(3n){border-top-color:#10b981}
.card-turma:hover{transform:translateY(-4px);box-shadow:var(--sh-h)}
.turma-meta{display:flex;gap:14px;flex-wrap:wrap;margin:12px 0;font-size:13px;color:var(--ink-2)}
.turma-acoes{display:flex;gap:8px;flex-wrap:wrap}
.turma-acoes .btn,.turma-acoes .btn-sec{padding:7px 12px;font-size:13px}
/* ---------- calendario e mes ---------- */
.mes-card{border:1px solid var(--line);border-radius:var(--r);overflow:hidden;background:#fff;box-shadow:var(--sh)}
.mes-head{background:linear-gradient(120deg,var(--brand),#6d5dfc);color:#fff;padding:12px 16px;font-weight:700}
.mes-corpo{padding:12px 14px;font-size:13.5px}
.mes-eventos{margin-top:8px}
.cal-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}
.cal-table td{text-align:center}
.cal-resumo{display:flex;gap:10px;flex-wrap:wrap;margin:10px 0}
.resumo-notas{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0}
/* ---------- tutorial, dialogo, progresso ---------- */
.tutorial-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px}
.tutorial-card{background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:var(--sh);transition:transform .25s var(--ease),box-shadow .25s}
.tutorial-card:hover{transform:translateY(-3px);box-shadow:var(--sh-h)}
.tutorial-card summary{padding:18px;cursor:pointer;list-style:none;min-height:120px}
dialog{margin:auto;width:min(560px,92vw);border:0;border-radius:22px;padding:28px;box-shadow:0 30px 70px rgba(15,23,42,.28);color:var(--ink)}
dialog[open]{animation:subir .35s var(--ease)}
dialog::backdrop{background:rgba(15,23,42,.55);backdrop-filter:blur(3px)}
.prog{height:8px;border-radius:9px;background:#eef1f7;margin:16px 0;overflow:hidden}
.prog i{display:block;height:100%;border-radius:9px;background:linear-gradient(90deg,#6366f1,#22c55e);transition:width .4s var(--ease)}
.passo{min-height:110px;font-size:16px;line-height:1.65;animation:subir .35s var(--ease)}
.acoes{display:flex;justify-content:space-between;gap:10px;margin-top:16px}
/* ---------- animacoes ---------- */
@keyframes subir{from{opacity:0;transform:translateY(14px)}}
@keyframes crescer{from{transform:scaleX(0)}}
:focus-visible{outline:3px solid #fbbf24;outline-offset:2px}
/* ---------- responsivo ---------- */
@media(max-width:1000px){.selo-escola{display:none}}
@media(max-width:760px){
  aside{width:70px;padding:14px 8px}
  .logo>span:last-child,nav a>span:last-child,.nav-grupo,.rodape nav a>span:last-child{display:none}
  .logo{justify-content:center;padding:4px 0 14px}
  nav a{justify-content:center;padding:11px 0}
  nav a.ativo::before{left:-8px}
  .topo{padding:12px 16px}
  .topo .dir>div:not(.avatar){display:none}
  .conteudo{padding:16px}
  .hero-escola{flex-wrap:wrap}
  .hero-escola .ano{margin-left:0}
  .grid2{grid-template-columns:1fr}
  .caixa{overflow-x:auto}
}
body.recolhido aside{width:72px;padding:14px 8px}
body.recolhido .logo{justify-content:center;padding:4px 0 14px}
body.recolhido .logo>span:last-child,body.recolhido nav a>span:last-child,body.recolhido .nav-grupo,body.recolhido .rodape nav a>span:last-child{display:none}
body.recolhido nav a{justify-content:center;padding:11px 0}
body.recolhido nav a.ativo::before{left:-8px}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
/* ---------- dashboard (layout do print) ---------- */
.escola-ativa{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px;box-shadow:var(--sh);margin-bottom:18px;font-size:14px;color:var(--ink-2)}
.escola-ativa b{color:var(--ink);font-size:15px}
.ea-icone{width:40px;height:40px;border-radius:12px;background:var(--brand-s);color:var(--brand-e);display:flex;align-items:center;justify-content:center}
.ea-icone .svg{width:20px;height:20px}
.kpis4{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin-bottom:6px}
.kpi4{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px 20px;box-shadow:var(--sh);display:flex;justify-content:space-between;align-items:flex-start;gap:12px;transition:transform .2s var(--ease),box-shadow .2s}
.kpi4:hover{transform:translateY(-2px);box-shadow:var(--sh-h)}
.kpi4 small{display:block;font-size:13px;color:var(--ink-2);font-weight:600}
.kpi4 b{display:block;font-size:28px;color:var(--ink);line-height:1.25;margin-top:6px;font-variant-numeric:tabular-nums}
.kpi4 span:not(.kpi4-icone){font-size:12.5px;color:var(--muted)}
.kpi4-icone{color:var(--muted);width:20px;height:20px;flex-shrink:0}
.kpi4-icone .svg{width:20px;height:20px}
.acessos{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin-bottom:22px}
.acc{position:relative;display:flex;flex-direction:column;gap:4px;min-height:132px;padding:18px 20px;border-radius:16px;color:#fff;text-decoration:none;box-shadow:0 8px 20px rgba(15,23,42,.10);overflow:hidden;transition:transform .25s var(--ease),box-shadow .25s}
.acc::after{content:"";position:absolute;right:-40px;bottom:-50px;width:150px;height:150px;border-radius:50%;background:rgba(255,255,255,.12)}
.acc:hover{transform:translateY(-4px);box-shadow:0 16px 30px rgba(15,23,42,.18);text-decoration:none;color:#fff}
.acc b{font-size:16px;margin-top:auto;position:relative;z-index:1}
.acc small{font-size:13px;opacity:.92;position:relative;z-index:1;line-height:1.4}
.acc-topo{display:flex;justify-content:space-between;align-items:flex-start;position:relative;z-index:1;margin-bottom:8px}
.acc-icone{width:40px;height:40px;border-radius:11px;background:rgba(255,255,255,.22);display:flex;align-items:center;justify-content:center}
.acc-icone .svg{width:21px;height:21px}
.acc-badge{font-size:22px;font-weight:800;font-variant-numeric:tabular-nums}
.acc-azul{background:linear-gradient(135deg,#3b82f6,#2563eb)}
.acc-verde{background:linear-gradient(135deg,#10b981,#059669)}
.acc-roxo{background:linear-gradient(135deg,#a855f7,#7c3aed)}
.acc-laranja{background:linear-gradient(135deg,#f59e0b,#ea580c)}
.acc-celeste{background:linear-gradient(135deg,#0ea5e9,#0284c7)}
.acc-vermelho{background:linear-gradient(135deg,#f43f5e,#e11d48)}
.minhas-turmas{padding:22px 24px}
.minhas-turmas h2{font-size:20px}
.turmas-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px;margin-top:14px}
.turma-card{border:1px solid var(--line);border-radius:14px;padding:16px 18px;background:#fff;transition:transform .2s var(--ease),box-shadow .2s,border-color .2s}
.turma-card:hover{transform:translateY(-2px);box-shadow:var(--sh-h);border-color:var(--brand-l)}
.turma-topo{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}
.turma-topo b{font-size:16px;color:var(--ink);display:block}
.turma-topo small{font-size:13px;color:var(--muted)}
.tag-papel{background:var(--brand-s);color:var(--brand-e);font-size:12px;font-weight:700;padding:4px 10px;border-radius:999px;white-space:nowrap}
.tag-papel.outro{background:#f1f5f9;color:var(--muted)}
.turma-rodape{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:14px;font-size:13px;color:var(--ink-2);flex-wrap:wrap}
.turma-links{display:flex;gap:10px}
.turma-links a{color:var(--brand);font-weight:600;text-decoration:none;font-size:13px}
.turma-links a:hover{text-decoration:underline}

.turma-acoes{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
.turma-acoes .btn,.turma-acoes button{justify-content:center;width:100%}
.turma-meta{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;color:var(--ink-2);margin-top:10px}
.hor-modal{border:0;border-radius:18px;padding:0;width:min(680px,94vw);box-shadow:0 30px 60px rgba(15,23,42,.25);color:var(--ink)}
.hor-modal::backdrop{background:rgba(15,23,42,.45);backdrop-filter:blur(2px)}
.hor-modal[open]{animation:horEntra .25s var(--ease)}
@keyframes horEntra{from{opacity:0;transform:translateY(12px) scale(.98)}to{opacity:1;transform:none}}
.hor-head{display:flex;justify-content:space-between;align-items:center;padding:18px 22px;border-bottom:1px solid var(--line)}
.hor-head b{display:flex;align-items:center;gap:10px;font-size:17px}
.hor-head .svg{width:20px;height:20px;color:var(--brand)}
.hor-x{background:none;border:0;font-size:24px;line-height:1;color:var(--muted);cursor:pointer;padding:4px 8px;border-radius:8px}
.hor-x:hover{background:#f1f5f9;color:var(--ink)}
.hor-scroll{overflow-x:auto;padding:16px 22px}
.hor-tab{width:100%;border-collapse:collapse;font-size:13px}
.hor-tab th{background:#f8fafc;color:var(--ink-2);font-weight:700;padding:10px 6px;border:1px solid var(--line);text-align:center}
.hor-tab td{border:1px solid var(--line);text-align:center;padding:8px 6px;vertical-align:middle;min-width:92px}
.hor-aula{background:#fbfcfd;white-space:nowrap}
.hor-aula b{display:block;color:var(--ink)}
.hor-aula small{color:var(--muted);font-size:12px}
.hor-chip{display:inline-block;background:#22c55e;color:#fff;font-size:11.5px;font-weight:700;letter-spacing:.02em;padding:4px 11px;border-radius:999px;box-shadow:0 2px 6px rgba(34,197,94,.3)}
.hor-prof{display:block;margin-top:4px;font-size:10.5px;color:var(--muted);text-transform:uppercase;letter-spacing:.03em}
.hor-traco{color:#cbd5e1}
.hor-foot{display:flex;justify-content:flex-end;padding:14px 22px;border-top:1px solid var(--line)}
.hor-form{margin-bottom:10px}
.hor-acoes{display:flex;gap:10px;align-items:flex-end;flex-wrap:wrap}
.hor-vazio-txt{padding:18px 22px}
/* ---------- diario (layout do print) ---------- */
.diario-filtros{display:flex;gap:18px;align-items:center;flex-wrap:wrap;background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 20px;box-shadow:var(--sh);margin-bottom:16px}
.diario-filtros label{display:flex;align-items:center;gap:10px;font-size:14px;color:var(--ink-2);font-weight:500;margin:0}
.diario-filtros select{min-width:260px;width:auto;margin:0;padding:9px 12px;border-radius:10px;border:1px solid var(--line);background:#fff;font-size:14px}
.diario-filtros input[type=date]{width:auto;margin:0;padding:8px 10px;border-radius:10px;border:1px solid var(--line)}
.diario-vazio{text-align:center;padding:46px 20px}
.diario-vazio .vazio-icone{width:56px;height:56px;margin:0 auto 12px;border-radius:16px;background:var(--brand-s);color:var(--brand-e);display:flex;align-items:center;justify-content:center}
.diario-vazio .vazio-icone .svg{width:26px;height:26px}
.diario-vazio h2{font-size:18px}
.meta-card{margin-bottom:16px}
.meta-card h2{display:flex;align-items:center;gap:10px;font-size:18px}
.meta-card h2 .svg,.reg-topo h2 .svg{width:20px;height:20px;color:var(--brand)}
.meta-topo{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:flex-start}
.meta-badges{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.badge-cinza,.badge-verde{font-size:12.5px;font-weight:600;padding:6px 12px;border-radius:999px}
.badge-cinza{background:#f1f5f9;color:var(--ink-2);border:1px solid var(--line)}
.badge-verde{background:var(--brand-s);color:var(--brand-e);border:1px solid var(--brand-l)}
.barra-geral{height:8px;background:#e2e8f0;border-radius:99px;overflow:hidden;margin-top:14px}
.barra-geral span{display:block;height:100%;background:linear-gradient(90deg,#3b82f6,#0f9d6e);border-radius:99px;transition:width .6s var(--ease)}
.meta-scroll{overflow-x:auto;margin-top:6px}
.meta-tab{width:100%;border-collapse:collapse;font-size:13px}
.meta-tab th{color:var(--muted);font-weight:600;font-size:12px;padding:8px 4px;text-align:center;border-bottom:1px solid var(--line)}
.meta-tab th:first-child{text-align:left}
.meta-tab td{padding:9px 4px;text-align:center;border-bottom:1px solid #f1f5f9}
.meta-tab .disc-nome{text-align:left;color:var(--ink);font-weight:500;white-space:nowrap}
.mc-total{white-space:nowrap;color:var(--muted);font-variant-numeric:tabular-nums}
.mc-total b{font-size:14px}
.mc{display:inline-flex;align-items:center;justify-content:center;min-width:30px;height:24px;padding:0 7px;border-radius:7px;font-size:12px;font-weight:700;color:#fff;font-variant-numeric:tabular-nums}
.mc-ok{background:#22c55e;color:#fff}
.mc-parc{background:#eab308;color:#fff}
.mc-baixo{background:#f97316;color:#fff}
.mc-sem{background:#e5e7eb;color:#6b7280}
.mc-prev{background:#fff;color:#2563eb;border:1.5px dashed #2563eb}
.mc-vazio{color:#cbd5e1}
.meta-legenda{display:flex;gap:16px;flex-wrap:wrap;font-size:12px;color:var(--muted);margin-top:12px}
.meta-legenda span{display:flex;align-items:center;gap:6px}
.meta-legenda i{display:inline-block;width:12px;height:12px;border-radius:4px}
.meta-legenda .mc-ok{background:#22c55e}.meta-legenda .mc-parc{background:#eab308}.meta-legenda .mc-prev{background:#fff;border:1.5px dashed #2563eb}.meta-legenda .mc-baixo{background:#f97316}.meta-legenda .mc-sem{background:#e5e7eb}
.aviso-bim{display:flex;align-items:center;gap:10px;background:var(--warn-s);color:#92400e;border:1px solid #fde68a;border-radius:12px;padding:12px 16px;font-size:14px;margin-bottom:14px}
.aviso-bim .svg{width:18px;height:18px;flex-shrink:0}
.reg-topo{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap;margin-bottom:12px}
.reg-topo h2{display:flex;align-items:center;gap:10px;font-size:18px}
.reg-scroll{overflow-x:auto}
.reg-tab{width:100%;border-collapse:collapse;font-size:13.5px}
.reg-tab th{color:var(--muted);font-weight:600;font-size:12.5px;text-align:left;padding:10px 8px;border-bottom:1px solid var(--line);white-space:nowrap}
.reg-tab td{padding:12px 8px;border-bottom:1px solid #f1f5f9;vertical-align:middle;color:var(--ink-2)}
.reg-tab tr:hover td{background:#fafcfb}
.reg-tab td b{color:var(--ink)}
.cont-col{max-width:420px}
.bim-pill{display:inline-block;font-size:11.5px;border:1px solid var(--line);border-radius:999px;padding:3px 9px;color:var(--ink-2);white-space:nowrap}
.olho{background:none;border:1px solid var(--line);border-radius:9px;padding:6px;cursor:pointer;color:var(--ink-2);display:inline-flex}
.olho:hover{background:var(--brand-s);color:var(--brand-e);border-color:var(--brand-l)}
.olho .svg{width:16px;height:16px}
.vazio-td{text-align:center;color:var(--muted);padding:26px!important}
.paginacao{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;font-size:13px;color:var(--muted);margin-top:14px}
.paginacao div{display:flex;gap:6px}
.pg{min-width:32px;height:32px;display:inline-flex;align-items:center;justify-content:center;border-radius:9px;border:1px solid var(--line);color:var(--ink-2);text-decoration:none;font-weight:600}
.pg:hover{background:#f8fafc;text-decoration:none}
.pg-atual{background:#2563eb;color:#fff;border-color:#2563eb}
.reg-modal{width:min(720px,94vw)}
.reg-corpo{padding:18px 22px;max-height:64vh;overflow-y:auto}
.reg-info{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;padding-bottom:16px;border-bottom:1px solid var(--line)}
.reg-info small{display:block;color:var(--muted);font-size:12px}
.reg-info b{font-size:14px;color:var(--ink)}
.reg-corpo h4{margin:18px 0 6px;font-size:13px;color:var(--ink-2)}
.reg-texto{white-space:pre-wrap;line-height:1.6;color:var(--ink);margin:0;font-size:14px}
.freq-scroll{max-height:260px;overflow-y:auto;border:1px solid var(--line);border-radius:12px}
.freq-tab{width:100%;border-collapse:collapse;font-size:13.5px}
.freq-tab td{padding:8px 12px;border-bottom:1px solid #f1f5f9}
.freq-tab .num-col{width:42px;color:var(--muted)}
.freq-tab .st-col{width:56px;text-align:center}
.reg-modal .hor-foot{display:flex;justify-content:space-between;align-items:center;gap:10px}
.reg-form{padding:18px 22px}
.reg-form .form-cheio{grid-column:1/-1}
.chamada summary{display:flex;flex-direction:column;gap:2px}
.chamada summary small{font-weight:400;color:var(--muted)}
.chamada .sub{margin-top:10px}
/* ---------- planejamento (layout do print) ---------- */
.plano-topo{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap;margin-bottom:18px}
.plano-titulo{font-size:24px;color:var(--ink);margin:0 0 4px}
.btn-novo{background:linear-gradient(135deg,#3b82f6,#2563eb);box-shadow:0 6px 16px rgba(37,99,235,.28);padding:11px 18px;border-radius:12px;font-weight:700}
.btn-novo:hover{transform:translateY(-1px)}
.abas{display:inline-flex;gap:4px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:4px;margin-bottom:18px;box-shadow:var(--sh)}
.aba{padding:9px 16px;border-radius:9px;font-size:14px;font-weight:600;color:var(--muted)}
.aba.ativa{background:var(--brand-s);color:var(--brand-e)}
.aba:not(.ativa){cursor:default;opacity:.85}
.kpis-plano{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin-bottom:18px}
.kpi-plano{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px;box-shadow:var(--sh);transition:transform .2s var(--ease),box-shadow .2s}
.kpi-plano:hover{transform:translateY(-2px);box-shadow:var(--sh-h)}
.kpi-plano-icone{width:44px;height:44px;border-radius:12px;background:var(--brand-s);color:var(--brand-e);display:flex;align-items:center;justify-content:center;flex-shrink:0}
.kpi-plano-icone .svg{width:22px;height:22px}
.kpi-plano b{display:block;font-size:26px;color:var(--ink);line-height:1.1;font-variant-numeric:tabular-nums}
.kpi-plano small{display:block;font-size:13px;font-weight:600;color:var(--ink-2)}
.kpi-plano span{font-size:12px;color:var(--muted)}
.plano-filtros{gap:12px}
.plano-filtros select{min-width:190px}
.pill{display:inline-block;color:#fff;font-size:12px;font-weight:700;padding:4px 12px;border-radius:999px}
.pill-aprovado{background:#2f80ed}
.pill-pendente{background:#f59e0b}
.pill-revisao{background:#f97316}
.pill-rascunho{background:#94a3b8}
.lock-txt{display:block;color:var(--danger);font-size:12px;margin-top:6px}
.data-st{display:block;color:var(--muted);font-size:12px;margin-top:2px}
.plano-tab td{vertical-align:middle}
.acoes-col{width:70px;text-align:right}
.acoes-menu{position:relative;display:inline-block}
.acoes-menu summary{list-style:none;cursor:pointer;width:34px;height:34px;border-radius:9px;border:1px solid var(--line);display:inline-flex;align-items:center;justify-content:center;font-size:18px;color:var(--ink-2);user-select:none}
.acoes-menu summary::-webkit-details-marker{display:none}
.acoes-menu summary:hover{background:#f8fafc}
.acoes-lista{position:absolute;right:0;top:40px;z-index:20;min-width:180px;background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 14px 30px rgba(15,23,42,.14);padding:6px;display:flex;flex-direction:column;align-items:stretch}
.acoes-lista a,.link-btn{display:block;text-align:left;padding:9px 12px;border-radius:8px;color:var(--ink-2);font-size:14px;text-decoration:none;background:none;border:0;cursor:pointer;font-family:inherit}
.acoes-lista a:hover,.link-btn:hover{background:#f1f5f9;text-decoration:none}
.link-btn.perigo{color:var(--danger)}
.acoes-lista form{margin:0}
.plano-modal{width:min(780px,95vw)}
.plano-corpo{max-height:66vh;overflow-y:auto;padding:4px 22px 6px}
.plano-secao{padding:16px 0;border-bottom:1px solid var(--line)}
.plano-secao:last-child{border-bottom:0}
.plano-secao h4{margin:0 0 12px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.plano-secao .sub{margin:0 0 10px}
.plano-form .form-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.plano-form .form-grid .form-cheio{grid-column:1/-1}
.plano-form label{font-size:13px;font-weight:600;color:var(--ink-2)}
.plano-form input:disabled{background:#f1f5f9;color:var(--muted)}
.comp-lista{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px;max-height:220px;overflow-y:auto;border:1px solid var(--line);border-radius:12px;padding:10px;background:#fbfcfd}
.comp-item{display:flex;align-items:center;gap:10px;font-weight:500;padding:8px 10px;border-radius:9px;cursor:pointer;margin:0}
.comp-item:hover{background:#fff}
.comp-item input{width:auto;margin:0;accent-color:var(--brand)}
.comp-item span{font-size:13.5px;color:var(--ink-2)}
.comp-item b{color:var(--ink)}
.upload{display:block;margin:0;cursor:pointer}
.upload span{display:flex;align-items:center;justify-content:center;gap:10px;border:1.5px dashed #94a3b8;border-radius:12px;padding:14px;color:var(--ink-2);font-weight:600;background:#f8fafc}
.upload span:hover{border-color:var(--brand);color:var(--brand-e)}
.upload span .svg{width:18px;height:18px}
.upload input{display:none}
.anexo-atual{display:block;margin-top:8px;color:var(--muted)}
.plano-acoes,.plano-acoes-direita{display:flex;gap:10px;flex-wrap:wrap}
.plano-form .plano-acoes{justify-content:flex-end;padding:14px 0 4px}
.plano-modal .hor-foot{justify-content:space-between}
.plano-atalhos{display:flex;gap:10px;flex-wrap:wrap}
@media(max-width:700px){.plano-form .form-grid{grid-template-columns:1fr}}
@media(max-width:760px){.acessos{grid-template-columns:1fr 1fr}.acc{min-height:118px;padding:14px}}
/* ---------- cadastros (turmas, alunos, disciplinas, aulas) ---------- */
.cadastro{padding:14px 18px}
.cadastro summary{cursor:pointer;list-style:none;color:var(--ink);display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.cadastro summary::-webkit-details-marker{display:none}
.cadastro summary::after{content:"+";margin-left:auto;color:var(--brand);font-weight:700;font-size:18px}
.cadastro[open] summary::after{content:"−"}
.cadastro[open] summary{margin-bottom:12px}
.grade-form{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;align-items:end}
.grade-form label{display:flex;flex-direction:column;gap:5px;font-size:12.5px;font-weight:600;color:var(--ink-2)}
.grade-form textarea{resize:vertical}
.grade-form button{align-self:end}
.form-inline{display:inline-flex;margin:0}
.linha-aluno{display:grid;grid-template-columns:2fr 1fr auto;gap:8px;align-items:center;min-width:360px}
.linha-aluno input{padding:8px 10px}
.edita-aula{margin-top:6px}
.edita-aula summary{cursor:pointer;color:var(--brand);font-size:13px;font-weight:600;list-style:none}
.edita-aula summary::-webkit-details-marker{display:none}
.edita-aula form{margin-top:8px}
.edita-aula textarea{min-height:60px}
td .form-inline+.form-inline,td details+.form-inline{margin-top:6px}

.cal-legenda{margin:16px 0}
.cal-legenda>b{display:block;margin-bottom:8px;color:var(--ink)}
.cal-chips{display:flex;flex-wrap:wrap;gap:8px 14px}
.cal-chip{display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:var(--ink-2)}
.cal-chip i,.cal-dot{display:inline-block;width:10px;height:10px;border-radius:50%;flex-shrink:0;margin-right:6px}
.cal-table td{padding:6px 0;border:0;font-size:12.5px;height:30px}
.cal-table th{padding:6px 0;font-size:11px;color:var(--muted);text-align:center}
.cal-marcado{color:#fff;font-weight:700;border-radius:6px}
.cal-fds{background:#f1f5f9;color:var(--muted)}
.cal-fora{color:#cbd5e1}
.mes-head{display:flex;justify-content:space-between;align-items:center;gap:8px}
.mes-badge{background:rgba(255,255,255,.22);border-radius:999px;padding:3px 10px;font-size:11px}
.mes-lista{list-style:none;margin:10px 0 0;padding:0;font-size:12.5px;color:var(--ink-2)}
.mes-lista li{margin:4px 0;display:flex;align-items:flex-start;gap:4px}
.mes-lista small{color:var(--muted)}
.cal-txt-feriado{color:#dc2626}
.kpi-ok b{color:#16a34a}
.kpi-erro b{color:#dc2626}
.pill-sim{background:#1d4ed8}
.pill-nao{background:#16a34a}
.dias-col{text-align:right;white-space:nowrap}
.total-linha td{background:#f8fafc;font-weight:700}
.btn-mini{padding:5px 12px;font-size:12px;border-radius:8px;box-shadow:none}
.btn-mini.perigo{background:#fff;color:#dc2626;border:1px solid #fecaca}
form.inline{display:inline}

.seg{display:inline-flex;background:#eef2f7;border-radius:999px;padding:4px;gap:4px}
.seg-item{display:inline-flex;align-items:center;gap:8px;padding:8px 18px;border-radius:999px;color:var(--ink-2);font-weight:600;font-size:14px;text-decoration:none}
.seg-item.ativa{background:#fff;color:var(--ink);box-shadow:var(--sh)}
.contador{background:#e2e8f0;border-radius:999px;padding:1px 9px;font-size:12px;color:var(--ink-2)}
.com-barra{margin:18px 0 14px}
.com-busca{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:0 14px;margin-bottom:16px}
.com-busca input{border:0;box-shadow:none;padding:12px 0;flex:1;background:transparent}
.com-lista{padding:0;overflow:hidden;min-height:220px}
.com-card{padding:16px 20px;border-bottom:1px solid #f1f5f9}
.com-card p{margin:8px 0 0 48px;line-height:1.6;color:var(--ink-2);white-space:pre-line}
.com-topo{display:flex;align-items:center;gap:12px}
.com-icone{width:36px;height:36px;border-radius:10px;background:#e8f1fb;color:#0876ce;display:inline-flex;align-items:center;justify-content:center}
.com-icone .svg{width:18px;height:18px}
.com-titulo{flex:1}
.com-titulo small{display:block;color:var(--muted)}
.com-topo time{font-size:12px;color:var(--muted)}
.vazio-bloco{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:60px 20px;color:var(--muted);text-align:center}
.vazio-bloco .vazio-icone{width:56px;height:56px;color:#94a3b8}
.vazio-bloco .vazio-icone .svg{width:44px;height:44px}
.vazio-bloco b{color:var(--ink-2);font-size:15px}
.chat-cab{display:flex;justify-content:space-between;align-items:center}
.chat-mais{width:32px;height:32px;border-radius:50%;border:0;background:#e8f1fb;color:#0876ce;font-size:20px;cursor:pointer}
.chat-busca{margin:16px 0}
.conv-texto{flex:1}
.conv-texto b{display:block;font-size:13px}
.conv-texto small{color:var(--muted)}
.chat-vazio-icone{opacity:.35;width:52px;height:52px;margin:0 auto}
.chat-vazio-icone .svg{width:52px;height:52px}

.chat-layout{display:grid;grid-template-columns:320px 1fr;padding:0;overflow:hidden;min-height:520px}
.chat-lista{border-right:1px solid var(--line);padding:18px}
.conversa{display:flex;align-items:center;gap:12px;padding:12px;border-radius:12px;cursor:pointer;transition:background .2s}
.conversa:hover{background:#f1f5f9}
.conv-icone{width:36px;height:36px;border-radius:10px;background:#eef2f7;color:var(--ink-2);display:inline-flex;align-items:center;justify-content:center;font-weight:700;flex-shrink:0}
.conv-icone .svg{width:18px;height:18px}
.chat-vazio{display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--muted);padding:40px}
@media(max-width:800px){.chat-layout{grid-template-columns:1fr}.chat-lista{border-right:0;border-bottom:1px solid var(--line)}}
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
