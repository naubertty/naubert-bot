"""Paginas HTML do clone (visual refinado a partir das referencias do Professor Online)."""
import calendar as _calendario
import html
from datetime import date as _date
from tema import CSS_TEMA, ICONES, JS_TEMA

def e(valor):
    return html.escape(str(valor if valor is not None else ""))

CSS = """
* { box-sizing: border-box; margin:0; font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; }
body { background:#f2f7fc; color:#17233b; display:flex; min-height:100vh; }
a { color:#0876ce; text-decoration:none; }
a:hover { text-decoration:underline; }
aside { width:236px; flex-shrink:0; background:linear-gradient(180deg,#065cab,#0878cf 55%,#075a9e); color:#fff; display:flex; flex-direction:column; padding:18px 12px; position:sticky; top:0; height:100vh; overflow-y:auto; box-shadow:4px 0 24px rgba(7,90,158,.18); z-index:10; }
.logo { padding:2px 8px 18px; border-bottom:1px solid rgba(255,255,255,.20); margin-bottom:12px; display:flex; gap:10px; align-items:center; }
.logo-icone { width:38px; height:38px; border-radius:12px; background:rgba(255,255,255,.18); display:flex; align-items:center; justify-content:center; font-size:19px; flex-shrink:0; }
.logo b { font-size:17px; line-height:1.1; } .logo small { display:block; opacity:.78; font-size:12px; margin-top:2px; }
.nav-grupo { font-size:10px; font-weight:800; letter-spacing:.12em; text-transform:uppercase; color:rgba(255,255,255,.62); padding:12px 12px 5px; }
nav a { display:flex; gap:10px; align-items:center; color:#e8f3fd; padding:9px 12px; border-radius:10px; font-size:14px; margin:2px 0; }
nav a:hover { background:rgba(255,255,255,.13); text-decoration:none; } nav a.ativo { background:rgba(255,255,255,.24); font-weight:700; color:#fff; box-shadow:inset 3px 0 0 #fff; }
aside .rodape { margin-top:auto; border-top:1px solid rgba(255,255,255,.20); padding-top:10px; }
main { flex:1; min-width:0; }
.topo { background:rgba(255,255,255,.96); border-bottom:1px solid #dbe7f3; padding:13px 26px; display:flex; align-items:center; gap:14px; position:sticky; top:0; z-index:5; box-shadow:0 1px 10px rgba(15,60,110,.04); }
.hamb { color:#7b8aa0; font-size:18px; }
.topo h1 { font-size:19px; color:#102a4c; white-space:nowrap; }
.selo-escola { background:#e0efff; color:#075a9e; border:1px solid #bfdcff; font-size:11px; font-weight:800; padding:6px 12px; border-radius:999px; letter-spacing:.2px; max-width:430px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.topo .dir { margin-left:auto; display:flex; align-items:center; gap:14px; }
.topo .dir > a { font-size:17px; }
.avatar { width:38px; height:38px; border-radius:50%; background:linear-gradient(135deg,#2ea3ff,#0876ce); color:#fff; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:13px; box-shadow:0 4px 12px rgba(8,118,206,.28); }
.conteudo { padding:24px 28px 44px; max-width:1220px; margin:0 auto; }
.banner-escola { background:linear-gradient(90deg,#eaf5ff,#f5faff); border:1px solid #bfdcff; border-radius:16px; padding:16px 20px; font-size:15px; margin-bottom:18px; color:#075a9e; }
.cards-topo { display:grid; grid-template-columns:repeat(4,1fr); gap:16px; margin-bottom:26px; }
.card-stat { background:#fff; border:1px solid #dbe7f3; border-radius:16px; padding:18px 20px; box-shadow:0 4px 18px rgba(15,60,110,.045); }
.card-stat small { color:#52627a; font-weight:700; } .card-stat .num { font-size:27px; font-weight:850; margin:8px 0 2px; color:#102a4c; }
.card-stat span { color:#7b8aa0; font-size:12px; }
.stat-topo { display:flex; align-items:flex-start; justify-content:space-between; gap:12px; }
.icone-azul { width:42px; height:42px; border-radius:13px; background:#e3f1ff; color:#0876ce; display:flex; align-items:center; justify-content:center; font-size:20px; flex-shrink:0; }
h2.titulo-secao { font-size:17px; margin:26px 0 14px; color:#102a4c; }
.acesso { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin-bottom:8px; }
.acesso a { border-radius:16px; padding:20px; color:#17233b; min-height:118px; display:flex; flex-direction:column; background:#fff; border:1px solid #dbe7f3; box-shadow:0 4px 18px rgba(15,60,110,.045); position:relative; }
.acesso a:hover { text-decoration:none; border-color:#9fd0ff; transform:translateY(-1px); }
.acesso .icone { width:44px; height:44px; border-radius:13px; background:#e3f1ff; color:#0876ce; display:flex; align-items:center; justify-content:center; font-size:20px; margin-bottom:13px; }
.acesso b { font-size:16px; color:#102a4c; } .acesso small { color:#7b8aa0; font-size:13px; margin-top:3px; }
.acesso .conta { position:absolute; top:18px; right:18px; font-size:13px; font-weight:800; color:#0876ce; background:#eaf5ff; border-radius:999px; padding:3px 9px; }
.acesso .seta { position:absolute; right:18px; bottom:16px; color:#9fb2c8; }
.azul,.verde,.roxo,.laranja,.ceu,.rosa{background:#fff}
.caixa { background:#fff; border:1px solid #dbe7f3; border-radius:16px; padding:22px; margin-bottom:18px; box-shadow:0 4px 18px rgba(15,60,110,.045); }
.caixa h2 { font-size:19px; color:#102a4c; } .caixa .sub { color:#7b8aa0; font-size:13px; margin:4px 0 16px; line-height:1.5; }
table { width:100%; border-collapse:collapse; font-size:14px; }
th,td { text-align:left; padding:11px 12px; border-bottom:1px solid #edf3f9; vertical-align:middle; }
th { color:#73849c; font-size:11px; text-transform:uppercase; letter-spacing:.5px; }
tbody tr:hover td { background:#f8fbff; }
input,select,textarea { width:100%; padding:11px 12px; border:1px solid #cfdce9; border-radius:10px; font-size:14px; background:#fff; color:#17233b; }
input:focus,select:focus,textarea:focus { outline:3px solid #d8edff; border-color:#0783df; }
label { display:block; font-size:13px; font-weight:700; margin:12px 0 5px; color:#24344d; }
button, .btn { display:inline-block; background:linear-gradient(135deg,#1595f2,#0876ce); color:#fff; border:0; padding:11px 20px; border-radius:10px; font-size:14px; font-weight:750; cursor:pointer; box-shadow:0 5px 14px rgba(8,118,206,.20); }
button:hover,.btn:hover{background:linear-gradient(135deg,#087fdc,#0068bd); text-decoration:none}
.btn-sec { background:#eef4fa; color:#31506f; box-shadow:none; border:1px solid #d4e3f0; } .btn-sec:hover{background:#e1eef8}
.tag { background:#e0efff; color:#075a9e; font-size:11px; font-weight:750; padding:4px 10px; border-radius:999px; }
.erro { background:#fee2e2; color:#991b1b; border-radius:10px; padding:12px 16px; margin-bottom:16px; font-size:14px; }
.ok { background:#e0f2fe; color:#075985; border:1px solid #bae6fd; border-radius:10px; padding:12px 16px; margin-bottom:16px; font-size:14px; }
.grid-turmas { display:grid; grid-template-columns:repeat(auto-fill,minmax(300px,1fr)); gap:16px; }
.card-turma { border:1px solid #dbe7f3; border-radius:16px; padding:20px; background:#fff; box-shadow:0 4px 18px rgba(15,60,110,.045); }
.card-turma b { font-size:16px; color:#102a4c; } .card-turma small { color:#7b8aa0; display:block; margin:5px 0 12px; }
.turma-meta { display:flex; gap:16px; flex-wrap:wrap; color:#64748b; font-size:13px; margin:14px 0 18px; }
.turma-acoes { display:grid; grid-template-columns:1fr auto; gap:10px; }
.turma-acoes .btn { text-align:center; }
.login-wrap { display:flex; min-height:100vh; width:100%; }
.login-lado { width:42%; background:linear-gradient(160deg,#0878cf,#065cab 55%,#074f8c); color:#fff; display:flex; flex-direction:column; justify-content:center; padding:48px; }
.login-lado h1 { font-size:30px; margin-bottom:10px; } .login-form { flex:1; display:flex; align-items:center; justify-content:center; background:#f9fafb; }
.login-form .caixa { width:min(420px,92%); }
.demo { background:#fffbeb; border:1px solid #fcd34d; border-radius:10px; padding:12px 14px; font-size:12.5px; margin-top:18px; line-height:1.7; }
.barra { height:9px; background:#e3edf6; border-radius:99px; overflow:hidden; min-width:90px; }
.barra i { display:block; height:100%; background:#1595f2; border-radius:99px; }
.barra i.baixa { background:#ef4444; } .barra i.media { background:#f59e0b; }
.grid2 { display:grid; grid-template-columns:1fr 1fr; gap:18px; }
.grid3 { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin-bottom:18px; }
.tag-amarela { background:#fef3c7; color:#92400e; } .tag-vermelha { background:#fee2e2; color:#991b1b; }
.tag-azul { background:#dbeafe; color:#1e40af; } .tag-cinza { background:#e5e7eb; color:#374151; }
.tag { white-space:nowrap; display:inline-block; }
.btn-perigo { background:#dc2626; } .btn-perigo:hover { background:#b91c1c; }
.btn-demo { width:100%; text-align:left; background:#fff; color:#075a9e; border:1px solid #bfdcff; margin-top:8px; box-shadow:none; }
.btn-demo:hover { background:#eaf5ff; } .btn-demo small { display:block; color:#6b7280; font-weight:400; }
.form-grid { display:grid; grid-template-columns:1fr 1fr; gap:0 16px; }
.form-cheio { grid-column:1 / -1; }
.login-lado .selo-demo { display:inline-block; background:rgba(255,255,255,.18); border:1px solid rgba(255,255,255,.4); padding:5px 12px; border-radius:999px; font-size:12px; font-weight:700; margin-bottom:18px; }
nav a { padding:8px 12px; }
.hero-escola { background:linear-gradient(120deg,#0878cf,#075a9e); color:#fff; border-radius:18px; padding:22px 24px; margin-bottom:18px; display:flex; align-items:center; gap:18px; box-shadow:0 12px 28px rgba(8,118,206,.22); }
.hero-escola .icone-azul { background:rgba(255,255,255,.18); color:#fff; width:52px; height:52px; font-size:24px; }
.hero-escola h2 { font-size:21px; margin-bottom:3px; } .hero-escola p { color:#d8edff; font-size:13px; }
.hero-escola .ano { margin-left:auto; background:rgba(255,255,255,.16); border:1px solid rgba(255,255,255,.28); padding:7px 12px; border-radius:999px; font-weight:800; font-size:12px; white-space:nowrap; }
.alerta-lista { list-style:none; } .alerta-lista li { padding:11px 0; border-bottom:1px solid #edf3f9; font-size:14px; line-height:1.45; } .alerta-lista li:last-child{border-bottom:0}
.mini-lista { list-style:none; } .mini-lista li { padding:10px 0; border-bottom:1px solid #edf3f9; line-height:1.45; font-size:14px; } .mini-lista li:last-child{border-bottom:0}
.tabs { display:flex; gap:8px; align-items:center; flex-wrap:wrap; margin-bottom:16px; }
.tab { background:#fff; border:1px solid #dbe7f3; color:#52627a; border-radius:999px; padding:8px 14px; font-size:13px; font-weight:750; }
.tab.ativa { background:#e0efff; color:#075a9e; border-color:#9fd0ff; }
.tab.inativa { opacity:.62; }
.filtro-barra { display:flex; gap:12px; flex-wrap:wrap; align-items:end; }
.filtro-barra label { margin-top:0; }
.empty { text-align:center; color:#7b8aa0; padding:42px 18px; } .empty .vazio-icone { font-size:42px; opacity:.45; margin-bottom:10px; }
.search-box { position:relative; } .search-box span { position:absolute; left:12px; top:50%; transform:translateY(-50%); color:#8ca0b8; } .search-box input { padding-left:36px; }
.chat-layout { display:grid; grid-template-columns:330px 1fr; min-height:560px; overflow:hidden; padding:0; }
.chat-lista { border-right:1px solid #dbe7f3; padding:20px; }
.chat-vazio { display:flex; flex-direction:column; align-items:center; justify-content:center; color:#7b8aa0; text-align:center; padding:30px; }
.conversa { display:flex; gap:12px; padding:13px 10px; border-radius:12px; align-items:flex-start; } .conversa:hover { background:#f4f9ff; }
.conversa .conv-icone { width:38px; height:38px; border-radius:50%; background:#e3f1ff; color:#0876ce; display:flex; align-items:center; justify-content:center; flex-shrink:0; }
.tutorial-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; }
.tutorial-card { background:#fff; border:1px solid #dbe7f3; border-radius:16px; padding:20px; box-shadow:0 4px 18px rgba(15,60,110,.045); }
.tutorial-card summary { cursor:pointer; list-style:none; } .tutorial-card summary::-webkit-details-marker{display:none}
.tutorial-card ol { margin:14px 0 0 20px; line-height:1.8; color:#52627a; font-size:13px; }
.cal-resumo { display:grid; grid-template-columns:repeat(4,1fr); gap:16px; margin-bottom:18px; }
.cal-grid { display:grid; grid-template-columns:1fr 1fr; gap:16px; }
.mes-card { background:#fff; border:1px solid #dbe7f3; border-radius:16px; overflow:hidden; box-shadow:0 4px 18px rgba(15,60,110,.045); }
.mes-head { background:linear-gradient(90deg,#1595f2,#0876ce); color:#fff; padding:12px 16px; display:flex; justify-content:space-between; font-weight:850; letter-spacing:.04em; }
.mes-corpo { display:grid; grid-template-columns:1.15fr .85fr; min-height:245px; }
.cal-table { font-size:11px; } .cal-table th,.cal-table td { padding:5px 3px; text-align:center; border-bottom:0; }
.cal-table td { border-radius:6px; color:#52627a; } .cal-table td.evento { background:#dbeafe; color:#075a9e; font-weight:800; }
.cal-table td.ferias { background:#38a8f5; color:#fff; font-weight:750; } .cal-table td.feriado { background:#fee2e2; color:#991b1b; font-weight:750; }
.cal-table td.formacao { background:#fde68a; color:#92400e; font-weight:750; } .cal-table td.especial { background:#dcfce7; color:#166534; font-weight:800; }
.mes-eventos { padding:14px 16px; font-size:12px; line-height:1.65; color:#52627a; border-left:1px solid #edf3f9; }
.perfil-grid { display:grid; grid-template-columns:1fr 1fr; gap:18px; align-items:start; }
.perfil-avatar { width:86px; height:86px; font-size:26px; margin-bottom:12px; }
.campo-falso { background:#f4f8fc; border:1px solid #dbe7f3; border-radius:10px; padding:11px 12px; color:#52627a; font-size:14px; }
.resumo-notas td.media { font-weight:850; color:#075a9e; }
@media (max-width:1100px){ .tutorial-grid{grid-template-columns:repeat(2,1fr)} .cal-grid{grid-template-columns:1fr} }
@media (max-width:900px){ .grid2,.grid3,.form-grid,.perfil-grid{grid-template-columns:1fr} .cal-resumo{grid-template-columns:repeat(2,1fr)} .chat-layout{grid-template-columns:1fr} .chat-lista{border-right:0;border-bottom:1px solid #dbe7f3} }
@media (max-width:900px){ .cards-topo{grid-template-columns:repeat(2,1fr)} .acesso{grid-template-columns:1fr} aside{width:64px} aside .logo small, nav a span, aside .rodape span{display:none} .login-lado{display:none} }
"""

NAV_PRINCIPAL = [
    ("dashboard", "Dashboard", "▦"), ("preencher", "Área do Professor", "✎"), ("turmas", "Minhas Turmas", "👥"),
    ("diario", "Diário de Classe", "📖"), ("planejamento", "Planejamento", "🗓"),
    ("avaliacoes", "Avaliações", "🏅"), ("calendario", "Calendário", "📅"),
    ("comunicados", "Comunicados", "✉"), ("batepapo", "Bate-Papo", "💬"),
    ("tutorial", "Tutorial", "❔"),
]
NAV_GESTAO = [
    ("notas", "Lançar Notas", "✏️"), ("boletim", "Boletim", "🎓"),
]
NAV_REDE = [
    ("escolas", "Escolas conectadas", "🏫"), ("importar", "Importar do EduGestão", "⤒"),
    ("usuarios", "Usuários e acessos", "🔐"), ("ano-letivo", "Ano Letivo", "🗓"), ("auditoria", "Auditoria", "🧾"),
]
ITENS_GESTAO = {"usuarios", "ano-letivo", "auditoria"}
NAV = NAV_PRINCIPAL + NAV_GESTAO + NAV_REDE

LOGIN_DEMO = [
    # chave do /login-demo/<chave>, nome ficticio, escola (slug), cpf, senha, rotulo do botao
    ("maria", "Maria José da Silva", "escola-paroquial-padre-pio", "11111111111", "prof123",
     "👩‍🏫 Maria José — Professora, Escola Paroquial Padre Pio"),
    ("carlos", "Carlos Eduardo Pereira", "escola-exemplo", "22222222222", "prof123",
     "👨‍🏫 Carlos Eduardo — Professor, escola parceira"),
    ("ana", "Ana Paula Ribeiro", "escola-paroquial-padre-pio", "00000000000", "admin123",
     "🧭 Ana Paula — Gestora da rede (qualquer escola)"),
    ("fernanda", "Fernanda Costa", "escola-paroquial-padre-pio", "33333333333", "coord123",
     "🧭 Fernanda Costa — Coordenadora (corrige planos), Padre Pio"),
    ("ricardo", "Ricardo Almeida", "escola-exemplo", "44444444444", "coord123",
     "🧭 Ricardo Almeida — Coordenador, escola parceira"),
]


CSS += CSS_TEMA


def fmt(valor, casas=1):
    if valor is None:
        return "—"
    return str(round(float(valor), casas)).replace(".", ",")


def tag_situacao(s):
    cor = {"Aprovado": "tag", "Recuperação": "tag tag-amarela", "Risco por faltas": "tag tag-vermelha",
           "Abaixo da média": "tag tag-vermelha", "Sem notas": "tag tag-cinza"}.get(s, "tag tag-cinza")
    return f'<span class="{cor}">{e(s)}</span>'


def barra(pct, baixa_em=75):
    if pct is None:
        return "<span style='color:#9ca3af'>sem registros</span>"
    classe = "baixa" if pct < baixa_em else ("media" if pct < 85 else "")
    largura = max(0, min(100, pct))
    return f"<div class='barra'><i class='{classe}' style='width:{largura:.0f}%'></i></div><small>{fmt(pct)}%</small>"


SCRIPT_TOKEN = """
<script>(function(){var t=null;try{t=new URL(location.href).searchParams.get('s');}catch(e){}
if(!t){try{t=sessionStorage.getItem('po_token');}catch(e){}}
if(!t){try{t=localStorage.getItem('po_token');}catch(e){}}
if(t){try{sessionStorage.setItem('po_token',t);}catch(e){} try{localStorage.setItem('po_token',t);}catch(e){}
document.addEventListener('click',function(e){var a=e.target&&e.target.closest?e.target.closest('a[href]'):null;if(!a)return;
try{if(a.href.indexOf('/sair')>-1){var sairUrl=new URL(a.href);sairUrl.searchParams.set('s',t);a.href=sairUrl.toString();try{sessionStorage.removeItem('po_token');}catch(err){}try{localStorage.removeItem('po_token');}catch(err){}return;}
if(a.origin===location.origin&&a.pathname.indexOf('/login-demo/')!==0){var url=new URL(a.href);if(!url.searchParams.get('s')){url.searchParams.set('s',t);a.href=url.toString();}}}catch(err){}},true);
document.addEventListener('submit',function(e){try{var url=new URL(e.target.action||location.href);if(url.origin===location.origin&&!url.searchParams.get('s')){url.searchParams.set('s',t);e.target.action=url.toString();}}catch(err){}},true);}})();</script>
"""


def _links_nav(p, itens, ativo):
    return "".join(
        f'<a href="{p}/{slug}" class="{"ativo" if slug==ativo else ""}"><span class="ic">{ICONES.get(slug, ic)}</span><span>{rot}</span></a>'
        for slug, rot, ic in itens)


def layout(titulo, ctx, conteudo, ativo="dashboard"):
    p = ctx["prefixo"]
    u = ctx["usuario"]
    ini = "".join(x[0] for x in u["nome"].split()[:2]).upper()
    nav_rede = NAV_REDE if u["papel"] in ("coordenador", "gestor") else [i for i in NAV_REDE if i[0] not in ITENS_GESTAO]
    links = (
        _links_nav(p, NAV_PRINCIPAL, ativo)
        + '<div class="nav-grupo">Notas e desempenho</div>' + _links_nav(p, NAV_GESTAO, ativo)
        + '<div class="nav-grupo">Rede municipal</div>' + _links_nav(p, nav_rede, ativo)
    )
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)} · Professor Online</title><style>{CSS}</style></head><body>
<aside><div class="logo"><span class="logo-icone">🎓</span><span><b>Professor Online</b><small>Diário de Classe</small></span></div>
<nav>{links}</nav>
<div class="rodape"><nav>
<a href="{p}/perfil" class="{"ativo" if ativo=="perfil" else ""}"><span>👤</span><span>Meu Perfil</span></a>
<a href="{p}/sair"><span>↩</span><span>Sair</span></a></nav></div></aside>
<main><div class="topo"><button type="button" class="hamb" aria-label="Recolher ou abrir menu">☰</button><h1>{e(titulo)}</h1>
<span class="selo-escola" title="Escola ativa">🏫 {e(ctx['escola']['nome'])}</span>
<div class="dir"><a href="{p}/comunicados" title="Comunicados">🔔</a>
<div style="text-align:right;line-height:1.15"><b style="font-size:13px">{e(u['nome'])}</b><br><small style="color:#7b8aa0">{e(u['papel'])}</small></div>
<div class="avatar">{e(ini)}</div></div></div>
<div class="conteudo">{conteudo}</div></main>{SCRIPT_TOKEN}{JS_TEMA}</body></html>"""


def pagina_login(escolas_lista, slug_sel="", erro=""):
    principal = next((x for x in escolas_lista if x["slug"] == "escola-paroquial-padre-pio"),
                     escolas_lista[0] if escolas_lista else None)
    slug_efetivo = slug_sel or (principal["slug"] if principal else "")
    opcoes = "".join(f'<option value="{e(x["slug"])}" {"selected" if x["slug"]==slug_efetivo else ""}>{e(x["nome"])}</option>' for x in escolas_lista)
    nome_principal = principal["nome"] if principal else "ESCOLA PAROQUIAL PADRE PIO"
    botoes_demo = ""
    for chave, nome, slug, cpf, senha, rotulo in LOGIN_DEMO:
        # Link direto (GET /login-demo/<perfil>): entra na hora, sem POST de formulario.
        botoes_demo += f"""<a class="btn btn-demo" href="/login-demo/{e(chave)}">{e(rotulo)}<small>CPF fictício {e(cpf)} · clique e entre direto no dashboard</small></a>"""
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Entrar · Professor Online</title><style>{CSS}</style></head><body>
<div class="login-wrap"><div class="login-lado">
<span class="selo-demo">🧪 AMBIENTE FICTÍCIO DE DEMONSTRAÇÃO</span>
<div style="font-size:44px;margin-bottom:8px">🎓</div>
<h1>Professor Online</h1>
<p>Diário de Classe Digital — Secretaria Municipal de Educação de Lago Verde/MA.<br><br>
Escola principal desta demonstração: <b>{e(nome_principal)}</b>.<br><br>
As escolas da rede trabalham <b>simultaneamente no mesmo sistema</b>, cada uma com seus dados isolados: turmas, planos de aula, notas, faltas e comunicados.</p>
<p style="margin-top:22px;font-size:13px;opacity:.85">Nomes, CPFs, alunos e notas desta tela são <b>totalmente fictícios</b>, criados só para testar o sistema.</p></div>
<div class="login-form"><div class="caixa"><h2>Entrar no Diário de Classe</h2><p class="sub">Informe a escola, o CPF e a senha.</p>
{"<div class='erro'>"+e(erro)+"</div>" if erro else ""}
<form method="post" action="/login">
<label>Escola</label><select name="escola_slug" required>{opcoes}</select>
<label>CPF</label><input name="cpf" inputmode="numeric" autocomplete="username" required placeholder="Somente números">
<label>Senha</label><input name="senha" type="password" autocomplete="current-password" required>
<div style="margin-top:18px"><button type="submit" style="width:100%">Entrar</button></div></form>
<p style="margin-top:12px;font-size:13px;color:#6b7280;text-align:center">Problemas para acessar? (fictício) — no sistema real, contate a Secretaria.</p>
<div class="demo"><b>⚠ Login fictício — clique em um perfil para testar sem digitar:</b>{botoes_demo}
<span style="color:#92400e">Ou digite: prof123 (professores) · coord123 (coordenação) · admin123 (gestora)</span></div>
</div></div></div></body></html>"""


def pagina_dashboard(ctx, resumo, turmas_lista, total_turmas_escola, stats=None):
    p, esc_nome = ctx["prefixo"], ctx["escola"]["nome"]
    stats = stats or {}
    cont_turmas = {pt["turma"]["id"]: pt["alunos"] for pt in stats.get("por_turma", [])}
    turma_cards = "".join(f"""
      <div class="card-turma"><div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start"><b>{e(t['nome'])}</b><span class="tag">{'Regente' if t['regente'] else 'Professor'}</span></div>
      <small>{e(t['serie'])} · Turno: {e(t['turno'])}</small>
      <div class="turma-meta"><span>👥 {cont_turmas.get(t['id'], 0)} alunos</span><span>📖 Ano 2026</span></div>
      <div class="turma-acoes"><a class="btn" href="{p}/diario?turma_id={t['id']}">📖 Diário</a><a class="btn btn-sec" href="{p}/turmas/{t['id']}">👥 Alunos</a></div></div>"""
        for t in turmas_lista) or "<p>Nenhuma turma.</p>"
    # desempenho por turma (media de notas + frequencia), estilo painel de turma dos sistemas escolares
    linhas_turma = ""
    for pt in stats.get("por_turma", []):
        t = pt["turma"]
        linhas_turma += (f"<tr><td><b>{e(t['nome'])}</b><br><small style='color:#6b7280'>{pt['alunos']} alunos · {pt['planos_semana']} plano(s) na semana</small></td>"
                         f"<td>{fmt(pt['media'])}</td><td style='min-width:150px'>{barra(pt['frequencia'])}</td>"
                         f"<td>{pt['faltas']}</td>"
                         f"<td><a href='{p}/boletim?turma_id={t['id']}'>Boletim</a> · <a href='{p}/diario?turma_id={t['id']}'>Diário</a></td></tr>")
    top_faltas = "".join(
        f"<tr><td><a href=\"{p}/boletim/aluno/{b['aluno']['id']}\">{e(b['aluno']['nome'])}</a></td>"
        f"<td>{b['faltas']} falta(s) ({b['justificadas']} justif.)</td><td style='min-width:130px'>{barra(b['frequencia'])}</td>"
        f"<td>{tag_situacao(b['situacao'])}</td></tr>" for b in stats.get("top_faltas", [])) or "<tr><td colspan='4'>Sem lançamentos de frequência.</td></tr>"
    prox_av = "".join(f"<li><b>{e(a['titulo'])}</b> — {e(a['disciplina'])} · {fmt(a['media']) if a['media'] is not None else 'sem notas'} <small style='color:#6b7280'>({e(a['data'])})</small></li>"
                      for a in stats.get("proximas_avaliacoes", [])) or "<li>Nenhuma avaliação futura.</li>"
    prox_pl = "".join(f"<li><b>{e(pl['disciplina'])}</b> — {e(pl['turma_nome'])} <small style='color:#6b7280'>({e(pl['data_aula'])})</small> <a href=\"{p}/planejamento/{pl['id']}\">ver plano</a></li>"
                      for pl in stats.get("planos_proximos", [])) or "<li>Nenhum plano próximo. <a href='" + p + "/planejamento'>Criar plano de aula</a></li>"
    rec_com = "".join(f"<li><b>{e(c['titulo'])}</b> <small style='color:#6b7280'>· {e(c['criado_em'])}</small></li>"
                      for c in stats.get("comunicados_recentes", [])) or "<li>Sem comunicados.</li>"
    alertas = []
    if stats.get("em_risco"):
        alertas.append(f"⚠ <b>{stats['em_risco']}</b> aluno(s) abaixo de 75% de frequência (<a href='{p}/boletim'>ver boletim</a>)")
    if stats.get("sem_notas"):
        alertas.append(f"✏️ <b>{stats['sem_notas']}</b> aluno(s) ainda sem nenhuma nota (<a href='{p}/notas'>lançar notas</a>)")
    if stats.get("abaixo_media"):
        alertas.append(f"📉 <b>{stats['abaixo_media']}</b> aluno(s) com média abaixo de 6,0")
    if stats.get("planos_rascunho"):
        alertas.append(f"🗓 <b>{stats['planos_rascunho']}</b> plano(s) em rascunho aguardando revisão (<a href='{p}/planejamento'>planejamento</a>)")
    caixa_alertas = (f"<div class='caixa'><h2>🔎 Conferir antes do relatório</h2>"
                     f"<p class='sub'>Alertas calculados dos lançamentos desta escola</p><ul class='alerta-lista'>"
                     + "".join(f"<li>{a}</li>" for a in alertas) + "</ul></div>") if alertas else ""
    conteudo = f"""
    <section class="hero-escola"><span class="icone-azul">🏫</span><div><h2>{e(esc_nome)}</h2><p>Escola ativa · Secretaria Municipal de Educação de Lago Verde/MA · dados isolados por escola</p></div><span class="ano">Ano letivo 2026 · ambiente fictício</span></section>
    <div class="cards-topo">
      <div class="card-stat"><div class="stat-topo"><div><small>Turmas</small><div class="num">{resumo['turmas']}</div><span>turmas atribuídas a você</span></div><span class="icone-azul">👥</span></div></div>
      <div class="card-stat"><div class="stat-topo"><div><small>Alunos</small><div class="num">{resumo['alunos']}</div><span>alunos nas suas turmas</span></div><span class="icone-azul">🎒</span></div></div>
      <div class="card-stat"><div class="stat-topo"><div><small>Aulas</small><div class="num">{resumo.get('aulas_registradas', resumo['aulas_hoje'])}</div><span>registros de diário · {stats.get('faltas_hoje',0)} falta(s) hoje</span></div><span class="icone-azul">📖</span></div></div>
      <div class="card-stat"><div class="stat-topo"><div><small>Avaliações</small><div class="num">{resumo['pendentes']}</div><span>notas pendentes · {resumo.get('avaliacoes_total', 0)} avaliação(ões) no total</span></div><span class="icone-azul">🏅</span></div></div>
    </div>
    <h2 class="titulo-secao">Acesso Rápido</h2>
    <div class="acesso">
      <a href="{p}/turmas"><span class="conta">{total_turmas_escola} na escola</span><span class="icone">👥</span><b>Minhas Turmas</b><small>Visualize turmas, alunos e horários</small><span class="seta">›</span></a>
      <a href="{p}/diario"><span class="icone">📖</span><b>Diário de Classe</b><small>Registre frequência, faltas e conteúdo</small><span class="seta">›</span></a>
      <a href="{p}/planejamento"><span class="icone">🗓</span><b>Planejamento</b><small>Planos de aula alinhados à BNCC</small><span class="seta">›</span></a>
      <a href="{p}/avaliacoes"><span class="conta">{resumo['pendentes']} pendente(s)</span><span class="icone">🏅</span><b>Avaliações</b><small>Provas, trabalhos, notas e médias</small><span class="seta">›</span></a>
      <a href="{p}/calendario"><span class="icone">📅</span><b>Calendário</b><small>Períodos letivos, eventos e feriados</small><span class="seta">›</span></a>
      <a href="{p}/comunicados"><span class="icone">✉</span><b>Comunicados</b><small>Ofícios e mensagens da escola</small><span class="seta">›</span></a>
    </div>
    <div class="grid3" style="margin-top:18px">
      <div class="card-stat"><small>Média geral</small><div class="num">{fmt(stats.get('media_geral'))}</div><span>notas lançadas · escala 0–10</span></div>
      <div class="card-stat"><small>Frequência geral</small><div class="num">{fmt(stats.get('frequencia_geral'))}%</div><span>meta mínima de 75% (LDB)</span>{barra(stats.get('frequencia_geral')) if stats.get('frequencia_geral') is not None else ''}</div>
      <div class="card-stat"><small>Precisam de atenção</small><div class="num">{stats.get('em_risco',0) + stats.get('sem_notas',0) + stats.get('abaixo_media',0)}</div><span>risco por faltas, sem notas ou abaixo da média</span></div>
    </div>
    <div class="grid2" style="margin-top:18px">
      <div class="caixa"><h2>📊 Desempenho por turma</h2><p class="sub">Média das notas e frequência acumulada registrada</p>
        <table><tr><th>Turma</th><th>Média</th><th>Frequência</th><th>Faltas</th><th></th></tr>{linhas_turma or '<tr><td colspan="5">Sem turmas.</td></tr>'}</table></div>
      <div>{caixa_alertas}<div class="caixa"><h2>🚩 Alunos com mais faltas</h2><p class="sub">Clique no aluno para abrir o boletim dele</p>
        <table><tr><th>Aluno</th><th>Faltas</th><th>Frequência</th><th>Situação</th></tr>{top_faltas}</table></div></div>
    </div>
    <div class="grid3">
      <div class="caixa"><h2>🗓 Próximos planos</h2><ul class="mini-lista">{prox_pl}</ul></div>
      <div class="caixa"><h2>🏅 Próximas avaliações</h2><ul class="mini-lista">{prox_av}</ul></div>
      <div class="caixa"><h2>✉ Comunicados recentes</h2><ul class="mini-lista">{rec_com}</ul></div>
    </div>
    <div class="caixa"><h2>Minhas Turmas</h2><p class="sub">Turmas atribuídas a você neste ano letivo</p>
    <div class="grid-turmas">{turma_cards}</div></div>"""
    return layout("Dashboard", ctx, conteudo, "dashboard")


def pagina_preencher(ctx, itens, planos):
    """Area do Professor: o que preencher, em que ordem, e o que falta."""
    p = ctx["prefixo"]
    papel = ctx["usuario"]["papel"]
    eh_coord = papel in ("coordenador", "gestor")
    cards = ""
    for it in itens:
        t = it["turma"]
        previstas, dadas = it['planos_total'], it['aulas_registradas']
        pct = round(100 * dadas / previstas) if previstas else None
        if previstas and dadas >= previstas:
            status_diario = '<span class="tag">Diário em dia</span>'
        elif dadas:
            status_diario = '<span class="tag tag-amarela">Diário em digitação</span>'
        else:
            status_diario = '<span class="tag tag-cinza">Sem registros</span>'
        cards += f"""<div class="caixa"><div style="display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap">
          <div><h2>{e(t['nome'])}</h2><p class="sub">{e(t['serie'])} · {e(t['turno'])} · {it['alunos']} alunos</p></div>
          <span style="display:flex;gap:8px;align-items:flex-start">{status_diario}<span class="tag">Média da turma: {fmt(it['media'])}</span></span></div>
          <table><tr><th>Etapa do preenchimento</th><th>Situação nesta turma</th><th></th></tr>
          <tr><td>1 · Planejamento (BNCC)</td><td>{it['planos_total']} plano(s) · {it['planos_validados']} validado(s) · {it['planos_pendentes']} aguardando correção · {it['planos_devolvidos']} devolvido(s)</td><td><a href="{p}/planejamento?turma_id={t['id']}">Abrir</a></td></tr>
          <tr><td>2 · Aulas e frequência</td><td>{dadas} aula(s) dada(s) de {previstas} prevista(s) no planejamento{f' · {pct}% cumprido' if pct is not None else ''}</td><td><a href="{p}/diario?turma_id={t['id']}">Registrar</a></td></tr>
          <tr><td>3 · Avaliações e notas</td><td>{it['avaliacoes']} avaliação(ões) · {it['notas_pendentes']} nota(s) pendente(s)</td><td><a href="{p}/avaliacoes?turma_id={t['id']}">Lançar</a></td></tr>
          <tr><td>4 · Boletim (conferência)</td><td>Médias, faltas e frequência calculados dos lançamentos</td><td><a href="{p}/boletim?turma_id={t['id']}">Conferir</a></td></tr></table></div>"""
    fila = ""
    for pl in planos:
        if pl["status"] in ("Pendente", "Devolvido"):
            fila += (f"<tr><td>{e(pl['data_aula'] or '—')}</td><td><b>{e(pl['disciplina'])}</b><br><small>{e(pl['turma_nome'])} · {e(pl['professor_nome'] or '')}</small></td>"
                     f"<td>{e(pl['objeto_conhecimento'] or pl['unidade_tematica'] or '')}</td><td>{tag_status_plano(pl['status'])}</td>"
                     f"<td><a href='{p}/planejamento/{pl['id']}'>{'Corrigir / validar' if eh_coord else 'Ver / ajustar'}</a></td></tr>")
    titulo_fila = "Fila da coordenação — planos para corrigir" if eh_coord else "Meus planos aguardando correção / devolvidos"
    if eh_coord:
        titulo_area = "Acompanhamento da coordenação — preenchimento e correção"
        texto_area = ("Aqui a coordenação acompanha o mesmo preenchimento do professor: plano de aula enviado, aulas/conteúdo registrados, "
                      "avaliações e boletim. Para corrigir, abra um plano <b>Pendente</b>, confira a habilidade BNCC e o objeto de conhecimento, "
                      "e registre a decisão: <b>Validado</b> ou <b>Devolvido</b> com parecer escrito para o professor ajustar.")
        botoes_area = (f'<a class="btn" href="{p}/planejamento?status=Pendente">1 · Corrigir planos pendentes</a>'
                       f'<a class="btn btn-sec" href="{p}/diario">2 · Acompanhar diário</a>'
                       f'<a class="btn btn-sec" href="{p}/avaliacoes">3 · Acompanhar avaliações</a>'
                       f'<a class="btn btn-sec" href="{p}/boletim">4 · Conferir boletim</a>')
    else:
        titulo_area = "Área do Professor — como preencher o diário"
        texto_area = ("Fluxo dos diários online reais, na ordem de trabalho: <b>1)</b> monte o plano de aula (BNCC) e envie para a coordenação; "
                      "<b>2)</b> registre a aula (conteúdo ministrado) e faça a chamada — todos entram como presentes, você só marca as faltas; "
                      "<b>3)</b> crie a avaliação e lance as notas; <b>4)</b> confira o boletim, que é calculado automaticamente. "
                      "A coordenação valida ou devolve o plano com parecer escrito; plano devolvido volta a ficar editável.")
        botoes_area = (f'<a class="btn" href="{p}/planejamento">1 · Criar plano de aula</a>'
                       f'<a class="btn btn-sec" href="{p}/diario">2 · Registrar aula e chamada</a>'
                       f'<a class="btn btn-sec" href="{p}/notas">3 · Lançar notas</a>'
                       f'<a class="btn btn-sec" href="{p}/boletim">4 · Conferir boletim</a>')
    conteudo = f"""
    <div class="caixa"><h2>{titulo_area}</h2>
    <p class="sub">{texto_area}</p>
    <p style="display:flex;gap:10px;flex-wrap:wrap">{botoes_area}</p></div>
    {cards or '<div class="caixa empty">Nenhuma turma atribuída.</div>'}
    <div class="caixa"><h2>{titulo_fila}</h2><p class="sub">Status: <b>Pendente</b> = enviado e aguardando a coordenação · <b>Devolvido</b> = precisa de ajuste do professor · <b>Validado</b> = aprovado pela coordenação.</p>
    <table><tr><th>Data</th><th>Disciplina / turma</th><th>Objeto de conhecimento</th><th>Status</th><th></th></tr>{fila or '<tr><td colspan="5">Nenhum plano pendente ou devolvido.</td></tr>'}</table></div>"""
    return layout("Área do Professor", ctx, conteudo, "preencher")


def pagina_turmas(ctx, turmas_lista, contagens):
    p = ctx["prefixo"]
    cards = "".join(f"""
      <div class="card-turma"><div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start"><b>{e(t['nome'])}</b><span class="tag">{'Regente' if t['regente'] else 'Professor'}</span></div>
      <small>{e(t['serie'])} · Turno: {e(t['turno'])}</small>
      <div class="turma-meta"><span>👥 {contagens.get(t['id'], 0)} alunos</span><span>📖 Ano 2026</span></div>
      <div class="turma-acoes"><a class="btn" href="{p}/diario?turma_id={t['id']}">📖 Diário</a><a class="btn btn-sec" href="{p}/turmas/{t['id']}">🕘 Horário / alunos</a></div></div>"""
        for t in turmas_lista) or '<div class="caixa empty"><div class="vazio-icone">👥</div>Nenhuma turma atribuída nesta escola.</div>'
    conteudo = f"""<div style="display:flex;justify-content:space-between;gap:14px;align-items:flex-start;flex-wrap:wrap;margin-bottom:18px">
      <div><h2 style="font-size:22px;color:#102a4c">Minhas Turmas</h2><p style="color:#7b8aa0;font-size:13px;margin-top:4px">Turmas em que você leciona na escola ativa — {e(ctx['escola']['nome'])}.</p></div>
      <span class="tag">{len(turmas_lista)} turma(s)</span></div><div class="grid-turmas">{cards}</div>"""
    return layout("Minhas Turmas", ctx, conteudo, "turmas")


def pagina_turma_detalhe(ctx, turma, alunos):
    p = ctx["prefixo"]
    linhas = "".join(
        f"<tr><td>{e(a['nome'])}</td><td>{e(a['matricula'])}</td>"
        f"<td><a href='{p}/boletim/aluno/{a['id']}'>Boletim do aluno</a></td></tr>" for a in alunos)
    return layout("Turma", ctx, f"""<div class="caixa"><h2>{e(turma['nome'])}</h2><p class="sub">{e(turma['serie'])} · {e(turma['turno'])} · {len(alunos)} alunos</p>
    <table><tr><th>Aluno</th><th>Matrícula</th><th></th></tr>{linhas}</table>
    <p style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
      <a class="btn" href="{p}/diario?turma_id={turma['id']}">Lançar faltas no diário</a>
      <a class="btn btn-sec" href="{p}/notas?turma_id={turma['id']}">Lançar notas</a>
      <a class="btn btn-sec" href="{p}/boletim?turma_id={turma['id']}">Boletim da turma</a>
      <a class="btn btn-sec" href="{p}/planejamento?turma_id={turma['id']}">Planos de aula</a></p></div>""", "turmas")


def pagina_diario(ctx, turmas_lista, turma_sel, alunos, lanc, data, msg="", faltas_acum=None, resumo=None, aulas_lista=None, disciplinas=None):
    p = ctx["prefixo"]
    faltas_acum = faltas_acum or {}
    opcoes = "".join(f'<option value="{t["id"]}" {"selected" if turma_sel and t["id"]==turma_sel["id"] else ""}>{e(t["nome"])}</option>' for t in turmas_lista)
    linhas = ""
    presentes = faltas = justif = 0
    if turma_sel:
        for a in alunos:
            l = lanc.get(a["id"])
            marcado = "checked" if (l is None or l["presente"]) else ""
            just = "checked" if (l is not None and l["justificada"]) else ""
            if l is not None:
                if l["presente"]:
                    presentes += 1
                else:
                    faltas += 1
                    justif += 1 if l["justificada"] else 0
            nota = (str(l["nota"]).replace(".", ",") if l and l["nota"] is not None else "")
            linhas += (f'<tr><td>{e(a["nome"])}</td><td>{e(a["matricula"])}</td>'
                       f'<td><input type="checkbox" name="presente_{a["id"]}" {marcado} style="width:auto"></td>'
                       f'<td><input type="checkbox" name="justificada_{a["id"]}" {just} style="width:auto" title="Falta justificada (continua contando no %)"></td>'
                       f'<td><input name="nota_{a["id"]}" value="{e(nota)}" inputmode="decimal" placeholder="—" style="width:90px"></td>'
                       f'<td>{faltas_acum.get(a["id"], 0)}</td></tr>')
    form = f"""<form method="post" action="{p}/diario/salvar">
      <input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
      <input type="hidden" name="turma_id" value="{turma_sel['id'] if turma_sel else ''}">
      <input type="hidden" name="data" value="{e(data)}">
      <p style="font-size:13px;color:#6b7280;margin-bottom:10px">Neste dia: <b>{presentes}</b> presente(s) · <b>{faltas}</b> falta(s) ({justif} justificada(s)).
      Desmarque "Presente" para lançar falta. A nota aqui é um registro rápido do dia — as notas oficiais por avaliação ficam em <b>Notas</b>.</p>
      <table><tr><th>Aluno</th><th>Matrícula</th><th>Presente</th><th>Falta justif.</th><th>Nota rápida</th><th>Faltas acum.</th></tr>{linhas}</table>
      <p style="margin-top:16px"><button type="submit">Salvar diário</button></p></form>""" if turma_sel else ""
    resumo_html = ""
    if resumo:
        itens = "".join(f"<li><a href=\"{p}/boletim/aluno/{r['aluno']['id']}\">{e(r['aluno']['nome'])}</a> — {r['faltas']} falta(s), {fmt(r['frequencia'])}% de frequência {tag_situacao(r['situacao'])}</li>" for r in resumo)
        resumo_html = f"<div class='caixa'><h2>🚩 Faltas acumuladas na turma</h2><p class='sub'>Quem mais faltou no período registrado (mínimo 75% de presença)</p><ul style='margin-left:20px;line-height:2'>{itens or '<li>Sem faltas registradas.</li>'}</ul></div>"
    disciplinas = disciplinas or []
    op_disc = "".join(f"<option>{e(d)}</option>" for d in disciplinas)
    aula_form = f"""<form method="post" action="{p}/diario/aula" style="border:1px solid #dbe7f3;border-radius:12px;padding:16px;margin-top:14px">
      <input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
      <input type="hidden" name="turma_id" value="{turma_sel['id'] if turma_sel else ''}">
      <div class="form-grid">
        <div><label>Data da aula</label><input type="date" name="data" value="{e(data)}"></div>
        <div><label>Disciplina</label><select name="disciplina">{op_disc}</select></div>
        <div><label>Quantidade de aulas</label><input type="number" name="quantidade" value="1" min="1" max="10"></div>
        <div><label>Conteúdo ministrado *</label><input name="conteudo" required placeholder="Ex.: Contagem de coleções até 30"></div>
        <div class="form-cheio"><label>Observações (atividade diferenciada, ocorrências)</label><input name="observacoes" placeholder="Opcional"></div>
      </div><p style="margin-top:12px"><button type="submit">Registrar aula</button></p></form>""" if turma_sel else ""
    dias_semana = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
    linhas_aulas = ""
    for a in (aulas_lista or []):
        try:
            d = _date.fromisoformat(a["data"])
            dia_sem = dias_semana[d.weekday()]
            bim = f"{(d.month - 1) // 3 + 1}º Bim."
            data_br = d.strftime("%d/%m/%Y")
        except Exception:
            dia_sem, bim, data_br = "", "", a["data"]
        linhas_aulas += (f"<tr><td><b>{e(data_br)}</b></td><td>{e(dia_sem)}</td><td>{e(bim)}</td><td>{a['quantidade']}</td>"
                         f"<td><b>{e(a['disciplina'])}</b> — {e(a['conteudo'])}</td><td><span class='tag'>Registrado</span></td></tr>")
    registros_html = f"""<div class="caixa"><h2>Registros Diários</h2><p class="sub">Aulas registradas nesta turma (conteúdo ministrado). A coordenação acompanha estes registros e o status do diário.</p>
    <table><tr><th>Data</th><th>Dia</th><th>Bimestre</th><th>Aulas</th><th>Conteúdo</th><th>Status</th></tr>{linhas_aulas or '<tr><td colspan="6">Nenhuma aula registrada ainda. Use o formulário acima.</td></tr>'}</table></div>""" if turma_sel else ""
    resumo_dia = f"""<div class="grid3" style="margin-top:18px">
      <div class="card-stat"><small>Presentes no lançamento</small><div class="num">{presentes}</div><span>conforme o último salvamento</span></div>
      <div class="card-stat"><small>Faltas no dia</small><div class="num">{faltas}</div><span>{justif} justificada(s)</span></div>
      <div class="card-stat"><small>Alunos na turma</small><div class="num">{len(alunos)}</div><span>{e(turma_sel['nome']) if turma_sel else ''}</span></div>
    </div>""" if turma_sel else ""
    conteudo = f"""<div class="caixa"><h2>Diário de Classe</h2><p class="sub">Selecione a turma, confira a data e lance a chamada — os registros ficam somente nesta escola. Falta justificada continua entrando no percentual de 75%; a marca serve para acompanhamento da família e da secretaria.</p>
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}
    <form method="get" action="{p}/diario" class="filtro-barra">
      <div style="flex:2;min-width:220px"><label>Turma</label><select name="turma_id">{opcoes}</select></div>
      <div style="flex:1;min-width:160px"><label>Data</label><input type="date" name="data" value="{e(data)}"></div>
      <div><button type="submit" class="btn-sec">Carregar</button></div></form>
    {resumo_dia}
    <h2 style="margin-top:22px">Nova Aula · Conteúdo ministrado</h2><p class="sub">Registre o que foi dado antes (ou junto) da chamada: data, disciplina, quantidade de aulas e conteúdo — é este registro que a coordenação acompanha.</p>
    {aula_form}
    <h2 style="margin-top:22px">Chamada do dia</h2><p class="sub">Todos entram como presentes: desmarque “Presente” só para quem faltou e marque a justificativa quando houver. A nota rápida é um registro do dia; as notas oficiais ficam em Avaliações/Lançar Notas.</p>
    <div style="margin-top:10px">{form}</div></div>{registros_html}{resumo_html}"""
    return layout("Diário de Classe", ctx, conteudo, "diario")


def _nl(txt):
    return e(txt).replace("\n", "<br>")


def tag_status_plano(s):
    cor = {"Validado": "tag", "Pendente": "tag tag-amarela", "Devolvido": "tag tag-vermelha",
           "Rascunho": "tag tag-cinza"}.get(s, "tag tag-cinza")
    return f'<span class="{cor}">{e(s or "Rascunho")}</span>'


def pagina_notas(ctx, turmas_lista, avaliacoes_lista, avaliacao_sel, alunos, notas_map, disciplinas, bimestres, msg=""):
    p = ctx["prefixo"]
    op_turmas = "".join(f'<option value="{t["id"]}" {"selected" if (avaliacao_sel and t["id"]==avaliacao_sel["turma_id"]) or (not avaliacao_sel and turmas_lista and t["id"]==turmas_lista[0]["id"]) else ""}>{e(t["nome"])}</option>' for t in turmas_lista)
    op_disc = "".join(f"<option>{e(d)}</option>" for d in disciplinas)
    op_bim = "".join(f"<option{' selected' if i==0 else ''}>{e(b)}</option>" for i, b in enumerate(bimestres))
    op_av = "".join(f'<option value="{a["id"]}" {"selected" if avaliacao_sel and a["id"]==avaliacao_sel["id"] else ""}>{e(a["titulo"])} ({e(a["disciplina"])})</option>' for a in avaliacoes_lista)
    linhas_lista = ""
    for a in avaliacoes_lista:
        turma_nome = a["turma_nome"] or "—"
        if a["pendentes_correcao"]:
            badge = '<span class="tag tag-amarela">' + str(a["pendentes_correcao"]) + " pendente(s)</span>"
        else:
            badge = '<span class="tag">completo</span>'
        linhas_lista += (f"<tr><td><b>{e(a['titulo'])}</b><br><small style='color:#6b7280'>{e(a['descricao'] or '')}</small></td>"
                         f"<td>{e(turma_nome)}</td><td>{e(a['disciplina'])}<br><small>{e(a['bimestre'])}</small></td><td>{e(a['data'] or '—')}</td>"
                         f"<td>{fmt(a['media'])}</td><td>{a['lancadas']}/{a['total_alunos']}</td>"
                         f"<td>{badge}</td>"
                         f"<td><a href='{p}/notas?avaliacao_id={a['id']}'>Lançar notas</a></td></tr>")
    lancar = ""
    if avaliacao_sel:
        linhas_alunos = ""
        for aluno in alunos:
            atual = notas_map.get(aluno["id"])
            valor = fmt(atual) if atual is not None else ""
            linhas_alunos += (f"<tr><td>{e(aluno['nome'])}</td><td>{e(aluno['matricula'])}</td>"
                              f"<td><input name=\"nota_{aluno['id']}\" value=\"{e(valor)}\" inputmode=\"decimal\" placeholder=\"0 a 10\" style='width:110px'></td></tr>")
        lancar = f"""<div class="caixa"><h2>✏️ Lançar notas — {e(avaliacao_sel['titulo'])}</h2>
        <p class="sub">{e(avaliacao_sel['disciplina'])} · {e(avaliacao_sel['bimestre'])} · {e(avaliacao_sel['tipo'])} · data {e(avaliacao_sel['data'] or '—')} · média atual {fmt(sum(notas_map.values())/len(notas_map) if notas_map else None)}</p>
        <form method="get" action="{p}/notas" style="display:flex;gap:12px;flex-wrap:wrap;align-items:end">
          <div style="flex:2;min-width:240px"><label>Trocar avaliação</label><select name="avaliacao_id">{op_av}</select></div>
          <div><button type="submit" class="btn-sec">Carregar</button></div></form>
        <form method="post" action="{p}/notas/salvar" style="margin-top:16px">
          <input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
          <input type="hidden" name="avaliacao_id" value="{avaliacao_sel['id']}">
          <table><tr><th>Aluno</th><th>Matrícula</th><th>Nota (0–10)</th></tr>{linhas_alunos}</table>
          <p style="margin-top:14px"><button type="submit">Salvar notas</button>
          <a class="btn btn-sec" href="{p}/boletim?turma_id={avaliacao_sel['turma_id']}">Ver boletim da turma</a></p></form></div>"""
    conteudo = f"""
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}
    <div class="caixa"><h2>Nova avaliação</h2><p class="sub">Crie a prova/trabalho e depois lance a nota de cada aluno nela.</p>
    <form method="post" action="{p}/notas/criar"><input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
    <div class="form-grid">
      <div><label>Turma</label><select name="turma_id">{op_turmas}</select></div>
      <div><label>Título da avaliação</label><input name="titulo" required placeholder="Ex.: Prova de Matemática — Unidade I"></div>
      <div><label>Disciplina</label><select name="disciplina">{op_disc}</select></div>
      <div><label>Tipo</label><select name="tipo"><option>Prova</option><option>Trabalho</option><option>Atividade</option><option>Exercício</option><option>Simulado</option></select></div>
      <div><label>Bimestre</label><select name="bimestre">{op_bim}</select></div>
      <div><label>Data</label><input type="date" name="data"></div>
      <div class="form-cheio"><label>Descrição (opcional)</label><input name="descricao" placeholder="Conteúdo cobrado, critérios de correção..."></div>
    </div><p style="margin-top:16px"><button type="submit">Criar avaliação</button></p></form></div>
    {lancar}
    <div class="caixa"><h2>Avaliações desta escola</h2><p class="sub">Média calculada das notas lançadas (escala 0–10).</p>
    <table><tr><th>Avaliação</th><th>Turma</th><th>Disciplina</th><th>Data</th><th>Média</th><th>Lançadas</th><th>Status</th><th></th></tr>
    {linhas_lista or '<tr><td colspan="8">Nenhuma avaliação criada.</td></tr>'}</table></div>"""
    return layout("Notas", ctx, conteudo, "notas")


def pagina_boletim(ctx, turmas_lista, turma_sel, linhas):
    p = ctx["prefixo"]
    opcoes = "".join(f'<option value="{t["id"]}" {"selected" if turma_sel and t["id"]==turma_sel["id"] else ""}>{e(t["nome"])}</option>' for t in turmas_lista)
    medias = [l["media"] for l in linhas if l["media"] is not None]
    freqs = [l["frequencia"] for l in linhas if l["frequencia"] is not None]
    risco = sum(1 for l in linhas if l["situacao"] == "Risco por faltas")
    rows = ""
    for l in linhas:
        a = l["aluno"]
        discs = " · ".join(f"{d}: {fmt(v)}" for d, v in sorted(l["por_disciplina"].items())) or "—"
        rows += (f"<tr><td><b><a href='{p}/boletim/aluno/{a['id']}'>{e(a['nome'])}</a></b><br><small style='color:#6b7280'>{e(a['matricula'])}</small></td>"
                 f"<td>{l['faltas']}<br><small style='color:#6b7280'>{l['justificadas']} justif.</small></td>"
                 f"<td style='min-width:150px'>{barra(l['frequencia'])}</td>"
                 f"<td><b>{fmt(l['media'])}</b><br><small style='color:#6b7280'>{discs}</small></td>"
                 f"<td>{tag_situacao(l['situacao'])}</td></tr>")
    conteudo = f"""
    <div class="caixa"><h2>🎓 Boletim da turma</h2><p class="sub">Médias por disciplina, faltas e situação (regra fictícia: média ≥ 6,0 aprovado · 4,0–5,9 recuperação · frequência &lt; 75% = risco por faltas). Clique no aluno para o detalhe.</p>
    {"<div class='ok'>"+e(ctx.pop('msg',''))+"</div>" if ctx.get('msg') else ""}
    <form method="get" action="{p}/boletim" style="display:flex;gap:12px;flex-wrap:wrap;align-items:end">
      <div style="flex:2;min-width:220px"><label>Turma</label><select name="turma_id">{opcoes}</select></div>
      <div><button type="submit" class="btn-sec">Carregar boletim</button></div></form></div>
    <div class="grid3">
      <div class="card-stat"><small>Média da turma</small><div class="num">{fmt(sum(medias)/len(medias) if medias else None)}</div><span>notas lançadas</span></div>
      <div class="card-stat"><small>Frequência média</small><div class="num">{fmt(sum(freqs)/len(freqs) if freqs else None)}%</div><span>dias registrados no diário</span></div>
      <div class="card-stat"><small>Em risco por faltas</small><div class="num">{risco}</div><span>abaixo de 75% de frequência</span></div>
    </div>
    <div class="caixa"><table><tr><th>Aluno</th><th>Faltas</th><th>Frequência</th><th>Média / por disciplina</th><th>Situação</th></tr>
    {rows or '<tr><td colspan="5">Sem alunos nesta turma.</td></tr>'}</table></div>"""
    return layout("Boletim", ctx, conteudo, "boletim")


def pagina_aluno_boletim(ctx, detalhe):
    p = ctx["prefixo"]
    r, aluno = detalhe["resumo"], detalhe["resumo"]["aluno"]
    notas = "".join(f"<tr><td>{e(n['titulo'])}</td><td>{e(n['disciplina'])}</td><td>{e(n['bimestre'])}</td><td>{e(n['data'] or '—')}</td><td><b>{fmt(n['nota'])}</b></td></tr>" for n in detalhe["notas"]) or "<tr><td colspan='5'>Nenhuma nota lançada.</td></tr>"
    def _tag_falta(f):
        return '<span class="tag tag-azul">justificada</span>' if f["justificada"] else '<span class="tag tag-cinza">não justificada</span>'

    faltas = "".join(f"<tr><td>{e(f['data'])}</td><td>{_tag_falta(f)}</td></tr>" for f in detalhe["faltas"]) or "<tr><td colspan='2'>Nenhuma falta registrada.</td></tr>"
    conteudo = f"""
    <p style="margin-bottom:14px"><a href="{p}/boletim?turma_id={detalhe['turma']['id'] if detalhe['turma'] else ''}">← Voltar ao boletim da turma</a></p>
    <div class="caixa"><h2>{e(aluno['nome'])}</h2><p class="sub">{e(detalhe['turma']['nome'] if detalhe['turma'] else '')} · matrícula {e(aluno['matricula'])} · {e(ctx['escola']['nome'])}</p>
    <div class="grid3" style="margin-top:6px">
      <div class="card-stat"><small>Média geral</small><div class="num">{fmt(r['media'])}</div><span>{r['num_notas']} nota(s) lançada(s)</span></div>
      <div class="card-stat"><small>Frequência</small><div class="num">{fmt(r['frequencia'])}%</div><span>{r['faltas']} falta(s) em {r['registros']} dia(s)</span></div>
      <div class="card-stat"><small>Situação</small><div class="num" style="font-size:18px;padding-top:8px">{tag_situacao(r['situacao'])}</div><span>{r['justificadas']} falta(s) justificada(s)</span></div>
    </div>
    <p style="font-size:13px;color:#6b7280">Médias por disciplina: {" · ".join(f"{d}: {fmt(v)}" for d, v in sorted(r['por_disciplina'].items())) or "—"}</p></div>
    <div class="grid2">
      <div class="caixa"><h2>✏️ Notas lançadas</h2><table style="margin-top:10px"><tr><th>Avaliação</th><th>Disciplina</th><th>Bimestre</th><th>Data</th><th>Nota</th></tr>{notas}</table></div>
      <div class="caixa"><h2>📖 Faltas registradas</h2><table style="margin-top:10px"><tr><th>Data</th><th>Tipo</th></tr>{faltas}</table></div>
    </div>"""
    return layout("Boletim do aluno", ctx, conteudo, "boletim")


def pagina_avaliacoes(ctx, lista, pendentes_total, filtros=None, resumo=None, turmas_lista=None, disciplinas=None, bimestres=None):
    p = ctx["prefixo"]
    filtros = filtros or {}
    turmas_lista = turmas_lista or []
    disciplinas = disciplinas or sorted({a["disciplina"] for a in lista if a["disciplina"]})
    bimestres = bimestres or sorted({a["bimestre"] for a in lista if a["bimestre"]})

    def marcado(nome, valor):
        return " selected" if str(filtros.get(nome) or "") == str(valor or "") else ""

    def data_br(valor):
        if valor and len(str(valor)) == 10:
            return f"{valor[8:10]}/{valor[5:7]}/{valor[0:4]}"
        return valor or "—"

    op_turmas = "<option value=''>Todas as turmas</option>" + "".join(
        f'<option value="{t["id"]}"{marcado("turma_id", t["id"])}>{e(t["nome"])} - {e(t["serie"])} ({e(ctx["escola"]["nome"])})</option>'
        for t in turmas_lista)
    op_disc = "<option value=''>Todas as disciplinas</option>" + "".join(
        f'<option{marcado("disciplina", d)}>{e(d)}</option>' for d in disciplinas)
    op_bim = "<option value=''>Todos os bimestres</option>" + "".join(
        f'<option{marcado("bimestre", b)}>{e(b)}</option>' for b in bimestres)

    secoes = ""
    for bim in bimestres:
        grupo = [a for a in lista if a["bimestre"] == bim]
        if not grupo:
            continue
        linhas = ""
        for a in grupo:
            linhas += (
                f"<tr><td><span class='tag'>{e(a['tipo'])}</span></td>"
                f"<td><b>{e(a['titulo'])}</b><br><small style='color:#7b8aa0'>{e(a['descricao'] or '')}</small></td>"
                f"<td>{e(a['turma_nome'] or '—')}<br><small style='color:#7b8aa0'>{e(a['disciplina'])}</small></td>"
                f"<td>{e(data_br(a['data']))}</td><td>10</td><td>1</td>"
                f"<td>{fmt(a['media'])}<br><small style='color:#7b8aa0'>{a['lancadas']}/{a['total_alunos']} nota(s)</small></td>"
                f"<td><a href='{p}/notas?avaliacao_id={a['id']}'>👁 Ver / lançar notas</a></td></tr>")
        secoes += f"""<div class="caixa"><h2>🏅 Avaliações — {e(bim)}</h2>
        <p class="sub">{len(grupo)} avaliação(ões) · nota máxima 10 · peso 1 · {pendentes_total} nota(s) pendente(s) nesta escola</p>
        <table><tr><th>Tipo</th><th>Título</th><th>Turma / disciplina</th><th>Data</th><th>Nota Máx</th><th>Peso</th><th>Média</th><th>Ações</th></tr>{linhas}</table></div>"""
    if not secoes:
        secoes = '<div class="caixa empty"><div class="vazio-icone">🏅</div>Nenhuma avaliação encontrada com esses filtros.<br><a href="' + p + '/notas">Criar uma avaliação e lançar notas</a></div>'

    resumo_html = ""
    if resumo and resumo.get("avaliacoes"):
        avs = resumo["avaliacoes"]
        cab = "".join(f"<th>{e(a['titulo'])}<br><small>Peso 1</small></th>" for a in avs)
        linhas_resumo = ""
        for i, linha in enumerate(resumo.get("linhas", []), 1):
            aluno = linha["aluno"]
            notas = linha.get("notas", {})
            celulas = "".join(f"<td>{fmt(notas.get(a['id'])) if notas.get(a['id']) is not None else '—'}</td>" for a in avs)
            linhas_resumo += f"<tr><td>{i}</td><td><b>{e(aluno['nome'])}</b></td>{celulas}<td class='media'>{fmt(linha.get('media'))}</td></tr>"
        resumo_html = f"""<div class="caixa"><h2>Resumo de Notas — {e(resumo.get('bimestre', ''))}</h2>
        <p class="sub">{e(resumo.get('turma_nome', ''))} · {e(resumo.get('disciplina', ''))} · média aritmética das avaliações do grupo</p>
        <table class="resumo-notas"><tr><th>Nº</th><th>Aluno</th>{cab}<th>Média</th></tr>{linhas_resumo or '<tr><td colspan="99">Sem alunos.</td></tr>'}</table></div>"""

    conteudo = f"""
    <div class="caixa"><form method="get" action="{p}/avaliacoes" class="filtro-barra">
      <div style="flex:2;min-width:240px"><label>Turma</label><select name="turma_id">{op_turmas}</select></div>
      <div style="flex:1;min-width:180px"><label>Disciplina</label><select name="disciplina">{op_disc}</select></div>
      <div style="flex:1;min-width:160px"><label>Bimestre</label><select name="bimestre">{op_bim}</select></div>
      <div><button type="submit">Filtrar</button></div><div><a class="btn btn-sec" href="{p}/avaliacoes">Limpar</a></div></form></div>
    <div class="ok">📌 Para lançar ou corrigir notas, clique em <b>Ver / lançar notas</b>. As médias e o resumo abaixo são calculados das notas salvas nesta escola.</div>
    {secoes}{resumo_html}"""
    return layout("Avaliações", ctx, conteudo, "avaliacoes")


_CAMPOS_FORM_PLANO = [
    ("disciplina", "Disciplina / área", "select", ""),
    ("duracao", "Duração", "input", "Ex.: 2 aulas de 50 min"),
    ("data_aula", "Data da aula", "date", ""),
    ("unidade_tematica", "Unidade temática (BNCC)", "input", "Ex.: Números · Vida e evolução"),
    ("objeto_conhecimento", "Objeto de conhecimento", "input", "Ex.: Contagem de coleções até 30"),
    ("habilidade_bncc", "Habilidade BNCC (código + descrição)", "input", "Ex.: EF01MA02 — Contar utilizando diferentes estratégias..."),
    ("objetivo", "Objetivo da aula (observável)", "ta", "Ao fim da aula, o aluno será capaz de..."),
    ("conteudo", "Conteúdo trabalhado", "ta", ""),
    ("metodologia", "Metodologia (início · desenvolvimento · fechamento)", "ta", "Descreva a sequência da aula..."),
    ("recursos", "Recursos didáticos", "ta", "Livro, materiais manipulativos, projetor..."),
    ("atividade_avaliativa", "Atividade avaliativa / critérios", "ta", "Como vou verificar se aprendeu?"),
    ("adaptacoes", "Adaptações / inclusão", "ta", "Apoios para alunos que precisarem..."),
    ("referencia", "Referências", "ta", "Livro didático, BNCC, textos de apoio..."),
]


def _form_plano(ctx, turmas_lista, disciplinas, status_lista, plano=None):
    def val(campo):
        if plano is not None:
            try:
                return plano[campo] or ""
            except Exception:
                return ""
        return "2 aulas de 50 min" if campo == "duracao" else ("Rascunho" if campo == "status" else "")

    op_turmas = "".join(f'<option value="{t["id"]}" {"selected" if plano is not None and t["id"]==plano["turma_id"] else ""}>{e(t["nome"])}</option>' for t in turmas_lista)
    status_opcoes = status_lista
    if ctx["usuario"]["papel"] == "professor":
        # Professor não se auto-valida: ele salva em Rascunho ou envia (Pendente).
        status_opcoes = ["Rascunho", "Pendente"]
        if plano is not None and val("status") == "Devolvido":
            status_opcoes = ["Devolvido", "Rascunho", "Pendente"]
    op_status = "".join(f'<option {"selected" if val("status")==s else ""}>{e(s)}</option>' for s in status_opcoes)
    campos = f'<div><label>Turma *</label><select name="turma_id" required>{op_turmas}</select></div><div><label>Situação do plano</label><select name="status">{op_status}</select></div>'
    for campo, rotulo, tipo, ph in _CAMPOS_FORM_PLANO:
        if campo == "disciplina":
            atual = val("disciplina")
            opcoes = "".join(f'<option {"selected" if atual==d else ""}>{e(d)}</option>' for d in disciplinas)
            if atual and atual not in disciplinas:
                opcoes += f"<option selected>{e(atual)}</option>"
            campos += f'<div><label>{rotulo}</label><select name="disciplina">{opcoes}</select></div>'
        elif tipo == "ta":
            campos += f'<div class="form-cheio"><label>{rotulo}</label><textarea name="{campo}" rows="3" placeholder="{e(ph)}">{e(val(campo))}</textarea></div>'
        else:
            campos += f'<div><label>{rotulo}</label><input type="{tipo}" name="{campo}" value="{e(val(campo))}" placeholder="{e(ph)}"></div>'
    oculto = f'<input type="hidden" name="plano_id" value="{plano["id"]}">' if plano is not None else ""
    return f"""<form method="post" action="{ctx['prefixo']}/planejamento/salvar">
    <input type="hidden" name="csrf" value="{e(ctx['csrf'])}">{oculto}
    <div class="form-grid">{campos}</div>
    <p style="margin-top:16px"><button type="submit">{"Salvar alterações" if plano is not None else "Criar plano de aula"}</button></p></form>"""


def bloco_inferior_planejamento(ctx, turmas_lista, disciplinas, status_lista, papel):
    p = ctx["prefixo"]
    if papel == "coordenador":
        return f"""<div class="caixa" id="novo-plano"><h2>Correção de planos</h2>
    <p class="sub">A coordenação não cria o plano do professor: ela confere e corrige. Use o filtro de status para abrir a fila e clique em <b>Corrigir / validar</b>.</p>
    <p style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="{p}/planejamento?status=Pendente">Ver pendentes</a><a class="btn btn-sec" href="{p}/planejamento?status=Devolvido">Ver devolvidos</a><a class="btn btn-sec" href="{p}/planejamento?status=Validado">Ver validados</a></p></div>"""
    return f"""<div class="caixa" id="novo-plano"><h2>Novo Plano de Aula</h2><p class="sub">Selecione turma, disciplina e período. Preencha tema/objeto, habilidade BNCC, objetivos, metodologias, recursos e avaliação. Para enviar à coordenação, salve com status <b>Pendente</b>.</p>
    {_form_plano(ctx, turmas_lista, disciplinas, status_lista)}</div>"""


def pagina_planejamento(ctx, turmas_lista, planos, disciplinas, status_lista, msg="", turma_sel="", status_sel=""):
    p = ctx["prefixo"]
    papel = ctx["usuario"]["papel"]
    eh_coord = papel in ("coordenador", "gestor")
    op_turmas = "<option value=''>Todas as turmas</option>" + "".join(f'<option value="{t["id"]}" {"selected" if str(t["id"])==str(turma_sel) else ""}>{e(t["nome"])}</option>' for t in turmas_lista)
    op_status = "<option value=''>Todos os status</option>" + "".join(f'<option {"selected" if status_sel==s else ""}>{e(s)}</option>' for s in status_lista)
    linhas = ""
    for pl in planos:
        dia = int(str(pl["data_aula"])[8:10]) if pl["data_aula"] and len(str(pl["data_aula"])) == 10 else 1
        quinzena = "Quinzena 1" if dia <= 15 else "Quinzena 2"
        if eh_coord:
            rotulo_acao = "Corrigir / validar"
            acao_html = f"<a href='{p}/planejamento/{pl['id']}'>{rotulo_acao}</a>"
        elif papel == "professor" and pl["status"] in ("Pendente", "Validado"):
            acao_html = f"<a href='{p}/planejamento/{pl['id']}'>Ver</a>"
        else:
            acao_html = (f"<a href='{p}/planejamento/{pl['id']}'>Ver / editar</a> "
                         f"<form method='post' action='{p}/planejamento/excluir' style='display:inline'><input type='hidden' name='csrf' value=\"{e(ctx['csrf'])}\">"
                         f"<input type='hidden' name='plano_id' value=\"{pl['id']}\"><button type='submit' class='btn-perigo' style='padding:6px 12px;font-size:12px'>Excluir</button></form>")
        linhas += (f"<tr><td>{e(pl['data_aula'] or '—')}<br><small style='color:#7b8aa0'>{quinzena}</small></td><td><b>{e(pl['disciplina'])} · {quinzena}</b><br><small style='color:#7b8aa0'>{e(pl['turma_nome'])}</small></td>"
                   f"<td>{e(pl['objeto_conhecimento'] or pl['unidade_tematica'] or 'Sem objeto definido')}<br><small style='color:#7b8aa0'>{e(pl['habilidade_bncc'])}</small></td>"
                   f"<td>{tag_status_plano(pl['status'])}<br><small style='color:#7b8aa0'>{e((pl['parecer'] or '')[:90])}</small></td>" if ('parecer' in pl.keys() and pl['parecer']) else f"<td>{tag_status_plano(pl['status'])}</td>"
                   f"<td>{acao_html}</td></tr>")
    conteudo = f"""
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}
    <div class="tabs"><span class="tab ativa">Planos de Aula</span><span class="tab inativa" title="Os planos anuais entram numa próxima etapa">Planos Anuais · em breve</span><span style="margin-left:auto"><a class="btn" href="#novo-plano">+ Novo Plano</a></span></div>
    <div class="caixa"><h2>🗓 Planejamento</h2><p class="sub">Planos quinzenais/mensais alinhados à BNCC: unidade temática → objeto de conhecimento → habilidade → objetivo → metodologia → recursos → avaliação. Status no padrão da referência: Rascunho, Pendente, Validado ou Devolvido.</p>
    <form method="get" action="{p}/planejamento" class="filtro-barra" style="margin-bottom:14px">
      <div style="flex:2;min-width:200px"><label>Turma</label><select name="turma_id">{op_turmas}</select></div>
      <div style="flex:1;min-width:160px"><label>Status</label><select name="status">{op_status}</select></div>
      <div><button type="submit" class="btn-sec">Filtrar</button></div></form>
    <table><tr><th>Data</th><th>Plano / turma</th><th>Objeto / habilidade BNCC</th><th>Status</th><th></th></tr>
    {linhas or '<tr><td colspan="5">Nenhum plano encontrado.</td></tr>'}</table></div>
    {bloco_inferior_planejamento(ctx, turmas_lista, disciplinas, status_lista, papel)}"""
    return layout("Planejamento", ctx, conteudo, "planejamento")


def pagina_plano_detalhe(ctx, plano, turmas_lista, disciplinas, status_lista, msg=""):
    def bloco(rotulo, campo):
        v = plano[campo] if campo in plano.keys() else ""
        corpo = _nl(v) or '<span style="color:#9ca3af">não preenchido</span>'
        return f"<h3 style='margin:16px 0 4px;font-size:14px'>{rotulo}</h3><p style='line-height:1.6'>{corpo}</p>"

    papel = ctx["usuario"]["papel"]
    eh_coord = papel in ("coordenador", "gestor")
    travado = (papel == "professor" and plano["status"] in ("Pendente", "Validado"))
    op_parecer = "".join(f'<option {"selected" if plano["status"]==s else ""}>{e(s)}</option>' for s in ["Pendente", "Validado", "Devolvido"])
    parecer_txt = plano["parecer"] if "parecer" in plano.keys() else ""
    bloco_parecer = ""
    if parecer_txt:
        bloco_parecer = (f"<div class='caixa' style='border-color:#9fd0ff'><h2>Devolutiva da coordenação</h2>"
                         f"<p style='line-height:1.7'>{_nl(parecer_txt)}</p>"
                         f"<p class='sub'>Status atual: {tag_status_plano(plano['status'])}</p></div>")
    form_coord = ""
    if eh_coord:
        form_coord = f"""<div class="caixa"><h2>Correção da coordenação</h2>
        <p class="sub">Confira turma, disciplina e habilidade BNCC. Se estiver tudo certo, <b>valide</b>. Se precisar de ajuste, <b>devolva</b> com a orientação escrita — o plano volta a ficar editável para o professor. Observação não é obrigatória para validar.</p>
        <form method="post" action="{ctx['prefixo']}/planejamento/parecer">
          <input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
          <input type="hidden" name="plano_id" value="{plano['id']}">
          <label>Decisão</label><select name="status">{op_parecer}</select>
          <label>Parecer / observação para o professor</label>
          <textarea name="parecer" rows="4" placeholder="Ex.: Validado. Sugestão: incluir uma dinâmica de fechamento.">{e(parecer_txt or '')}</textarea>
          <p style="margin-top:14px"><button type="submit">Salvar parecer</button></p></form></div>"""
    if travado:
        bloco_edicao = ("<div class='caixa'><h2>Plano enviado para a coordenação</h2>"
                        "<p class='sub'>Enquanto estiver <b>Pendente</b> ou <b>Validado</b>, o professor não edita o plano — igual aos diários oficiais. Se a coordenação <b>devolver</b>, ele volta a ficar editável aqui.</p></div>")
    elif eh_coord:
        bloco_edicao = ""
    else:
        bloco_edicao = ("<div class='caixa'><h2>Editar plano</h2>"
                        "<p class='sub'>Para enviar para correção, salve com o status <b>Pendente</b>. Em <b>Rascunho</b> ele ainda é só seu; <b>Devolvido</b> significa que a coordenação pediu ajuste.</p>"
                        + _form_plano(ctx, turmas_lista, disciplinas, status_lista, plano) + "</div>")
    conteudo = f"""
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}
    <p style="margin-bottom:14px"><a href="{ctx['prefixo']}/planejamento">← Todos os planos</a></p>
    <div class="caixa"><h2>{e(plano['disciplina'])} — {e(plano['turma_nome'])}</h2>
    <p class="sub">{e(plano['data_aula'] or 'sem data')} · {e(plano['duracao'])} · {tag_status_plano(plano['status'])}</p>
    {bloco("🎯 Habilidade BNCC", "habilidade_bncc")}
    {bloco("📌 Unidade temática / Objeto de conhecimento", "unidade_tematica")}
    <p style="line-height:1.6">{_nl(plano['objeto_conhecimento'])}</p>
    {bloco("✅ Objetivo da aula", "objetivo")}
    {bloco("📚 Conteúdo", "conteudo")}
    {bloco("🧭 Metodologia (início · desenvolvimento · fechamento)", "metodologia")}
    {bloco("🧰 Recursos didáticos", "recursos")}
    {bloco("🏅 Atividade avaliativa e critérios", "atividade_avaliativa")}
    {bloco("♿ Adaptações / inclusão", "adaptacoes")}
    {bloco("📖 Referências", "referencia")}
    </div>
    {bloco_parecer}{form_coord}{bloco_edicao}"""
    return layout("Plano de Aula", ctx, conteudo, "planejamento")


def pagina_comunicados(ctx, lista, msg="", busca=""):
    p = ctx["prefixo"]
    uid = ctx["usuario"]["id"]
    enviados = [c for c in lista if c["autor_id"] == uid]
    def cartao(c):
        return (f"<div style='border:1px solid #dbe7f3;border-radius:14px;padding:16px 18px;margin-bottom:12px'>"
                f"<div style='display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap'><b>{e(c['titulo'])}</b>"
                f"<small style='color:#7b8aa0'>{e(c['criado_em'])}</small></div>"
                f"<small style='color:#7b8aa0'>Por {e(c['autor'] or 'Secretaria')} · somente {e(ctx['escola']['nome'])}</small>"
                f"<p style='margin-top:8px;line-height:1.6'>{_nl(c['corpo'])}</p></div>")
    recebidos_html = "".join(cartao(c) for c in lista) or '<div class="empty"><div class="vazio-icone">📥</div><b>Nenhum comunicado recebido</b><br>Os comunicados da Secretaria e desta escola aparecerão aqui.</div>'
    enviados_html = "".join(cartao(c) for c in enviados) or '<div class="empty"><div class="vazio-icone">📤</div>Você ainda não publicou comunicados nesta escola.</div>'
    conteudo = f"""
    <div style="display:flex;justify-content:space-between;gap:14px;align-items:flex-start;flex-wrap:wrap;margin-bottom:18px">
      <div><h2 style="font-size:22px;color:#102a4c">Comunicados</h2><p style="color:#7b8aa0;font-size:13px;margin-top:4px">Comunicados oficiais da escola e envio para a comunidade escolar.</p></div>
      <a class="btn" href="#novo-comunicado">+ Novo Comunicado</a></div>
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}
    <div class="caixa">
      <div class="tabs"><span class="tab ativa">📥 Recebidos</span><span class="tab">📤 Enviados por mim · {len(enviados)}</span></div>
      <form method="get" action="{p}/comunicados" class="filtro-barra" style="margin-bottom:16px">
        <div class="search-box" style="flex:1;min-width:240px"><span>🔎</span><input name="q" value="{e(busca)}" placeholder="Buscar comunicados..."></div>
        <div><button type="submit" class="btn-sec">Buscar</button></div></form>
      <h3 style="margin-bottom:12px">Recebidos</h3>{recebidos_html}
      <h3 style="margin:22px 0 12px">Enviados por mim</h3>{enviados_html}
    </div>
    <div class="caixa" id="novo-comunicado"><h2>✉ Novo Comunicado</h2><p class="sub">A publicação aparece somente para usuários desta escola.</p>
    <form method="post" action="{p}/comunicados"><input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
    <label>Título</label><input name="titulo" required placeholder="Ex.: Reunião pedagógica">
    <label>Mensagem</label><textarea name="corpo" rows="4" required placeholder="Escreva o comunicado..."></textarea>
    <p style="margin-top:14px"><button type="submit">Publicar comunicado</button></p></form></div>"""
    return layout("Comunicados", ctx, conteudo, "comunicados")


def _pascoa(ano):
    """Domingo de Pascoa (computus gregoriano) p/ feriados moveis."""
    a, b, c = ano % 19, ano // 100, ano % 100
    d, e2 = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e2 + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes = (h + l - 7 * m + 114) // 31
    dia = ((h + l - 7 * m + 114) % 31) + 1
    from datetime import date as _d
    return _d(ano, mes, dia)


def pagina_calendario(ctx, avaliacoes_lista, planos_lista, comunicados_lista, aulas_lista=None, ano_cfg=None):
    from datetime import timedelta as _td
    meses = ["JANEIRO", "FEVEREIRO", "MARÇO", "ABRIL", "MAIO", "JUNHO",
             "JULHO", "AGOSTO", "SETEMBRO", "OUTUBRO", "NOVEMBRO", "DEZEMBRO"]
    if ano_cfg:
        ano = ano_cfg["ano"]
        try:
            inicio = _date.fromisoformat(ano_cfg["inicio"])
            fim = _date.fromisoformat(ano_cfg["fim"])
        except Exception:
            inicio, fim = _date(ano, 2, 3), _date(ano, 12, 17)
    else:
        ano, inicio, fim = 2026, _date(2026, 2, 9), _date(2026, 12, 18)
    pascoa = _pascoa(ano)
    feriados = {}
    for (m, d, nome) in [(1, 1, "Confraternização Universal"), (4, 21, "Tiradentes"), (5, 1, "Dia do Trabalho"),
                         (9, 7, "Independência"), (10, 12, "Nossa Senhora Aparecida"), (11, 2, "Finados"),
                         (11, 15, "Proclamação da República"), (11, 20, "Dia da Consciência Negra"), (12, 25, "Natal")]:
        feriados[_date(ano, m, d)] = nome
    feriados[pascoa - _td(days=47)] = "Carnaval"
    feriados[pascoa - _td(days=2)] = "Sexta-feira da Paixão"
    feriados[pascoa + _td(days=60)] = "Corpus Christi"
    recesso_ini, recesso_fim = _date(ano, 7, 13), _date(ano, 7, 31)

    def eh_letivo(d):
        return inicio <= d <= fim and d.weekday() < 5 and d not in feriados and not (recesso_ini <= d <= recesso_fim)

    classes, textos = {}, {}
    d = inicio
    total_letivos = 0
    letivos_mes = {m: 0 for m in range(1, 13)}
    while d <= fim:
        if eh_letivo(d):
            total_letivos += 1
            letivos_mes[d.month] += 1
        d += _td(days=1)
    for dt, nome in sorted(feriados.items()):
        if inicio <= dt <= fim:
            classes[(dt.month, dt.day)] = "feriado"
            textos.setdefault(dt.month, []).append(f"{dt.day:02d} — {nome}")
    d = recesso_ini
    while d <= recesso_fim:
        classes[(d.month, d.day)] = "ferias"
        d += _td(days=1)
    textos.setdefault(recesso_ini.month, []).append("13 a 31 — Recesso escolar")
    classes[(inicio.month, inicio.day)] = "especial"
    textos.setdefault(inicio.month, []).append(f"{inicio.day:02d} — Início do ano letivo")
    classes[(fim.month, fim.day)] = "especial"
    textos.setdefault(fim.month, []).append(f"{fim.day:02d} — Encerramento do ano letivo")

    cards_mes = ""
    cal = _calendario.Calendar(firstweekday=6)
    for mes in range(1, 13):
        semanas = ""
        for semana in cal.monthdayscalendar(ano, mes):
            celulas = ""
            for dia in semana:
                cls = classes.get((mes, dia), "") if dia else ""
                celulas += f"<td class='{cls}'>{dia or ''}</td>"
            semanas += f"<tr>{celulas}</tr>"
        badge = f"DIAS LETIVOS: {letivos_mes[mes]}" if letivos_mes[mes] else f"ANO LETIVO {ano}"
        eventos_mes = "<br>".join(textos.get(mes, [])) or "Sem eventos marcados."
        cards_mes += f"""<div class="mes-card"><div class="mes-head"><span>{meses[mes-1]}</span><span>{badge}</span></div>
        <div class="mes-corpo"><table class="cal-table"><tr><th>D</th><th>S</th><th>T</th><th>Q</th><th>Q</th><th>S</th><th>S</th></tr>{semanas}</table>
        <div class="mes-eventos">{eventos_mes}</div></div></div>"""
    # 4 periodos: divide o intervalo letivo em 4 faixas e conta os dias letivos de cada uma
    span = (fim - inicio).days
    cortes = [inicio + _td(days=round(span * i / 4)) for i in range(5)]
    periodos = ""
    for i in range(4):
        pi, pf = cortes[i], (cortes[i + 1] - _td(days=1) if i < 3 else fim)
        n, d = 0, pi
        while d <= pf:
            n += 1 if eh_letivo(d) else 0
            d += _td(days=1)
        periodos += (f"<tr><td><b>{i+1}º Período</b></td><td>{pi.strftime('%d/%m/%Y')} a {pf.strftime('%d/%m/%Y')}</td>"
                     f"<td style='text-align:right'><b>{n} DIAS</b></td></tr>")
    n_feriados = sum(1 for dt in feriados if inicio <= dt <= fim)
    proximos = "".join(f"<li><b>{e(a['titulo'])}</b> — {e(a['disciplina'])} · {e(a['data'] or 'a definir')}</li>" for a in avaliacoes_lista if a["data"]) or "<li>Nenhuma avaliação cadastrada.</li>"
    planos = "".join(f"<li><b>{e(pl['disciplina'])}</b> — {e(pl['turma_nome'])} · {e(pl['data_aula'])}</li>" for pl in planos_lista) or "<li>Nenhum plano próximo.</li>"
    aulas = "".join(
        f"<li><b>{e(a['data'])}</b> — {e(a['disciplina'])} · {e(a['turma_nome'])}<br><small style='color:#7b8aa0'>{e(a['conteudo'])}</small></li>"
        for a in (aulas_lista or [])) or "<li>Nenhuma aula registrada ainda. Registre no Diário de Classe.</li>"
    meta_txt = "✓ Atingida" if total_letivos >= 200 else f"{total_letivos} de 200"
    conteudo = f"""
    <div style="margin-bottom:18px"><h2 style="font-size:24px;color:#102a4c">📅 Calendário Escolar {ano}</h2><p style="color:#7b8aa0;font-size:13px;margin-top:4px">{inicio.strftime('%d/%m/%Y')} — {fim.strftime('%d/%m/%Y')} · ano letivo ativo desta escola (coordenação ajusta em Ano Letivo)</p></div>
    <div class="cal-resumo">
      <div class="card-stat"><div class="stat-topo"><div><small>Dias Letivos</small><div class="num">{total_letivos}</div><span>dias úteis no período, sem feriados/recesso</span></div><span class="icone-azul">📅</span></div></div>
      <div class="card-stat"><div class="stat-topo"><div><small>Meta LDB</small><div class="num" style="font-size:20px;padding-top:7px">{meta_txt}</div><span>mínimo de 200 dias / 800h</span></div><span class="icone-azul">✅</span></div></div>
      <div class="card-stat"><div class="stat-topo"><div><small>Feriados</small><div class="num">{n_feriados}</div><span>no período letivo (nacionais)</span></div><span class="icone-azul">⚠</span></div></div>
      <div class="card-stat"><div class="stat-topo"><div><small>Recesso</small><div class="num" style="font-size:20px;padding-top:7px">13–31 jul</div><span>recesso escolar de meio de ano</span></div><span class="icone-azul">🗓</span></div></div>
    </div>
    <p style="font-size:12px;color:#7b8aa0;margin-bottom:16px">● Dia letivo &nbsp; ● Feriado &nbsp; ● Recesso &nbsp; ● Início/Fim de período</p>
    <div class="cal-grid">{cards_mes}</div>
    <div class="caixa" style="margin-top:18px"><h2>PERÍODOS LETIVOS</h2><p class="sub">Divisão do ano em 4 períodos, com os dias letivos contados do calendário acima</p>
      <table>{periodos}<tr><td><b>TOTAL</b></td><td></td><td style="text-align:right;color:#0876ce"><b>{total_letivos} DIAS</b></td></tr></table></div>
    <div class="grid2">
      <div class="caixa"><h2>Próximas avaliações desta escola</h2><ul class="mini-lista">{proximos}</ul></div>
      <div class="caixa"><h2>Planos de aula próximos</h2><ul class="mini-lista">{planos}</ul></div>
    </div>
    <div class="caixa"><h2>Aulas registradas no diário</h2><p class="sub">Conteúdos ministrados mais recentes nesta escola — o calendário conversa com o Diário de Classe, não é só uma tabela de feriados.</p><ul class="mini-lista">{aulas}</ul></div>"""
    return layout("Calendário Escolar", ctx, conteudo, "calendario")


def pagina_batepapo(ctx):
    esc = e(ctx["escola"]["nome"])
    conteudo = f"""
    <div class="caixa chat-layout">
      <div class="chat-lista"><div style="display:flex;justify-content:space-between;align-items:center"><h2>Conversas</h2><span style="font-size:22px;color:#0876ce">+</span></div>
        <div class="search-box" style="margin:16px 0"><span>🔎</span><input placeholder="Buscar conversa..."></div>
        <div class="conversa"><span class="conv-icone">🏫</span><div style="flex:1"><b style="font-size:13px">{esc}</b><br><small style="color:#7b8aa0">Sem mensagens</small></div><small style="color:#7b8aa0">demo</small></div>
        <div class="conversa"><span class="conv-icone">#</span><div style="flex:1"><b style="font-size:13px">Geral</b><br><small style="color:#7b8aa0">Sem mensagens</small></div><small style="color:#7b8aa0">demo</small></div>
        <p style="font-size:12px;color:#7b8aa0;line-height:1.6;margin-top:18px">Ambiente fictício: as conversas são separadas por escola. O envio em tempo real entra numa próxima etapa.</p></div>
      <div class="chat-vazio"><div style="font-size:52px;opacity:.35">💬</div><p style="margin-top:12px">Selecione uma conversa para começar</p></div>
    </div>"""
    return layout("Bate-Papo", ctx, conteudo, "batepapo")


def pagina_tutorial(ctx):
    p = ctx["prefixo"]
    modulos = [
        ("▦", "Dashboard", "Visão geral do painel do professor com resumo de turmas, alunos e atividades.", 4, "dashboard",
         ["Ao entrar, você é direcionado automaticamente ao Dashboard.", "Os cards mostram turmas, alunos, aulas e avaliações pendentes da escola ativa.", "Se atuar em mais de uma escola, confira a escola ativa no cabeçalho antes de lançar.", "Use o menu lateral para acessar rapidamente qualquer módulo."]),
        ("👥", "Minhas Turmas", "Visualize suas turmas, alunos matriculados, horários e grade curricular.", 4, "turmas",
         ["A lista mostra somente turmas da escola selecionada.", "Cada card traz nome, série, turno e número de alunos.", "Use Diário para lançar a frequência da turma.", "Use Horário/alunos para ver a relação de estudantes."]),
        ("📖", "Diário de Classe", "Registre aulas, frequência dos alunos e conteúdos ministrados.", 5, "diario",
         ["Primeiro selecione a turma desejada; apenas turmas da escola ativa aparecem.", "Confira a data do lançamento.", "Desmarque Presente para registrar falta e marque a justificativa quando houver.", "A nota rápida é um apoio do dia; notas oficiais ficam em Avaliações.", "Salve o diário e confira as faltas acumuladas."]),
        ("🗓", "Planejamento", "Crie e gerencie planos de aula e planos anuais com base na BNCC.", 5, "planejamento",
         ["O módulo possui Planos de Aula e, numa próxima etapa, Planos Anuais.", "Clique em Novo Plano e selecione turma, disciplina e período.", "Preencha tema, objeto de conhecimento, habilidade BNCC, metodologia, recursos e avaliação.", "Acompanhe o status: Rascunho, Pendente, Validado ou Devolvido.", "Revise o plano salvo na lista ou na tela de detalhes."]),
        ("🏅", "Avaliações", "Crie avaliações, lance notas e acompanhe o desempenho dos alunos.", 5, "avaliacoes",
         ["Filtre por turma, disciplina e bimestre.", "Crie a avaliação em Lançar Notas informando tipo, data e conteúdo.", "Lance a nota de cada aluno na escala de 0 a 10.", "Confira o resumo de notas e a média por aluno.", "Abra o Boletim para médias, faltas, frequência e situação."]),
        ("📅", "Calendário", "Consulte o calendário escolar com feriados, eventos e períodos letivos.", 3, "calendario",
         ["Confira dias letivos, meta da LDB, feriados e total de eventos.", "Veja os meses e os principais eventos de cada período.", "Acompanhe avaliações e planos próximos da sua escola."]),
        ("✉", "Comunicados", "Receba e visualize ofícios e comunicados da secretaria e gestão escolar.", 3, "comunicados",
         ["Veja comunicados recebidos somente da sua escola.", "Use a busca para localizar um comunicado.", "Publique um novo comunicado para a escola ativa."]),
    ]
    total = sum(m[3] for m in modulos)
    cards = ""
    for icone, titulo, desc, passos, rota, itens in modulos:
        lis = "".join(f"<li>{e(item)}</li>" for item in itens)
        cards += f"""<details class="tutorial-card"><summary><div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start">
          <span class="icone-azul">{icone}</span><span class="tag">{passos} passos</span></div>
          <h3 style="margin:14px 0 6px;color:#102a4c">{e(titulo)}</h3><p style="color:#7b8aa0;font-size:13px;line-height:1.55">{e(desc)}</p>
          <span style="color:#0876ce;font-size:13px;font-weight:750">Ver passos ›</span></summary><ol>{lis}</ol>
          <p style="margin-top:14px"><a class="btn btn-sec" href="{p}/{rota}">Abrir {e(titulo)}</a></p></details>"""
    conteudo = f"""
    <div style="display:flex;gap:14px;align-items:flex-start;margin-bottom:18px"><span class="icone-azul" style="width:48px;height:48px;font-size:22px">📘</span>
      <div><h2 style="font-size:22px;color:#102a4c">Tutorial do Professor</h2><p style="color:#7b8aa0;font-size:13px;margin-top:4px">{len(modulos)} módulos · {total} passos no total · clique num módulo para ver o passo a passo</p></div></div>
    <div class="tutorial-grid">{cards}</div>"""
    return layout("Tutorial", ctx, conteudo, "tutorial")


def pagina_escolas(ctx, lista, msg=""):
    linhas = "".join(f"<tr><td><b>{e(x['nome'])}</b><br><small>{e(x['municipio'])} · /e/{e(x['slug'])}</small></td><td>{x['turmas']}</td><td>{x['alunos']}</td><td>{x['comunicados']}</td></tr>" for x in lista)
    conteudo = f"""<div class="caixa"><h2>Escolas conectadas simultaneamente</h2>
    <p class="sub">Um sistema, um banco só — cada escola isolada por <b>escola_id</b>. Em produção cada escola pode ter seu próprio endereço (ex.: <b>escola-paroquial-padre-pio.seusite.com</b>) apontando para este mesmo servidor.</p>
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}
    <table><tr><th>Escola</th><th>Turmas</th><th>Alunos</th><th>Comunicados</th></tr>{linhas}</table>
    <p style="margin-top:14px;font-size:13px;color:#6b7280">Para trocar de escola: saia e entre com o usuário dela (professor) ou, sendo gestor da rede, selecione a escola no login.</p></div>"""
    return layout("Escolas conectadas", ctx, conteudo, "escolas")


def pagina_importar(ctx, resultado=None):
    res = f"<div class='ok'>Importação concluída: {resultado['inseridos']} alunos inseridos, {resultado['ignorados']} ignorados, {resultado['turmas_criadas']} turma(s) criada(s) — tudo dentro desta escola.</div>" if resultado else ""
    conteudo = f"""<div class="caixa"><h2>Importar alunos (ponte com o EduGestão)</h2>
    <p class="sub">Sem API oficial do EduGestão, o caminho hoje é: exporte a relação de alunos lá (CSV/planilha da SEMED), ajuste para as colunas <b>nome;matricula;turma</b> e cole aqui. Cai direto na sua escola, <b>nas turmas do ano letivo ativo</b>, sem misturar com a outra escola nem com anos arquivados.</p>
    {res}
    <form method="post" action="{ctx['prefixo']}/importar"><input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
    <label>Arquivo CSV exportado (escolhe e cola o conteúdo)</label>
    <input type="file" accept=".csv,.txt" onchange="const f=this.files[0]; if(f){{const r=new FileReader(); r.onload=()=>document.getElementById('csv').value=r.result; r.readAsText(f);}}">
    <label>Conteúdo CSV</label><textarea id="csv" name="csv" rows="8" required placeholder="nome;matricula;turma&#10;Maria Silva;2026001;1º ANO A MATUTINO"></textarea>
    <p style="margin-top:14px"><button type="submit">Importar para esta escola</button></p></form></div>"""
    return layout("Importar do EduGestão", ctx, conteudo, "importar")


def pagina_ano_letivo(ctx, anos, msg=""):
    p = ctx["prefixo"]
    linhas = ""
    for a in anos:
        ativo = '<span class="tag">Ano ativo</span>' if a["ativo"] else '<span class="tag tag-cinza">Arquivado</span>'
        botao = "" if a["ativo"] else (f"<form method='post' action='{p}/ano-letivo/ativar' style='display:inline'>"
                                       f"<input type='hidden' name='csrf' value=\"{e(ctx['csrf'])}\">"
                                       f"<input type='hidden' name='ano_id' value=\"{a['id']}\">"
                                       f"<button type='submit' class='btn-sec' style='padding:6px 12px;font-size:12px'>Ativar</button></form>")
        linhas += (f"<tr><td><b>{a['ano']}</b></td><td>{e(a['inicio'] or '—')}</td><td>{e(a['fim'] or '—')}</td>"
                   f"<td>{a['turmas']} turma(s)</td><td>{ativo}</td><td>{botao}</td></tr>")
    conteudo = f"""
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}
    <div class="caixa"><h2>Ano Letivo</h2><p class="sub">O ano ativo define turmas, calendário e importações desta escola. Anos arquivados saem da rotina, mas os dados ficam guardados. Ao criar um ano novo, você pode <b>clonar turmas e alunos</b> do ano anterior (virada de ano/promoção) — notas e faltas não são copiadas.</p>
    <table><tr><th>Ano</th><th>Início</th><th>Fim</th><th>Turmas</th><th>Situação</th><th></th></tr>{linhas or '<tr><td colspan="6">Nenhum ano configurado.</td></tr>'}</table></div>
    <div class="caixa"><h2>Criar / ajustar ano</h2><p class="sub">Informe o ano e o período de aulas (a contagem de dias letivos do calendário sai dessas datas, já descontando feriados nacionais e o recesso de julho).</p>
    <form method="post" action="{p}/ano-letivo/salvar"><input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
    <div class="form-grid">
      <div><label>Ano *</label><input type="number" name="ano" required min="2020" max="2100" placeholder="2028"></div>
      <div><label>Início das aulas *</label><input type="date" name="inicio" required></div>
      <div><label>Fim das aulas *</label><input type="date" name="fim" required></div>
      <div><label>Virada de ano</label><select name="clonar"><option value="">Não clonar turmas</option><option value="1">Clonar turmas/alunos do ano anterior</option></select></div>
    </div><p style="margin-top:14px"><button type="submit">Salvar ano letivo</button></p></form></div>"""
    return layout("Ano Letivo", ctx, conteudo, "ano-letivo")


def pagina_usuarios(ctx, usuarios_lista, msg="", erro=""):
    p = ctx["prefixo"]
    papel_nome = {"professor": "Professor", "coordenador": "Coordenador", "gestor": "Gestor da rede"}
    linhas = ""
    for u in usuarios_lista:
        esc = e(u["escola_nome"] or "Rede (todas as escolas)")
        linhas += (f"<tr><td><b>{e(u['nome'])}</b></td><td>{e(_cpf_fmt(u['cpf']))}</td>"
                   f"<td><span class='tag'>{papel_nome.get(u['papel'], e(u['papel']))}</span></td><td>{esc}</td></tr>")
    op_papel = '<option value="professor">Professor</option><option value="coordenador">Coordenador</option>'
    if ctx["usuario"]["papel"] == "gestor":
        op_papel += '<option value="gestor">Gestor da rede</option>'
    conteudo = f"""
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}{"<div class='erro'>"+e(erro)+"</div>" if erro else ""}
    <div class="caixa"><h2>Usuários e acessos</h2><p class="sub">Contas individuais da escola ativa — cada pessoa entra com CPF + senha próprios e só enxerga o que o papel permite (professor: suas turmas; coordenação: correção e acompanhamento; gestão: a rede). Os acessos rápidos de demonstração continuam existindo apenas para teste.</p>
    <table><tr><th>Nome</th><th>CPF (login)</th><th>Papel</th><th>Escola</th></tr>{linhas or '<tr><td colspan="4">Nenhum usuário.</td></tr>'}</table></div>
    <div class="caixa"><h2>Novo usuário</h2><p class="sub">Cadastre professores e coordenadores reais da escola. A senha inicial é definida aqui e a pessoa já consegue entrar.</p>
    <form method="post" action="{p}/usuarios/criar"><input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
    <div class="form-grid">
      <div><label>Nome completo *</label><input name="nome" required placeholder="Ex.: Joana Pereira"></div>
      <div><label>CPF (só números) *</label><input name="cpf" required inputmode="numeric" maxlength="11" placeholder="00000000000"></div>
      <div><label>Papel *</label><select name="papel">{op_papel}</select></div>
      <div><label>Senha inicial *</label><input name="senha" required type="text" placeholder="mín. 6 caracteres"></div>
    </div><p style="margin-top:14px"><button type="submit">Criar usuário</button></p></form></div>"""
    return layout("Usuários e acessos", ctx, conteudo, "usuarios")


def pagina_auditoria(ctx, registros):
    linhas = ""
    for r in registros:
        linhas += (f"<tr><td>{e(r['criado_em'] or '')}</td><td><b>{e(r['usuario_nome'] or '—')}</b><br>"
                   f"<small style='color:#7b8aa0'>{e(r['papel'] or '')}</small></td><td>{e(r['acao'])}</td><td>{e(r['detalhe'])}</td></tr>")
    conteudo = f"""<div class="caixa"><h2>Auditoria</h2><p class="sub">Registro de quem fez o quê nesta escola (lançamentos, pareceres, criações e importações) — proteção para professores, coordenação e secretaria em caso de divergência.</p>
    <table><tr><th>Quando</th><th>Quem</th><th>Ação</th><th>Detalhe</th></tr>{linhas or '<tr><td colspan="4">Nenhum registro ainda. As próximas ações aparecem aqui.</td></tr>'}</table></div>"""
    return layout("Auditoria", ctx, conteudo, "auditoria")


def pagina_simples(ctx, titulo, ativo, corpo_html):
    return layout(titulo, ctx, f'<div class="caixa"><h2>{e(titulo)}</h2><p class="sub">{e(ctx["escola"]["nome"])}</p>{corpo_html}</div>', ativo)


def _cpf_fmt(cpf):
    d = "".join(ch for ch in str(cpf or "") if ch.isdigit()).zfill(11)[-11:]
    return f"{d[:3]}.{d[3:6]}.{d[6:9]}-{d[9:]}"


def pagina_perfil(ctx):
    u = ctx["usuario"]
    ini = "".join(x[0] for x in u["nome"].split()[:2]).upper()
    papel = "Professor" if u["papel"] == "professor" else "Gestor da rede"
    conteudo = f"""
    <div style="display:flex;justify-content:space-between;gap:14px;align-items:flex-start;flex-wrap:wrap;margin-bottom:18px">
      <h2 style="font-size:22px;color:#102a4c">Meu Perfil</h2><span class="tag">Ambiente fictício de demonstração</span></div>
    <div class="perfil-grid">
      <div>
        <div class="caixa"><h2>👤 Informações Pessoais</h2><p class="sub">Seus dados de identificação (fictícios nesta demonstração)</p>
          <div style="display:flex;gap:20px;align-items:center;flex-wrap:wrap;margin-bottom:8px"><div><span class="avatar perfil-avatar">{e(ini)}</span><br><span class="tag">Foto demo</span></div>
          <div style="flex:1;min-width:230px"><label>Nome Completo *</label><div class="campo-falso">{e(u['nome'])}</div></div></div>
          <div class="form-grid">
            <div><label>CPF (Login) 🔒</label><div class="campo-falso">{e(_cpf_fmt(u['cpf']))}</div><small style="color:#7b8aa0">Não pode ser alterado</small></div>
            <div><label>Data de Nascimento</label><div class="campo-falso">Não informado</div></div>
            <div><label>Celular</label><div class="campo-falso">(00) 00000-0000</div></div>
            <div><label>E-mail pessoal (recuperação de senha)</label><div class="campo-falso">usuario.demo@escola.local</div></div>
          </div></div>
        <div class="caixa"><h2>📍 Endereço</h2><p class="sub">Endereço de residência — não preenchido neste perfil fictício</p>
          <div class="form-grid"><div><label>CEP</label><div class="campo-falso">65705-000</div></div><div><label>Cidade</label><div class="campo-falso">Lago Verde</div></div>
          <div><label>Estado</label><div class="campo-falso">Maranhão</div></div><div><label>Bairro</label><div class="campo-falso">Não informado</div></div></div></div>
      </div>
      <div>
        <div class="caixa"><h2>🔒 Alterar Senha</h2><p class="sub">Defina uma nova senha para sua conta</p>
          <div class="ok">Neste ambiente fictício, as senhas demo são <b>prof123</b> (professores) e <b>admin123</b> (gestora). A troca real de senha entra com os usuários oficiais da rede.</div>
          <label>Senha Atual</label><div class="campo-falso">••••••••</div>
          <div class="form-grid"><div><label>Nova Senha</label><div class="campo-falso">Mín. 8 caracteres</div></div><div><label>Confirmar Nova Senha</label><div class="campo-falso">Repita a nova senha</div></div></div>
          <p style="font-size:12px;color:#7b8aa0;line-height:1.8;margin-top:12px">× Mín. 8 caracteres &nbsp; × Minúscula &nbsp; × Maiúscula &nbsp; × Número &nbsp; × Símbolo &nbsp; × Senhas conferem</p></div>
        <div class="caixa"><h2>🛡 Informações da Conta</h2><p class="sub">Dados gerenciados pelo administrador</p>
          <label>Perfis de Acesso</label><span class="tag">{e(papel)}</span>
          <label>Escola ativa</label><div class="campo-falso">{e(ctx['escola']['nome'])}</div>
          <label>Município</label><div class="campo-falso">{e(ctx['escola']['municipio'])}</div></div>
      </div>
    </div>"""
    return layout("Meu Perfil", ctx, conteudo, "perfil")
