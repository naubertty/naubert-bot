"""Tema visual do Professor Online: icones, animacoes e interacoes."""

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
  --brand:#4f46e5;--brand-e:#4338ca;--brand-s:#eef2ff;--brand-l:#c7d2fe;
  --ok:#059669;--ok-s:#ecfdf5;--warn:#d97706;--warn-s:#fffbeb;--danger:#dc2626;--danger-s:#fef2f2;
  --ink:#0f172a;--ink-2:#334155;--muted:#64748b;--line:#e5e9f2;--bg:#f5f7fb;--card:#ffffff;
  --side:#0f1633;--side-2:#1b2456;
  --r:16px;--r-s:10px;--sh:0 1px 2px rgba(15,23,42,.04),0 4px 14px rgba(15,23,42,.05);
  --sh-h:0 2px 4px rgba(15,23,42,.05),0 14px 30px rgba(79,70,229,.12);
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
/* ---------- barra lateral (clara) ---------- */
aside{position:sticky;top:0;height:100vh;overflow-y:auto;flex-shrink:0;width:236px;background:#fff;color:var(--ink-2);padding:18px 12px;border-right:1px solid var(--line);transition:width .3s var(--ease),padding .3s var(--ease)}
.logo{display:flex;align-items:center;gap:11px;padding:4px 8px 18px;margin-bottom:6px}
.logo-icone{width:36px;height:36px;border-radius:10px;background:var(--brand);display:flex;align-items:center;justify-content:center;color:#fff;flex-shrink:0}
.logo-icone .svg{width:19px;height:19px}
.logo b{font-size:15px;color:var(--ink);display:block;line-height:1.15}
.logo small{color:var(--muted);font-size:12px}
.nav-grupo{font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#94a3b8;padding:14px 12px 6px}
nav a{display:flex;align-items:center;gap:12px;color:var(--ink-2);padding:9px 12px;border-radius:10px;font-size:14px;font-weight:500;margin:1px 0;transition:background .15s,color .15s}
nav a .svg{width:19px;height:19px;color:#64748b}
nav a:hover{background:#f1f5fb;color:var(--ink);text-decoration:none}
nav a.ativo{background:var(--brand-s);color:var(--brand-e);font-weight:600}
nav a.ativo .svg{color:var(--brand)}
aside .rodape{margin-top:auto;border-top:1px solid var(--line);padding-top:10px}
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
.avatar{width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,#6366f1,#8b5cf6);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:13px;box-shadow:0 4px 12px rgba(99,102,241,.35);flex-shrink:0}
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
/* ---------- dashboard (layout de painel) ---------- */
.dash-topo{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;margin-bottom:18px;flex-wrap:wrap}
.dash-topo h2{font-size:24px;font-weight:700;letter-spacing:-.02em}
.dash-topo .sub{margin:2px 0 0}
.data-hoje{background:#fff;border:1px solid var(--line);border-radius:10px;padding:8px 12px;font-size:13px;color:var(--ink-2);font-weight:500;box-shadow:var(--sh)}
.faixa-alertas{display:flex;gap:8px;flex-wrap:wrap;margin:-4px 0 16px}
.faixa-alertas span a{display:inline-block;background:var(--warn-s);color:#92400e;border:1px solid #fde68a;padding:6px 12px;border-radius:999px;font-size:13px;text-decoration:none}
.faixa-alertas span a b{color:#78350f}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin-bottom:16px}
.kpi{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px;display:flex;gap:14px;align-items:center;box-shadow:var(--sh);transition:box-shadow .2s,transform .2s var(--ease)}
.kpi:hover{box-shadow:var(--sh-h);transform:translateY(-2px)}
.kpi small{font-size:12.5px;color:var(--muted);font-weight:500;display:block}
.kpi .num{display:block;font-size:26px;font-weight:700;color:var(--ink);line-height:1.2;font-variant-numeric:tabular-nums}
.kpi span:not(.kpi-icone){font-size:12px;color:var(--muted)}
.kpi-icone{width:44px;height:44px;border-radius:12px;display:flex;align-items:center;justify-content:center;flex-shrink:0;color:#fff}
.kpi-icone .svg{width:21px;height:21px}
.kpi-icone.azul{background:#3b82f6}.kpi-icone.verde{background:#10b981}.kpi-icone.laranja{background:#f59e0b}.kpi-icone.roxo{background:#8b5cf6}
.rapido{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:18px}
.rapido a{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:11px 13px;color:var(--ink-2);font-size:13.5px;font-weight:600;text-decoration:none;box-shadow:var(--sh);transition:border-color .2s,color .2s,transform .2s var(--ease)}
.rapido a .svg{color:var(--brand);width:18px;height:18px}
.rapido a:hover{border-color:var(--brand-l);color:var(--brand-e);transform:translateY(-2px);text-decoration:none}
.linha{display:grid;gap:16px;margin-bottom:16px}
.l1{grid-template-columns:1.25fr .9fr 1fr}
.l2{grid-template-columns:1fr 1.5fr}
.linha .caixa{margin:0;padding:18px 20px;display:flex;flex-direction:column;min-width:0}
.caixa-topo{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:14px}
.caixa-topo h2{font-size:15px;margin:0}
.caixa-topo a{font-size:13px;font-weight:600;color:var(--brand);text-decoration:none}
.caixa-topo a:hover{text-decoration:underline}
.caixa-topo small{font-size:12px}
.turmas-lista{display:flex;flex-direction:column;gap:4px}
.turma-linha{display:block;padding:10px 8px;border-radius:10px;text-decoration:none;color:var(--ink);transition:background .15s}
.turma-linha:hover{background:#f7f9fd}
.turma-topo{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:8px}
.turma-topo span b{display:block;font-size:14px}
.turma-topo small{font-size:12px}
.pct{font-size:15px;font-variant-numeric:tabular-nums}
.barra-h{height:8px;border-radius:99px;background:#eef2f8;overflow:hidden}
.barra-h i{display:block;height:100%;border-radius:99px;background:var(--brand);transform-origin:left;animation:crescer .9s var(--ease) backwards}
.barra-h i.media{background:#f59e0b}.barra-h i.baixa{background:#ef4444}
.donut-wrap{position:relative;width:150px;height:150px;margin:6px auto 12px}
.donut{width:150px;height:150px}
.donut circle{transition:stroke-dasharray .8s var(--ease)}
.donut-centro{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.donut-centro b{font-size:26px;line-height:1;font-variant-numeric:tabular-nums}
.donut-centro small{font-size:12px}
.donut-vazio{padding:40px 0;text-align:center;color:var(--muted)}
.legenda{list-style:none;margin:0;padding:0;font-size:13px}
.legenda li{display:flex;align-items:center;gap:8px;padding:5px 0;color:var(--ink-2)}
.legenda li b{margin-left:auto;font-variant-numeric:tabular-nums}
.bolinha{width:9px;height:9px;border-radius:50%;flex-shrink:0}
.semana{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;text-align:center}
.semana .dia{padding:8px 0;border-radius:10px}
.semana .dia small{display:block;font-size:11px;color:var(--muted);font-weight:600}
.semana .dia b{display:block;font-size:15px;margin:2px 0 4px;font-weight:600}
.semana .dia.hoje{background:var(--brand);color:#fff}
.semana .dia.hoje small{color:#c7d2fe}
.ponto{display:block;width:5px;height:5px;border-radius:50%;margin:0 auto;background:#3b82f6}
.ponto.vazio{background:transparent}
.semana .dia.hoje .ponto{background:#fff}
.eventos{margin-top:12px;display:flex;flex-direction:column;gap:6px}
.evento{display:flex;gap:12px;align-items:center;padding:9px 10px;border-radius:10px;background:#f7f9fd;text-decoration:none;color:var(--ink)}
.evento:hover{background:var(--brand-s)}
.evento-data{font-size:12px;font-weight:700;color:var(--brand-e);background:#fff;border-radius:8px;padding:5px 7px;min-width:48px;text-align:center}
.evento b{display:block;font-size:13px}
.evento small{font-size:12px}
.pessoas{display:flex;flex-direction:column}
.pessoa{display:flex;align-items:center;gap:12px;padding:10px 4px;border-bottom:1px solid #eef2f8;text-decoration:none;color:var(--ink)}
.pessoa:last-child{border-bottom:0}
.pessoa:hover .pessoa-texto b{color:var(--brand)}
.pessoa-texto{flex:1;min-width:0}
.pessoa-texto b{display:block;font-size:14px}
.pessoa-texto small{font-size:12px}
.avatar-m{width:36px;height:36px;border-radius:50%;background:var(--brand-s);color:var(--brand-e);font-weight:700;font-size:12.5px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.bgrafico{display:grid;grid-template-columns:repeat(7,1fr);gap:10px;align-items:end;height:220px;padding-top:8px}
.bcol{display:flex;flex-direction:column;align-items:center;height:100%;gap:6px}
.bcol b{font-size:12px;color:var(--ink-2);font-variant-numeric:tabular-nums}
.btrilha{flex:1;width:100%;max-width:44px;display:flex;align-items:flex-end;background:#f2f5fb;border-radius:10px;overflow:hidden}
.btrilha i{display:block;width:100%;border-radius:10px;background:linear-gradient(180deg,#6366f1,#4f46e5);transform-origin:bottom;animation:subirbarra .8s var(--ease) backwards}
.bcol small{font-size:12px;font-weight:600}
@keyframes subirbarra{from{transform:scaleY(0)}}
.kanban{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.kcol{background:#f6f8fc;border-radius:14px;padding:12px;display:flex;flex-direction:column;gap:8px;min-height:180px}
.kcol-topo{display:flex;justify-content:space-between;align-items:center;margin-bottom:4px}
.kcol-topo b{font-size:13.5px}
.kcont{background:#fff;border-radius:999px;font-size:12px;font-weight:700;padding:2px 9px;color:var(--ink-2);border:1px solid var(--line)}
.kcol-azul .kcont{color:#1d4ed8}.kcol-verde .kcont{color:#047857}.kcol-vermelho .kcont{color:#b91c1c}
.kcol-azul{background:#f1f6ff}.kcol-verde{background:#effbf5}.kcol-vermelho{background:#fff5f5}
.kcard{background:#fff;border:1px solid var(--line);border-radius:12px;padding:11px 12px;text-decoration:none;color:var(--ink);box-shadow:var(--sh);position:relative;transition:transform .2s var(--ease),box-shadow .2s}
.kcard:hover{transform:translateY(-2px);box-shadow:var(--sh-h);text-decoration:none}
.kcard b{display:block;font-size:13.5px;padding-right:30px}
.kcard small{display:block;font-size:12px;margin-top:2px}
.kavatar{position:absolute;right:10px;bottom:10px;width:24px;height:24px;border-radius:50%;background:var(--brand-s);color:var(--brand-e);font-size:10px;font-weight:700;display:flex;align-items:center;justify-content:center}
.kvazio{color:var(--muted);font-size:12.5px;text-align:center;margin:auto 0;padding:14px 0}
@media(max-width:1180px){.l1{grid-template-columns:1fr 1fr}.l1>.caixa:last-child{grid-column:1/-1}}
@media(max-width:860px){.l1,.l2{grid-template-columns:1fr}}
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
