"""Paginas HTML do clone (visual inspirado no print do Professor Online)."""
import html

def e(valor):
    return html.escape(str(valor if valor is not None else ""))

CSS = """
* { box-sizing: border-box; margin:0; font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; }
body { background:#f3f6f5; color:#1f2937; display:flex; min-height:100vh; }
a { color:#047857; text-decoration:none; }
aside { width:225px; flex-shrink:0; background:linear-gradient(180deg,#059669,#047857 60%,#065f46); color:#fff; display:flex; flex-direction:column; padding:18px 12px; position:sticky; top:0; height:100vh; }
.logo { padding:2px 10px 20px; border-bottom:1px solid rgba(255,255,255,.18); margin-bottom:14px; }
.logo b { font-size:17px; } .logo small { display:block; opacity:.75; font-size:12px; margin-top:2px; }
nav a { display:flex; gap:10px; align-items:center; color:#e7f5ee; padding:9px 12px; border-radius:9px; font-size:14px; margin:2px 0; }
nav a:hover { background:rgba(255,255,255,.12); } nav a.ativo { background:rgba(255,255,255,.22); font-weight:700; color:#fff; }
aside .rodape { margin-top:auto; border-top:1px solid rgba(255,255,255,.18); padding-top:12px; }
main { flex:1; min-width:0; }
.topo { background:#fff; border-bottom:1px solid #e5e7eb; padding:13px 26px; display:flex; align-items:center; gap:16px; position:sticky; top:0; z-index:5; }
.topo h1 { font-size:19px; }
.selo-escola { background:#d1fae5; color:#065f46; font-size:11px; font-weight:700; padding:5px 12px; border-radius:999px; letter-spacing:.3px; }
.topo .dir { margin-left:auto; display:flex; align-items:center; gap:16px; }
.avatar { width:38px; height:38px; border-radius:50%; background:#a7f3d0; color:#065f46; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:13px; }
.conteudo { padding:22px 26px 40px; max-width:1180px; margin:0 auto; }
.banner-escola { background:linear-gradient(90deg,#ecfdf5,#f0fdf9); border:1px solid #a7f3d0; border-radius:14px; padding:16px 20px; font-size:15px; margin-bottom:18px; }
.cards-topo { display:grid; grid-template-columns:repeat(4,1fr); gap:16px; margin-bottom:26px; }
.card-stat { background:#fff; border:1px solid #e5e7eb; border-radius:14px; padding:18px 20px; }
.card-stat small { color:#374151; font-weight:600; } .card-stat .num { font-size:26px; font-weight:800; margin:8px 0 2px; }
.card-stat span { color:#6b7280; font-size:12px; }
h2.titulo-secao { font-size:17px; margin-bottom:14px; }
.acesso { display:grid; grid-template-columns:repeat(3,1fr); gap:18px; margin-bottom:30px; }
.acesso a { border-radius:16px; padding:24px; color:#fff; min-height:118px; display:flex; flex-direction:column; }
.acesso .icone { width:42px; height:42px; border-radius:11px; background:rgba(255,255,255,.22); display:flex; align-items:center; justify-content:center; font-size:20px; margin-bottom:14px; }
.acesso b { font-size:17px; } .acesso small { opacity:.88; font-size:13px; margin-top:3px; }
.acesso .conta { margin-left:auto; font-size:22px; font-weight:800; align-self:flex-start; }
.azul{background:linear-gradient(135deg,#3b82f6,#1d4ed8)} .verde{background:linear-gradient(135deg,#10b981,#059669)}
.roxo{background:linear-gradient(135deg,#a855f7,#9333ea)} .laranja{background:linear-gradient(135deg,#f59e0b,#d97706)}
.ceu{background:linear-gradient(135deg,#0ea5e9,#0284c7)} .rosa{background:linear-gradient(135deg,#f43f5e,#e11d48)}
.caixa { background:#fff; border:1px solid #e5e7eb; border-radius:14px; padding:22px; margin-bottom:18px; }
.caixa h2 { font-size:19px; } .caixa .sub { color:#6b7280; font-size:13px; margin:4px 0 16px; }
table { width:100%; border-collapse:collapse; font-size:14px; }
th,td { text-align:left; padding:10px 12px; border-bottom:1px solid #eef2f1; }
th { color:#6b7280; font-size:12px; text-transform:uppercase; letter-spacing:.4px; }
input,select,textarea { width:100%; padding:11px 12px; border:1px solid #d1d5db; border-radius:9px; font-size:14px; background:#fff; }
label { display:block; font-size:13px; font-weight:600; margin:12px 0 5px; }
button, .btn { display:inline-block; background:#059669; color:#fff; border:0; padding:11px 20px; border-radius:9px; font-size:14px; font-weight:700; cursor:pointer; }
button:hover,.btn:hover{background:#047857}
.btn-sec { background:#e5e7eb; color:#374151; } .btn-sec:hover{background:#d1d5db}
.tag { background:#d1fae5; color:#065f46; font-size:11px; font-weight:700; padding:4px 10px; border-radius:999px; }
.erro { background:#fee2e2; color:#991b1b; border-radius:10px; padding:12px 16px; margin-bottom:16px; font-size:14px; }
.ok { background:#d1fae5; color:#065f46; border-radius:10px; padding:12px 16px; margin-bottom:16px; font-size:14px; }
.grid-turmas { display:grid; grid-template-columns:repeat(auto-fill,minmax(280px,1fr)); gap:16px; }
.card-turma { border:1px solid #e5e7eb; border-radius:14px; padding:18px; background:#fff; }
.card-turma b { font-size:15px; } .card-turma small { color:#6b7280; display:block; margin:5px 0 12px; }
.login-wrap { display:flex; min-height:100vh; width:100%; }
.login-lado { width:42%; background:linear-gradient(160deg,#059669,#065f46); color:#fff; display:flex; flex-direction:column; justify-content:center; padding:48px; }
.login-lado h1 { font-size:30px; margin-bottom:10px; } .login-form { flex:1; display:flex; align-items:center; justify-content:center; background:#f9fafb; }
.login-form .caixa { width:min(420px,92%); }
.demo { background:#fffbeb; border:1px solid #fcd34d; border-radius:10px; padding:12px 14px; font-size:12.5px; margin-top:18px; line-height:1.7; }
.barra { height:9px; background:#e5e7eb; border-radius:99px; overflow:hidden; min-width:90px; }
.barra i { display:block; height:100%; background:#059669; border-radius:99px; }
.barra i.baixa { background:#ef4444; } .barra i.media { background:#f59e0b; }
.grid2 { display:grid; grid-template-columns:1fr 1fr; gap:18px; }
.grid3 { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin-bottom:18px; }
.tag-amarela { background:#fef3c7; color:#92400e; } .tag-vermelha { background:#fee2e2; color:#991b1b; }
.tag-azul { background:#dbeafe; color:#1e40af; } .tag-cinza { background:#e5e7eb; color:#374151; }
.tag { white-space:nowrap; display:inline-block; }
.btn-perigo { background:#dc2626; } .btn-perigo:hover { background:#b91c1c; }
.btn-demo { width:100%; text-align:left; background:#fff; color:#065f46; border:1px solid #a7f3d0; margin-top:8px; }
.btn-demo:hover { background:#ecfdf5; } .btn-demo small { display:block; color:#6b7280; font-weight:400; }
.form-grid { display:grid; grid-template-columns:1fr 1fr; gap:0 16px; }
.form-cheio { grid-column:1 / -1; }
.login-lado .selo-demo { display:inline-block; background:rgba(255,255,255,.18); border:1px solid rgba(255,255,255,.4); padding:5px 12px; border-radius:999px; font-size:12px; font-weight:700; margin-bottom:18px; }
nav a { padding:8px 12px; }
@media (max-width:900px){ .grid2,.grid3,.form-grid{grid-template-columns:1fr} }
@media (max-width:900px){ .cards-topo{grid-template-columns:repeat(2,1fr)} .acesso{grid-template-columns:1fr} aside{width:64px} aside .logo small, nav a span, aside .rodape span{display:none} .login-lado{display:none} }
"""

NAV = [
    ("dashboard", "Dashboard", "▦"), ("turmas", "Minhas Turmas", "👥"),
    ("diario", "Diário · Faltas", "📖"), ("planejamento", "Planos de Aula", "🗓"),
    ("notas", "Notas", "✏️"), ("boletim", "Boletim", "🎓"),
    ("avaliacoes", "Avaliações", "🏅"), ("calendario", "Calendário", "📅"),
    ("comunicados", "Comunicados", "✉"), ("batepapo", "Bate-Papo", "💬"),
    ("tutorial", "Tutorial", "❔"), ("escolas", "Escolas conectadas", "🏫"),
    ("importar", "Importar do EduGestão", "⤒"),
]

LOGIN_DEMO = [
    # chave do /login-demo/<chave>, nome ficticio, escola (slug), cpf, senha, rotulo do botao
    ("maria", "Maria José da Silva", "pedro-martins-filho", "11111111111", "prof123",
     "👩‍🏫 Maria José — Professora, Escola A"),
    ("carlos", "Carlos Eduardo Pereira", "escola-exemplo", "22222222222", "prof123",
     "👨‍🏫 Carlos Eduardo — Professor, Escola B"),
    ("ana", "Ana Paula Ribeiro", "pedro-martins-filho", "00000000000", "admin123",
     "🧭 Ana Paula — Gestora da rede (qualquer escola)"),
]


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


def layout(titulo, ctx, conteudo, ativo="dashboard"):
    p = ctx["prefixo"]
    u = ctx["usuario"]
    ini = "".join(x[0] for x in u["nome"].split()[:2]).upper()
    links = "".join(
        f'<a href="{p}/{slug}" class="{"ativo" if slug==ativo else ""}"><span>{ic}</span><span>{rot}</span></a>'
        for slug, rot, ic in NAV)
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)} · Professor Online</title><style>{CSS}</style></head><body>
<aside><div class="logo">🎓 <b>Professor Online</b><small>Diário de Classe</small></div>
<nav>{links}</nav>
<div class="rodape"><nav>
<a href="{p}/perfil"><span>👤</span><span>Meu Perfil</span></a>
<a href="{p}/sair"><span>↩</span><span>Sair</span></a></nav></div></aside>
<main><div class="topo"><h1>{e(titulo)}</h1>
<span class="selo-escola">🏫 {e(ctx['escola']['nome'])}</span>
<div class="dir"><a href="{p}/comunicados" title="Comunicados">🔔</a>
<div style="text-align:right;line-height:1.15"><b style="font-size:13px">{e(u['nome'])}</b><br><small style="color:#6b7280">{e(u['papel'])}</small></div>
<div class="avatar">{e(ini)}</div></div></div>
<div class="conteudo">{conteudo}</div></main>{SCRIPT_TOKEN}</body></html>"""


def pagina_login(escolas_lista, slug_sel="", erro=""):
    opcoes = "".join(f'<option value="{e(x["slug"])}" {"selected" if x["slug"]==slug_sel else ""}>{e(x["nome"])}</option>' for x in escolas_lista)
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
<span style="color:#92400e">Ou digite: prof123 (professores) · admin123 (gestora)</span></div>
</div></div></div></body></html>"""


def pagina_dashboard(ctx, resumo, turmas_lista, total_turmas_escola, stats=None):
    p, esc_nome = ctx["prefixo"], ctx["escola"]["nome"]
    stats = stats or {}
    turma_cards = "".join(f"""
      <div class="card-turma"><b>{e(t['nome'])}</b><small>{e(t['serie'])} · {e(t['turno'])}</small>
      <span class="tag">Regente</span> <a class="btn btn-sec" href="{p}/turmas/{t['id']}" style="float:right;padding:7px 14px">Ver alunos</a></div>"""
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
    caixa_alertas = (f"<div class='caixa' style='border-color:#fcd34d;background:#fffbeb'><h2>🔎 Conferir antes do relatório</h2>"
                     f"<p class='sub'>Alertas calculados dos lançamentos desta escola</p><ul style='margin-left:20px;line-height:2'>"
                     + "".join(f"<li>{a}</li>" for a in alertas) + "</ul></div>") if alertas else ""
    conteudo = f"""
    <div class="banner-escola">🏫 <b>Escola Ativa:&nbsp; {e(esc_nome)}</b> &nbsp;<span class="tag tag-azul">ambiente fictício</span></div>
    <div class="cards-topo">
      <div class="card-stat"><small>Minhas Turmas</small><div class="num">{resumo['turmas']}</div><span>turmas atribuídas</span></div>
      <div class="card-stat"><small>Alunos</small><div class="num">{resumo['alunos']}</div><span>em todas as turmas</span></div>
      <div class="card-stat"><small>Aulas Hoje</small><div class="num">{resumo['aulas_hoje']}</div><span>turmas com diário hoje · {stats.get('faltas_hoje',0)} falta(s) hoje</span></div>
      <div class="card-stat"><small>Avaliações</small><div class="num">{resumo['pendentes']}</div><span>notas pendentes de lançamento</span></div>
    </div>
    <div class="grid3">
      <div class="card-stat"><small>Média geral (notas lançadas)</small><div class="num">{fmt(stats.get('media_geral'))}</div><span>escala 0–10 · aprovação fictícia ≥ 6,0</span></div>
      <div class="card-stat"><small>Frequência geral</small><div class="num">{fmt(stats.get('frequencia_geral'))}%</div><span>mínimo de 75% (LDB) sobre os dias registrados</span></div>
      <div class="card-stat"><small>Em risco / sem notas</small><div class="num">{stats.get('em_risco',0)} / {stats.get('sem_notas',0)}</div><span>alunos que pedem atenção</span></div>
    </div>
    {caixa_alertas}
    <h2 class="titulo-secao">Acesso Rápido</h2>
    <div class="acesso">
      <a class="azul" href="{p}/turmas"><span class="conta">{total_turmas_escola}</span><span class="icone">👥</span><b>Minhas Turmas</b><small>Visualize suas turmas e alunos</small></a>
      <a class="verde" href="{p}/diario"><span class="icone">📖</span><b>Diário · Faltas</b><small>Frequência do dia e faltas justificadas</small></a>
      <a class="roxo" href="{p}/planejamento"><span class="icone">🗓</span><b>Planos de Aula</b><small>Planejamento BNCC por turma e disciplina</small></a>
      <a class="laranja" href="{p}/notas"><span class="conta">{resumo['pendentes']}</span><span class="icone">✏️</span><b>Notas</b><small>Lançar notas por avaliação</small></a>
      <a class="ceu" href="{p}/boletim"><span class="icone">🎓</span><b>Boletim</b><small>Médias, faltas e situação do aluno</small></a>
      <a class="rosa" href="{p}/comunicados"><span class="icone">✉</span><b>Comunicados</b><small>Mensagens e ofícios recebidos</small></a>
    </div>
    <div class="grid2">
      <div class="caixa"><h2>📊 Desempenho por turma</h2><p class="sub">Média das notas e frequência acumulada registrada</p>
        <table><tr><th>Turma</th><th>Média</th><th>Frequência</th><th>Faltas</th><th></th></tr>{linhas_turma or '<tr><td colspan="5">Sem turmas.</td></tr>'}</table></div>
      <div class="caixa"><h2>🚩 Alunos com mais faltas</h2><p class="sub">Clique no aluno para abrir o boletim dele</p>
        <table><tr><th>Aluno</th><th>Faltas</th><th>Frequência</th><th>Situação</th></tr>{top_faltas}</table></div>
    </div>
    <div class="grid2">
      <div class="caixa"><h2>🗓 Próximos planos de aula</h2><ul style="margin:12px 0 0 20px;line-height:2">{prox_pl}</ul></div>
      <div class="caixa"><h2>🏅 Próximas avaliações</h2><ul style="margin:12px 0 0 20px;line-height:2">{prox_av}</ul>
        <h2 style="margin-top:20px">✉ Comunicados recentes</h2><ul style="margin:12px 0 0 20px;line-height:2">{rec_com}</ul></div>
    </div>
    <div class="caixa"><h2>Minhas Turmas</h2><p class="sub">Turmas atribuídas a você neste ano letivo</p>
    <div class="grid-turmas">{turma_cards}</div></div>"""
    return layout("Dashboard", ctx, conteudo, "dashboard")


def pagina_turmas(ctx, turmas_lista, contagens):
    linhas = "".join(
        f'<tr><td><b>{e(t["nome"])}</b></td><td>{e(t["serie"])}</td><td>{e(t["turno"])}</td>'
        f'<td>{contagens.get(t["id"],0)}</td><td><a href="{ctx["prefixo"]}/turmas/{t["id"]}">Ver alunos</a></td></tr>'
        for t in turmas_lista)
    return layout("Minhas Turmas", ctx, f'<div class="caixa"><h2>Minhas Turmas</h2><p class="sub">Somente turmas desta escola.</p><table><tr><th>Turma</th><th>Série</th><th>Turno</th><th>Alunos</th><th></th></tr>{linhas}</table></div>', "turmas")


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


def pagina_diario(ctx, turmas_lista, turma_sel, alunos, lanc, data, msg="", faltas_acum=None, resumo=None):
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
    conteudo = f"""<div class="caixa"><h2>Diário de Classe · Frequência e Faltas</h2><p class="sub">Lance a chamada do dia — fica só nesta escola. Falta justificada continua entrando no percentual (75%); a marca serve para acompanhamento da família/secretaria.</p>
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}
    <form method="get" action="{p}/diario" style="display:flex;gap:12px;flex-wrap:wrap;align-items:end">
      <div style="flex:2;min-width:220px"><label>Turma</label><select name="turma_id">{opcoes}</select></div>
      <div style="flex:1;min-width:160px"><label>Data</label><input type="date" name="data" value="{e(data)}"></div>
      <div><button type="submit" class="btn-sec">Carregar</button></div></form>
    <div style="margin-top:18px">{form}</div></div>{resumo_html}"""
    return layout("Diário de Classe", ctx, conteudo, "diario")


def _nl(txt):
    return e(txt).replace("\n", "<br>")


def tag_status_plano(s):
    cor = {"Aprovado": "tag", "Em revisão": "tag tag-amarela", "Rascunho": "tag tag-cinza"}.get(s, "tag tag-cinza")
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


def pagina_avaliacoes(ctx, lista, pendentes_total):
    linhas = ""
    for a in lista:
        linhas += (f"<tr><td><b>{e(a['titulo'])}</b><br><small style='color:#6b7280'>{e(a['turma_nome'] or '')} · {e(a['data'] or 'sem data')}</small></td>"
                   f"<td>{e(a['disciplina'])}<br><small>{e(a['bimestre'])}</small></td><td>{e(a['tipo'])}</td>"
                   f"<td>{fmt(a['media'])}</td><td>{a['lancadas']}/{a['total_alunos']}</td>"
                   f"<td><a href='{ctx['prefixo']}/notas?avaliacao_id={a['id']}'>Lançar / ver notas</a></td></tr>")
    tabela = linhas or '<tr><td colspan="6">Nenhuma avaliação.</td></tr>'
    corpo = f"<p style='margin-bottom:14px'>Total de notas pendentes nesta escola: <b>{pendentes_total}</b>. O lançamento é feito na página <a href='{ctx['prefixo']}/notas'>Notas</a>.</p>" + \
        f"<table><tr><th>Avaliação</th><th>Disciplina</th><th>Tipo</th><th>Média</th><th>Lançadas</th><th></th></tr>{tabela}</table>"
    return pagina_simples(ctx, "Avaliações", "avaliacoes", corpo)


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
    op_status = "".join(f'<option {"selected" if val("status")==s else ""}>{e(s)}</option>' for s in status_lista)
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


def pagina_planejamento(ctx, turmas_lista, planos, disciplinas, status_lista, msg="", turma_sel="", status_sel=""):
    p = ctx["prefixo"]
    op_turmas = "<option value=''>Todas as turmas</option>" + "".join(f'<option value="{t["id"]}" {"selected" if str(t["id"])==str(turma_sel) else ""}>{e(t["nome"])}</option>' for t in turmas_lista)
    op_status = "<option value=''>Todos os status</option>" + "".join(f'<option {"selected" if status_sel==s else ""}>{e(s)}</option>' for s in status_lista)
    linhas = ""
    for pl in planos:
        linhas += (f"<tr><td>{e(pl['data_aula'] or '—')}</td><td><b>{e(pl['turma_nome'])}</b><br><small style='color:#6b7280'>{e(pl['disciplina'])}</small></td>"
                   f"<td>{e(pl['objeto_conhecimento'] or pl['unidade_tematica'] or 'Sem objeto definido')}<br><small style='color:#6b7280'>{e(pl['habilidade_bncc'])}</small></td>"
                   f"<td>{tag_status_plano(pl['status'])}</td>"
                   f"<td><a href='{p}/planejamento/{pl['id']}'>Ver / editar</a> "
                   f"<form method='post' action='{p}/planejamento/excluir' style='display:inline'><input type='hidden' name='csrf' value=\"{e(ctx['csrf'])}\">"
                   f"<input type='hidden' name='plano_id' value=\"{pl['id']}\"><button type='submit' class='btn-perigo' style='padding:6px 12px;font-size:12px'>Excluir</button></form></td></tr>")
    conteudo = f"""
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}
    <div class="caixa"><h2>🗓 Planos de aula</h2><p class="sub">Planejamento alinhado à BNCC: unidade temática → objeto de conhecimento → habilidade → objetivo → metodologia → avaliação.</p>
    <form method="get" action="{p}/planejamento" style="display:flex;gap:12px;flex-wrap:wrap;align-items:end;margin-bottom:14px">
      <div style="flex:2;min-width:200px"><label>Turma</label><select name="turma_id">{op_turmas}</select></div>
      <div style="flex:1;min-width:160px"><label>Status</label><select name="status">{op_status}</select></div>
      <div><button type="submit" class="btn-sec">Filtrar</button></div></form>
    <table><tr><th>Data</th><th>Turma / disciplina</th><th>Objeto / habilidade</th><th>Status</th><th></th></tr>
    {linhas or '<tr><td colspan="5">Nenhum plano encontrado. Crie o primeiro abaixo.</td></tr>'}</table></div>
    <div class="caixa"><h2>➕ Novo plano de aula</h2><p class="sub">Preencha a partir da habilidade BNCC: comece pelo código, derive o objetivo observável e planeje a avaliação sobre a mesma habilidade.</p>
    {_form_plano(ctx, turmas_lista, disciplinas, status_lista)}</div>"""
    return layout("Planos de Aula", ctx, conteudo, "planejamento")


def pagina_plano_detalhe(ctx, plano, turmas_lista, disciplinas, status_lista, msg=""):
    def bloco(rotulo, campo):
        v = plano[campo] if campo in plano.keys() else ""
        corpo = _nl(v) or '<span style="color:#9ca3af">não preenchido</span>'
        return f"<h3 style='margin:16px 0 4px;font-size:14px'>{rotulo}</h3><p style='line-height:1.6'>{corpo}</p>"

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
    <div class="caixa"><h2>✏️ Editar plano</h2>{_form_plano(ctx, turmas_lista, disciplinas, status_lista, plano)}</div>"""
    return layout("Plano de Aula", ctx, conteudo, "planejamento")


def pagina_comunicados(ctx, lista, msg=""):
    itens = "".join(f"<table style='margin-bottom:14px'><tr><td><b>{e(c['titulo'])}</b><br><small style='color:#6b7280'>{e(c['criado_em'])} · {e(c['autor'] or '')}</small><br>{e(c['corpo'])}</td></tr></table>" for c in lista) or "<p>Nenhum comunicado.</p>"
    conteudo = f"""<div class="caixa"><h2>Comunicados</h2><p class="sub">Mensagem nova aparece só para quem está nesta escola.</p>
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}{itens}
    <form method="post" action="{ctx['prefixo']}/comunicados"><input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
    <label>Título</label><input name="titulo" required>
    <label>Mensagem</label><textarea name="corpo" rows="3" required></textarea>
    <p style="margin-top:14px"><button type="submit">Publicar comunicado</button></p></form></div>"""
    return layout("Comunicados", ctx, conteudo, "comunicados")


def pagina_escolas(ctx, lista, msg=""):
    linhas = "".join(f"<tr><td><b>{e(x['nome'])}</b><br><small>{e(x['municipio'])} · /e/{e(x['slug'])}</small></td><td>{x['turmas']}</td><td>{x['alunos']}</td><td>{x['comunicados']}</td></tr>" for x in lista)
    conteudo = f"""<div class="caixa"><h2>Escolas conectadas simultaneamente</h2>
    <p class="sub">Um sistema, um banco só — cada escola isolada por <b>escola_id</b>. Em produção cada escola pode ter seu próprio endereço (ex.: <b>pedro-martins-filho.seusite.com</b>) apontando para este mesmo servidor.</p>
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}
    <table><tr><th>Escola</th><th>Turmas</th><th>Alunos</th><th>Comunicados</th></tr>{linhas}</table>
    <p style="margin-top:14px;font-size:13px;color:#6b7280">Para trocar de escola: saia e entre com o usuário dela (professor) ou, sendo gestor da rede, selecione a escola no login.</p></div>"""
    return layout("Escolas conectadas", ctx, conteudo, "escolas")


def pagina_importar(ctx, resultado=None):
    res = f"<div class='ok'>Importação concluída: {resultado['inseridos']} alunos inseridos, {resultado['ignorados']} ignorados, {resultado['turmas_criadas']} turma(s) criada(s) — tudo dentro desta escola.</div>" if resultado else ""
    conteudo = f"""<div class="caixa"><h2>Importar alunos (ponte com o EduGestão)</h2>
    <p class="sub">Sem API oficial do EduGestão, o caminho hoje é: exporte a relação de alunos lá (CSV/planilha da SEMED), ajuste para as colunas <b>nome;matricula;turma</b> e cole aqui. Cai direto na sua escola, sem misturar com a outra.</p>
    {res}
    <form method="post" action="{ctx['prefixo']}/importar"><input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
    <label>Arquivo CSV exportado (escolhe e cola o conteúdo)</label>
    <input type="file" accept=".csv,.txt" onchange="const f=this.files[0]; if(f){{const r=new FileReader(); r.onload=()=>document.getElementById('csv').value=r.result; r.readAsText(f);}}">
    <label>Conteúdo CSV</label><textarea id="csv" name="csv" rows="8" required placeholder="nome;matricula;turma&#10;Maria Silva;2026001;1º ANO A MATUTINO"></textarea>
    <p style="margin-top:14px"><button type="submit">Importar para esta escola</button></p></form></div>"""
    return layout("Importar do EduGestão", ctx, conteudo, "importar")


def pagina_simples(ctx, titulo, ativo, corpo_html):
    return layout(titulo, ctx, f'<div class="caixa"><h2>{e(titulo)}</h2><p class="sub">{e(ctx["escola"]["nome"])}</p>{corpo_html}</div>', ativo)


def pagina_perfil(ctx):
    u = ctx["usuario"]
    cpf = e(u["cpf"])
    conteudo = f"""<div class="caixa"><h2>Meu Perfil</h2><p class="sub">Dados da sessão atual</p>
    <table><tr><th>Nome</th><td>{e(u['nome'])}</td></tr><tr><th>CPF</th><td>{cpf}</td></tr>
    <tr><th>Papel</th><td>{e(u['papel'])}</td></tr><tr><th>Escola</th><td>{e(ctx['escola']['nome'])}</td></tr></table></div>"""
    return layout("Meu Perfil", ctx, conteudo, "")
