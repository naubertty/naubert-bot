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
@media (max-width:900px){ .cards-topo{grid-template-columns:repeat(2,1fr)} .acesso{grid-template-columns:1fr} aside{width:64px} aside .logo small, nav a span, aside .rodape span{display:none} .login-lado{display:none} }
"""

NAV = [
    ("dashboard", "Dashboard", "▦"), ("turmas", "Minhas Turmas", "👥"),
    ("diario", "Diário de Classe", "📖"), ("planejamento", "Planejamento", "🗓"),
    ("avaliacoes", "Avaliações", "🏅"), ("calendario", "Calendário", "📅"),
    ("comunicados", "Comunicados", "✉"), ("batepapo", "Bate-Papo", "💬"),
    ("tutorial", "Tutorial", "❔"), ("escolas", "Escolas conectadas", "🏫"),
    ("importar", "Importar do EduGestão", "⤒"),
]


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
<div class="dir"><a href="{p}/comunicados" title="Comunicados">🔔</a><div class="avatar">{e(ini)}</div></div></div>
<div class="conteudo">{conteudo}</div></main></body></html>"""


def pagina_login(escolas_lista, slug_sel="", erro=""):
    opcoes = "".join(f'<option value="{e(x["slug"])}" {"selected" if x["slug"]==slug_sel else ""}>{e(x["nome"])}</option>' for x in escolas_lista)
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Entrar · Professor Online</title><style>{CSS}</style></head><body>
<div class="login-wrap"><div class="login-lado"><h1>Professor Online</h1>
<p>Diário de Classe Digital — rede municipal de Lago Verde/MA.<br><br>
As escolas desta rede trabalham no <b>mesmo sistema</b>, cada uma com seus dados isolados.</p></div>
<div class="login-form"><div class="caixa"><h2>Entrar</h2><p class="sub">Selecione a escola e use CPF e senha.</p>
{"<div class='erro'>"+e(erro)+"</div>" if erro else ""}
<form method="post" action="/login">
<label>Escola</label><select name="escola_slug" required>{opcoes}</select>
<label>CPF</label><input name="cpf" inputmode="numeric" autocomplete="username" required placeholder="Somente números">
<label>Senha</label><input name="senha" type="password" autocomplete="current-password" required>
<div style="margin-top:18px"><button type="submit" style="width:100%">Entrar</button></div></form>
<div class="demo"><b>⚠ Usuários de demonstração (remover em produção):</b><br>
• Escola A (Pedro Martins Filho): CPF <b>11111111111</b> · senha <b>prof123</b><br>
• Escola B (Exemplo): CPF <b>22222222222</b> · senha <b>prof123</b><br>
• Gestor da rede (vê qualquer escola): CPF <b>00000000000</b> · senha <b>admin123</b></div>
</div></div></div></body></html>"""


def pagina_dashboard(ctx, resumo, turmas_lista, total_turmas_escola):
    p, esc_nome = ctx["prefixo"], ctx["escola"]["nome"]
    turma_cards = "".join(f"""
      <div class="card-turma"><b>{e(t['nome'])}</b><small>{e(t['serie'])} · {e(t['turno'])}</small>
      <span class="tag">Regente</span> <a class="btn btn-sec" href="{p}/turmas/{t['id']}" style="float:right;padding:7px 14px">Ver alunos</a></div>"""
        for t in turmas_lista) or "<p>Nenhuma turma.</p>"
    conteudo = f"""
    <div class="banner-escola">🏫 <b>Escola Ativa:&nbsp; {e(esc_nome)}</b></div>
    <div class="cards-topo">
      <div class="card-stat"><small>Minhas Turmas</small><div class="num">{resumo['turmas']}</div><span>turmas atribuídas</span></div>
      <div class="card-stat"><small>Alunos</small><div class="num">{resumo['alunos']}</div><span>em todas as turmas</span></div>
      <div class="card-stat"><small>Aulas Hoje</small><div class="num">{resumo['aulas_hoje']}</div><span>turmas com diário lançado hoje</span></div>
      <div class="card-stat"><small>Avaliações</small><div class="num">{resumo['pendentes']}</div><span>pendentes de correção</span></div>
    </div>
    <h2 class="titulo-secao">Acesso Rápido</h2>
    <div class="acesso">
      <a class="azul" href="{p}/turmas"><span class="conta">{total_turmas_escola}</span><span class="icone">👥</span><b>Minhas Turmas</b><small>Visualize suas turmas e alunos</small></a>
      <a class="verde" href="{p}/diario"><span class="conta">{resumo['alunos']}</span><span class="icone">📖</span><b>Diário de Classe</b><small>Frequência e notas dos alunos</small></a>
      <a class="roxo" href="{p}/planejamento"><span class="icone">🗓</span><b>Planejamento</b><small>Planos de aula e cronograma</small></a>
      <a class="laranja" href="{p}/avaliacoes"><span class="conta">{resumo['pendentes']}</span><span class="icone">🏅</span><b>Avaliações</b><small>Provas e trabalhos pendentes</small></a>
      <a class="ceu" href="{p}/calendario"><span class="icone">📅</span><b>Calendário Escolar</b><small>Visualize o calendário do ano letivo</small></a>
      <a class="rosa" href="{p}/comunicados"><span class="icone">✉</span><b>Comunicados</b><small>Mensagens e ofícios recebidos</small></a>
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
    linhas = "".join(f"<tr><td>{e(a['nome'])}</td><td>{e(a['matricula'])}</td></tr>" for a in alunos)
    return layout("Turma", ctx, f"""<div class="caixa"><h2>{e(turma['nome'])}</h2><p class="sub">{e(turma['serie'])} · {e(turma['turno'])} · {len(alunos)} alunos</p>
    <table><tr><th>Aluno</th><th>Matrícula</th></tr>{linhas}</table>
    <p style="margin-top:16px"><a class="btn" href="{ctx['prefixo']}/diario?turma_id={turma['id']}">Lançar no diário</a></p></div>""", "turmas")


def pagina_diario(ctx, turmas_lista, turma_sel, alunos, lanc, data, msg=""):
    p = ctx["prefixo"]
    opcoes = "".join(f'<option value="{t["id"]}" {"selected" if turma_sel and t["id"]==turma_sel["id"] else ""}>{e(t["nome"])}</option>' for t in turmas_lista)
    linhas = ""
    if turma_sel:
        for a in alunos:
            l = lanc.get(a["id"])
            marcado = "checked" if (l is None or l["presente"]) else ""
            nota = (str(l["nota"]).replace(".", ",") if l and l["nota"] is not None else "")
            linhas += (f'<tr><td>{e(a["nome"])}</td><td>{e(a["matricula"])}</td>'
                       f'<td><input type="checkbox" name="presente_{a["id"]}" {marcado} style="width:auto"></td>'
                       f'<td><input name="nota_{a["id"]}" value="{e(nota)}" inputmode="decimal" placeholder="—" style="width:90px"></td></tr>')
    form = f"""<form method="post" action="{p}/diario/salvar">
      <input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
      <input type="hidden" name="turma_id" value="{turma_sel['id'] if turma_sel else ''}">
      <input type="hidden" name="data" value="{e(data)}">
      <table><tr><th>Aluno</th><th>Matrícula</th><th>Presente</th><th>Nota</th></tr>{linhas}</table>
      <p style="margin-top:16px"><button type="submit">Salvar diário</button></p></form>""" if turma_sel else ""
    conteudo = f"""<div class="caixa"><h2>Diário de Classe</h2><p class="sub">Frequência e notas — dados ficam só nesta escola.</p>
    {"<div class='ok'>"+e(msg)+"</div>" if msg else ""}
    <form method="get" action="{p}/diario" style="display:flex;gap:12px;flex-wrap:wrap;align-items:end">
      <div style="flex:2;min-width:220px"><label>Turma</label><select name="turma_id">{opcoes}</select></div>
      <div style="flex:1;min-width:160px"><label>Data</label><input type="date" name="data" value="{e(data)}"></div>
      <div><button type="submit" class="btn-sec">Carregar</button></div></form>
    <div style="margin-top:18px">{form}</div></div>"""
    return layout("Diário de Classe", ctx, conteudo, "diario")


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
