"""Paginas HTML do clone (visual refinado a partir das referencias do Professor Online)."""
import calendar as _calendario
import html
from datetime import date as _date

import config
from db import DISCIPLINAS as DISCIPLINAS_LISTA
from tema import CSS_TEMA, ICONES, JS_TEMA

def e(valor):
    return html.escape(str(valor if valor is not None else ""))

CSS = ""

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
PAPEIS = {"professor": "Professor(a)", "coordenador": "Coordenação", "gestor": "Gestão da rede"}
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


TURNOS = ["Manhã", "Tarde", "Noite", "Integral"]


def _campo(nome, rotulo, valor="", tipo="text", extra=""):
    return (f'<label>{e(rotulo)}<input name="{nome}" type="{tipo}" value="{e(valor)}" {extra}></label>')


def _select(nome, rotulo, opcoes, atual=""):
    ops = "".join(f'<option value="{e(v)}"{" selected" if str(v) == str(atual) else ""}>{e(r)}</option>'
                  for v, r in opcoes)
    return f'<label>{e(rotulo)}<select name="{nome}">{ops}</select></label>'


def _aviso_msg(msg):
    if not msg:
        return ""
    ok = not any(x in msg.lower() for x in ("não", "nao", "inválid", "invalid", "já", "apenas", "pode", "só", "tem "))
    return f'<div class="{"ok" if ok else "erro"}">{e(msg)}</div>'


def _form(ctx, acao, conteudo, rotulo, classe="btn", extra_form=""):
    return (f'<form method="post" action="{ctx["prefixo"]}/{acao}" class="form-inline" {extra_form}>'
            f'<input type="hidden" name="csrf" value="{e(ctx["csrf"])}">{conteudo}'
            f'<button type="submit" class="{classe}">{rotulo}</button></form>')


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
if(t){try{sessionStorage.setItem('po_token',t);}catch(e){}
document.addEventListener('click',function(e){var a=e.target&&e.target.closest?e.target.closest('a[href]'):null;if(!a)return;
try{if(a.href.indexOf('/sair')>-1){var sairUrl=new URL(a.href);sairUrl.searchParams.set('s',t);a.href=sairUrl.toString();try{sessionStorage.removeItem('po_token');}catch(err){}return;}
if(a.origin===location.origin&&a.pathname.indexOf('/login-demo/')!==0){var url=new URL(a.href);if(!url.searchParams.get('s')){url.searchParams.set('s',t);a.href=url.toString();}}}catch(err){}},true);
document.addEventListener('submit',function(e){try{var url=new URL(e.target.action||location.href);if(url.origin===location.origin&&!url.searchParams.get('s')){url.searchParams.set('s',t);e.target.action=url.toString();}}catch(err){}},true);}})();</script>
"""


def _links_nav(p, itens, ativo):
    return "".join(
        f'<a href="{p}/{slug}" class="{"ativo" if slug==ativo else ""}"><span class="ic">{ICONES.get(slug, ic)}</span><span>{rot}</span></a>'
        for slug, rot, ic in itens)


def _aviso(ctx):
    if not ctx.get("aviso"):
        return ""
    return ('<div class="erro" style="background:#fef3c7;color:#92400e;border:1px solid #fcd34d">'
            '🔒 ' + e(ctx["aviso"]) + '</div>')


def _bloco_bimestres(ctx, status):
    p = ctx["prefixo"]
    ano = ctx.get("ano", config.ANO_LETIVO)
    linhas = ""
    for bim, info in status.items():
        if info:
            situacao = '<span class="tag tag-vermelha">Fechado</span>'
            detalhe = "fechado em " + e(info["fechado_em"])
            acao, rotulo, classe = "reabrir", "Reabrir", "btn-sec"
        else:
            situacao = '<span class="tag">Aberto</span>'
            detalhe = ""
            acao, rotulo, classe = "fechar", "Fechar bimestre", "btn-sec"
        form = (f'<form method="post" action="{p}/bimestres/alterar" style="display:inline">'
                f'<input type="hidden" name="csrf" value="{e(ctx["csrf"])}">'
                f'<input type="hidden" name="ano" value="{ano}">'
                f'<input type="hidden" name="bimestre" value="{e(bim)}">'
                f'<input type="hidden" name="acao" value="{acao}">'
                f'<button type="submit" class="{classe}">{rotulo}</button></form>')
        linhas += f"<tr><td><b>{e(bim)}</b></td><td>{situacao}</td><td>{detalhe}</td><td>{form}</td></tr>"
    return ('<div class="caixa"><h2>🔒 Fechamento de bimestres — ' + str(ano) + '</h2>'
            '<p class="sub">Com o bimestre fechado, diário, aulas, notas e planejamento daquele período ficam somente '
            'leitura. Só a coordenação ou a gestão reabre.</p>'
            '<table><tr><th>Bimestre</th><th>Situação</th><th></th><th></th></tr>' + linhas + '</table></div>')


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
<title>{e(titulo)} · Professor Online</title><style>{CSS}</style></head><body class="app">
<aside><div class="logo"><span class="logo-icone">{ICONES["diario"]}</span><span><b>Professor Online</b><small>Diário de Classe</small></span></div>
<nav>{links}</nav>
<div class="rodape"><nav>
<a href="{p}/perfil" class="{"ativo" if ativo=="perfil" else ""}">{ICONES["perfil"]}<span>Meu Perfil</span></a>
<a href="{p}/sair">{ICONES["sair"]}<span>Sair</span></a></nav></div></aside>
<main><div class="topo"><button type="button" class="hamb" aria-label="Recolher ou abrir menu">☰</button><h1>{e(titulo)}</h1>
<span class="selo-escola" title="Escola ativa">{e(ctx['escola']['nome'])} · {ctx.get('ano', config.ANO_LETIVO)}</span>
<div class="dir"><a href="{p}/comunicados" title="Comunicados" aria-label="Comunicados">{ICONES["comunicados"]}</a>
<div style="text-align:right;line-height:1.2"><b style="font-size:13.5px">{e(u['nome'])}</b><br><small style="font-size:12px">{e(PAPEIS.get(u['papel'], u['papel']))}</small></div>
<div class="avatar">{e(ini)}</div></div></div>
<div class="conteudo">{_aviso(ctx)}{conteudo}</div></main>{SCRIPT_TOKEN}{JS_TEMA}</body></html>"""


DIAS_CURTOS = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]
MESES_CURTOS = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
ORDEM_SITUACAO = [("Aprovado", "#10b981"), ("Recuperação", "#f59e0b"), ("Abaixo da média", "#f97316"),
                  ("Risco por faltas", "#ef4444"), ("Sem notas", "#cbd5e1")]


def _iniciais(nome):
    partes = [x for x in str(nome or "").split() if x]
    return "".join(x[0] for x in partes[:2]).upper() or "?"


def _data_br(iso):
    if not iso:
        return ""
    return f"{iso[8:10]}/{iso[5:7]}"


def _saudacao():
    from datetime import datetime, timedelta, timezone
    h = datetime.now(timezone(timedelta(hours=-3))).hour
    return "Bom dia" if h < 12 else ("Boa tarde" if h < 18 else "Boa noite")


def _semana_html(stats, hoje_iso):
    from datetime import date as _d, timedelta as _td
    hoje = _d.fromisoformat(hoje_iso)
    ini = hoje - _td(days=hoje.weekday())
    marcas = {pl["data_aula"] for pl in stats.get("planos_proximos", [])}
    marcas |= {a["data"] for a in stats.get("proximas_avaliacoes", []) if a["data"]}
    cols = ""
    for i in range(7):
        dia = ini + _td(days=i)
        iso = dia.isoformat()
        cls = "dia hoje" if iso == hoje_iso else "dia"
        ponto = '<i class="ponto"></i>' if iso in marcas else '<i class="ponto vazio"></i>'
        cols += f'<div class="{cls}"><small>{DIAS_CURTOS[i]}</small><b>{dia.day}</b>{ponto}</div>'
    return f'<div class="semana">{cols}</div>'


def _eventos_html(ctx, stats):
    p = ctx["prefixo"]
    itens = [(pl["data_aula"], f"Plano · {pl['disciplina']}", pl["turma_nome"], f"{p}/planejamento/{pl['id']}")
             for pl in stats.get("planos_proximos", [])]
    itens += [(a["data"], f"Avaliação · {a['titulo']}", a["disciplina"], f"{p}/avaliacoes")
              for a in stats.get("proximas_avaliacoes", []) if a["data"]]
    itens.sort(key=lambda x: x[0])
    if not itens:
        return '<p class="sub">Nenhum plano ou avaliação para os próximos dias.</p>'
    return "".join(
        f'<a class="evento" href="{e(link)}"><span class="evento-data">{_data_br(d)}</span>'
        f'<span><b>{e(t)}</b><small>{e(sub)}</small></span></a>'
        for d, t, sub, link in itens[:4])


def _donut_html(situacoes):
    total = sum(situacoes.values())
    r, circ = 52, 2 * 3.14159265 * 52
    if not total:
        return '<div class="donut-vazio">Sem alunos</div>'
    trechos, acum = "", 0.0
    for nome, cor in ORDEM_SITUACAO:
        n = situacoes.get(nome, 0)
        if not n:
            continue
        seg = circ * n / total
        trechos += (f'<circle r="{r}" cx="70" cy="70" fill="none" stroke="{cor}" stroke-width="16" '
                    f'stroke-dasharray="{seg:.2f} {circ:.2f}" stroke-dashoffset="{-acum:.2f}"></circle>')
        acum += seg
    legenda = "".join(
        f'<li><span class="bolinha" style="background:{cor}"></span>{e(nome)}<b>{situacoes.get(nome, 0)}</b></li>'
        for nome, cor in ORDEM_SITUACAO)
    return (f'<div class="donut-wrap"><svg viewBox="0 0 140 140" class="donut" aria-label="Situação dos alunos">'
            f'<g transform="rotate(-90 70 70)">{trechos}</g></svg>'
            f'<div class="donut-centro"><b>{total}</b><small>alunos</small></div></div>'
            f'<ul class="legenda">{legenda}</ul>')


def _barras_html(aulas):
    if not aulas:
        return '<p class="sub">Sem registros nos últimos dias.</p>'
    mx = max([n for _, n in aulas] + [1])
    cols = ""
    for iso, n in aulas:
        from datetime import date as _d
        nome = DIAS_CURTOS[_d.fromisoformat(iso).weekday()]
        altura = max(4, round(n * 100 / mx)) if n else 0
        cols += (f'<div class="bcol"><b>{n}</b><div class="btrilha"><i style="height:{altura}%"></i></div>'
                 f'<small>{nome}</small></div>')
    return f'<div class="bgrafico">{cols}</div>'


def _kanban_html(ctx, stats):
    p = ctx["prefixo"]
    cont = stats.get("planos_contagem", {})
    tons = {"Rascunho": "cinza", "Pendente": "azul", "Validado": "verde", "Devolvido": "vermelho"}
    colunas = ""
    for st in STATUS_PLANO_DASH:
        cartoes = ""
        for pl in stats.get("planos_kanban", {}).get(st, []):
            cartoes += (f'<a class="kcard" href="{p}/planejamento/{pl["id"]}">'
                        f'<b>{e(pl["disciplina"])}</b><small>{e(pl["turma_nome"])} · {_data_br(pl["data_aula"])}</small>'
                        f'<span class="kavatar" title="{e(pl["professor_nome"] or "")}">'
                        f'{e(_iniciais(pl["professor_nome"]))}</span></a>')
        vazio = '<p class="kvazio">Nenhum plano</p>' if not cartoes else ""
        colunas += (f'<div class="kcol kcol-{tons.get(st, "cinza")}"><div class="kcol-topo"><b>{e(st)}</b>'
                    f'<span class="kcont">{cont.get(st, 0)}</span></div>{cartoes}{vazio}</div>')
    return f'<div class="kanban">{colunas}</div>'


STATUS_PLANO_DASH = ["Rascunho", "Pendente", "Validado", "Devolvido"]


def _faltas_html(ctx, stats):
    p = ctx["prefixo"]
    linhas = ""
    for b in stats.get("top_faltas", []):
        linhas += (f'<a class="pessoa" href="{p}/boletim/aluno/{b["aluno"]["id"]}">'
                   f'<span class="avatar-m">{e(_iniciais(b["aluno"]["nome"]))}</span>'
                   f'<span class="pessoa-texto"><b>{e(b["aluno"]["nome"])}</b>'
                   f'<small>{b["faltas"]} falta(s) · {b["justificadas"]} justificada(s)</small></span>'
                   f'{tag_situacao(b["situacao"])}</a>')
    return linhas or '<p class="sub">Sem lançamentos de frequência ainda.</p>'


def _turmas_html(ctx, stats):
    p = ctx["prefixo"]
    linhas = ""
    for pt in stats.get("por_turma", []):
        t = pt["turma"]
        freq = pt["frequencia"]
        classe = "" if freq is None or freq >= 85 else ("media" if freq >= 75 else "baixa")
        largura = 0 if freq is None else max(0, min(100, freq))
        linhas += (f'<a class="turma-linha" href="{p}/boletim?turma_id={t["id"]}">'
                   f'<div class="turma-topo"><span><b>{e(t["nome"])}</b><small>{pt["alunos"]} alunos · '
                   f'média {fmt(pt["media"])}</small></span><b class="pct">{fmt(freq) + "%" if freq is not None else "—"}</b></div>'
                   f'<div class="barra-h"><i class="{classe}" style="width:{largura:.0f}%"></i></div></a>')
    return linhas or '<p class="sub">Nenhuma turma atribuída.</p>'


def pagina_dashboard(ctx, resumo, turmas_lista, total_turmas_escola, stats=None):
    p, esc_nome = ctx["prefixo"], ctx["escola"]["nome"]
    stats = stats or {}
    ano = ctx.get("ano", config.ANO_LETIVO)
    hoje = _date.today()
    primeiro = ctx["usuario"]["nome"].split()[0]
    atencao = stats.get("em_risco", 0) + stats.get("sem_notas", 0) + stats.get("abaixo_media", 0)
    freq = stats.get("frequencia_geral")
    alertas = []
    if stats.get("em_risco"):
        alertas.append(f'<a href="{p}/boletim"><b>{stats["em_risco"]}</b> aluno(s) abaixo de 75% de frequência</a>')
    if stats.get("sem_notas"):
        alertas.append(f'<a href="{p}/notas"><b>{stats["sem_notas"]}</b> aluno(s) sem nenhuma nota</a>')
    if stats.get("abaixo_media"):
        alertas.append(f'<a href="{p}/boletim"><b>{stats["abaixo_media"]}</b> aluno(s) com média abaixo de 6,0</a>')
    if stats.get("planos_rascunho"):
        alertas.append(f'<a href="{p}/planejamento"><b>{stats["planos_rascunho"]}</b> plano(s) em rascunho</a>')
    faixa = (f'<div class="faixa-alertas">{"".join(f"<span>{a}</span>" for a in alertas)}</div>') if alertas else ""
    cabecalho = (f'<div class="dash-topo"><div><h2>{_saudacao()}, {e(primeiro)}!</h2>'
                 f'<p class="sub">{e(esc_nome)} · ano letivo {ano} · {e(config.MUNICIPIO)}</p></div>'
                 f'<span class="data-hoje">{DIAS_CURTOS[hoje.weekday()]}, {hoje.day} de {MESES_CURTOS[hoje.month - 1]} de {hoje.year}</span></div>')
    stats_cards = f"""<div class="kpis">
  <div class="kpi"><span class="kpi-icone azul">{ICONES["turmas"]}</span><div><small>Turmas</small><b class="num">{resumo['turmas']}</b><span>atribuídas a você</span></div></div>
  <div class="kpi"><span class="kpi-icone verde">{ICONES["usuarios"]}</span><div><small>Alunos</small><b class="num">{resumo['alunos']}</b><span>nas suas turmas</span></div></div>
  <div class="kpi"><span class="kpi-icone laranja">{ICONES["boletim"]}</span><div><small>Frequência geral</small><b class="num">{fmt(freq)}%</b><span>meta mínima de 75%</span></div></div>
  <div class="kpi"><span class="kpi-icone roxo">{ICONES["avaliacoes"]}</span><div><small>Notas pendentes</small><b class="num">{resumo['pendentes']}</b><span>{atencao} aluno(s) precisam de atenção</span></div></div>
</div>"""
    linha1 = f"""<div class="linha l1">
  <section class="caixa"><div class="caixa-topo"><h2>Desempenho por turma</h2><a href="{p}/boletim">Ver boletim</a></div>
    <div class="turmas-lista">{_turmas_html(ctx, stats)}</div></section>
  <section class="caixa"><div class="caixa-topo"><h2>Situação dos alunos</h2></div>
    {_donut_html(stats.get("situacoes", {}))}</section>
  <section class="caixa"><div class="caixa-topo"><h2>Esta semana</h2><a href="{p}/calendario">Calendário</a></div>
    {_semana_html(stats, hoje.isoformat())}<div class="eventos">{_eventos_html(ctx, stats)}</div></section>
</div>"""
    linha2 = f"""<div class="linha l2">
  <section class="caixa"><div class="caixa-topo"><h2>Alunos com mais faltas</h2><a href="{p}/boletim">Ver todos</a></div>
    <div class="pessoas">{_faltas_html(ctx, stats)}</div></section>
  <section class="caixa"><div class="caixa-topo"><h2>Registros de frequência</h2><small>últimos 7 dias</small></div>
    {_barras_html(stats.get("aulas_7dias", []))}</section>
</div>"""
    quadro = f"""<section class="caixa"><div class="caixa-topo"><h2>Planos de aula</h2>
    <a href="{p}/planejamento">Abrir planejamento</a></div>{_kanban_html(ctx, stats)}</section>"""
    acesso = f"""<div class="rapido">
  <a href="{p}/diario">{ICONES["diario"]}<span>Diário de classe</span></a>
  <a href="{p}/notas">{ICONES["notas"]}<span>Lançar notas</span></a>
  <a href="{p}/planejamento">{ICONES["planejamento"]}<span>Planejar aula</span></a>
  <a href="{p}/avaliacoes">{ICONES["avaliacoes"]}<span>Avaliações</span></a>
  <a href="{p}/comunicados">{ICONES["comunicados"]}<span>Comunicados</span></a>
  <a href="{p}/turmas">{ICONES["turmas"]}<span>Minhas turmas</span></a>
</div>"""
    conteudo = f"{cabecalho}{faixa}{stats_cards}{acesso}{linha1}{linha2}{quadro}"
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


def pagina_turmas(ctx, turmas_lista, contagens, professores=None, pode_criar=False, msg=""):
    p = ctx["prefixo"]
    cards = "".join(f"""
      <div class="card-turma"><div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start"><b>{e(t['nome'])}</b><span class="tag">{'Regente' if t['regente'] else 'Professor'}</span></div>
      <small>{e(t['serie'])} · Turno: {e(t['turno'])}</small>
      <div class="turma-meta"><span>👥 {contagens.get(t['id'], 0)} alunos</span><span>📖 Ano {ctx.get("ano", config.ANO_LETIVO)}</span></div>
      <div class="turma-acoes"><a class="btn" href="{p}/diario?turma_id={t['id']}">📖 Diário</a><a class="btn btn-sec" href="{p}/turmas/{t['id']}">🕘 Horário / alunos</a></div></div>"""
        for t in turmas_lista) or '<div class="caixa empty"><div class="vazio-icone">👥</div>Nenhuma turma atribuída nesta escola.</div>'
    nova = ""
    if pode_criar:
        prof_ops = [("", "Sem regente")] + [(x["id"], x["nome"]) for x in (professores or [])]
        nova = (f'<details class="caixa cadastro"><summary><b>+ Nova turma</b> <small>cadastre a turma do ano letivo</small></summary>'
                f'<form method="post" action="{p}/turmas/salvar" class="grade-form">'
                f'<input type="hidden" name="csrf" value="{e(ctx["csrf"])}"><input type="hidden" name="turma_id" value="">'
                + _campo("nome", "Nome da turma", extra='placeholder="ex.: 6º A" required')
                + _campo("serie", "Série / ano", extra='placeholder="ex.: 6º ano"')
                + _select("turno", "Turno", [(t, t) for t in TURNOS], "Manhã")
                + _select("professor_id", "Professor regente", prof_ops)
                + '<button type="submit" class="btn">Salvar turma</button></form></details>')
    conteudo = f"""{_aviso_msg(msg)}<div style="display:flex;justify-content:space-between;gap:14px;align-items:flex-start;flex-wrap:wrap;margin-bottom:18px">
      <div><h2 style="font-size:22px;color:#102a4c">Minhas Turmas</h2><p style="color:#7b8aa0;font-size:13px;margin-top:4px">Turmas em que você leciona na escola ativa — {e(ctx['escola']['nome'])}.</p></div>
      <span class="tag">{len(turmas_lista)} turma(s)</span></div>{nova}<div class="grid-turmas">{cards}</div>"""
    return layout("Minhas Turmas", ctx, conteudo, "turmas")


def pagina_turma_detalhe(ctx, turma, alunos, disciplinas=None, professores=None, pode_gerir=False,
                         pode_alunos=False, msg=""):
    p = ctx["prefixo"]
    disciplinas = disciplinas or []
    professores = professores or []
    csrf = e(ctx["csrf"])
    prof_ops = [("", "Sem regente")] + [(x["id"], x["nome"]) for x in professores]
    tid = turma["id"]

    editar = ""
    if pode_gerir:
        editar = (f'<details class="caixa cadastro"><summary><b>Editar turma</b> <small>nome, série, turno e regente</small></summary>'
                  f'<form method="post" action="{p}/turmas/salvar" class="grade-form">'
                  f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="turma_id" value="{tid}">'
                  + _campo("nome", "Nome da turma", turma["nome"], extra="required")
                  + _campo("serie", "Série / ano", turma["serie"])
                  + _select("turno", "Turno", [(t, t) for t in TURNOS], turma["turno"] or "Manhã")
                  + _select("professor_id", "Professor regente", prof_ops, turma["professor_id"] or "")
                  + '<button type="submit" class="btn">Salvar alterações</button></form></details>')

    linhas = ""
    for a in alunos:
        if pode_alunos:
            acoes = (f'<form method="post" action="{p}/alunos/salvar" class="linha-aluno">'
                     f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="turma_id" value="{tid}">'
                     f'<input type="hidden" name="aluno_id" value="{a["id"]}">'
                     f'<input name="nome" value="{e(a["nome"])}" required aria-label="Nome do aluno">'
                     f'<input name="matricula" value="{e(a["matricula"])}" aria-label="Matrícula" placeholder="matrícula">'
                     f'<button type="submit" class="btn btn-sec">Salvar</button></form>'
                     f'<form method="post" action="{p}/alunos/excluir" class="form-inline" '
                     f'onsubmit="return confirm(\'Excluir este aluno? Só é possível se ele não tiver registros.\')">'
                     f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="turma_id" value="{tid}">'
                     f'<input type="hidden" name="aluno_id" value="{a["id"]}">'
                     f'<button type="submit" class="btn btn-perigo">Excluir</button></form>')
        else:
            acoes = ""
        linhas += (f"<tr><td colspan=\"1\" style=\"min-width:320px\">{acoes or e(a['nome'])}</td>"
                   f"<td><a href='{p}/boletim/aluno/{a['id']}'>Boletim</a></td></tr>")
    tabela_alunos = (f'<table><tr><th>Aluno (nome e matrícula)</th><th></th></tr>{linhas}</table>'
                     if linhas else '<p class="sub">Nenhum aluno cadastrado nesta turma.</p>')
    novo_aluno = ""
    if pode_alunos:
        novo_aluno = (f'<details class="caixa cadastro"><summary><b>+ Adicionar aluno</b> <small>matrícula única na escola</small></summary>'
                      f'<form method="post" action="{p}/alunos/salvar" class="grade-form">'
                      f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="turma_id" value="{tid}">'
                      + _campo("nome", "Nome completo", extra="required")
                      + _campo("matricula", "Matrícula", extra='placeholder="opcional"')
                      + '<button type="submit" class="btn">Adicionar</button></form></details>')

    disc_linhas = ""
    for d in disciplinas:
        remover = ""
        if pode_gerir:
            remover = (f'<form method="post" action="{p}/disciplinas/remover" class="form-inline">'
                       f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="turma_id" value="{tid}">'
                       f'<input type="hidden" name="disciplina" value="{e(d["disciplina"])}">'
                       f'<button type="submit" class="btn btn-perigo">Remover</button></form>')
        disc_linhas += (f"<tr><td><b>{e(d['disciplina'])}</b></td><td>{e(d['professor_nome'] or 'Sem professor')}</td>"
                        f"<td>{remover}</td></tr>")
    disc_form = ""
    if pode_gerir:
        disc_form = (f'<details class="caixa cadastro"><summary><b>+ Vincular disciplina</b> <small>professor de cada disciplina da turma</small></summary>'
                     f'<form method="post" action="{p}/disciplinas/salvar" class="grade-form">'
                     f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="turma_id" value="{tid}">'
                     + _select("disciplina", "Disciplina", [(d, d) for d in DISCIPLINAS_LISTA])
                     + _select("professor_id", "Professor", prof_ops[1:] or [("", "Cadastre professores antes")])
                     + '<button type="submit" class="btn">Vincular</button></form></details>')
    tabela_disc = (f'<table><tr><th>Disciplina</th><th>Professor</th><th></th></tr>{disc_linhas}</table>'
                   if disc_linhas else '<p class="sub">Nenhuma disciplina vinculada. Sem vínculo, o professor regente aparece como responsável.</p>')

    return layout(f"Turma {turma['nome']}", ctx, f"""{_aviso_msg(msg)}
    <div class="caixa"><h2>{e(turma['nome'])}</h2><p class="sub">{e(turma['serie'] or 'Série não informada')} · {e(turma['turno'] or 'Turno não informado')} · {len(alunos)} aluno(s) · ano {turma['ano']}</p>
    <p style="display:flex;gap:10px;flex-wrap:wrap;margin-top:12px">
      <a class="btn" href="{p}/diario?turma_id={tid}">Lançar faltas e aulas</a>
      <a class="btn btn-sec" href="{p}/notas?turma_id={tid}">Lançar notas</a>
      <a class="btn btn-sec" href="{p}/boletim?turma_id={tid}">Boletim da turma</a>
      <a class="btn btn-sec" href="{p}/planejamento?turma_id={tid}">Planos de aula</a></p></div>
    {editar}
    <div class="grid2">
      <div class="caixa"><h2>Alunos</h2><p class="sub">Edite o nome ou a matrícula direto na lista.</p>{tabela_alunos}{novo_aluno}</div>
      <div class="caixa"><h2>Disciplinas e professores</h2><p class="sub">Quem leciona cada disciplina desta turma.</p>{tabela_disc}{disc_form}</div>
    </div>""", "turmas")


def _acoes_aula(ctx, a):
    """Editar o conteudo e excluir um registro de aula (so quem registrou, ou coordenacao/gestao)."""
    usuario = ctx["usuario"]
    if not (usuario["papel"] in ("coordenador", "gestor") or a["professor_id"] == usuario["id"]):
        return ""
    p, csrf, aid = ctx["prefixo"], e(ctx["csrf"]), a["id"]
    return (f'<details class="edita-aula"><summary>Editar</summary>'
            f'<form method="post" action="{p}/aulas/salvar" class="grade-form">'
            f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="aula_id" value="{aid}">'
            f'<label>Conteúdo<textarea name="conteudo" rows="2">{e(a["conteudo"])}</textarea></label>'
            f'<label>Observações<input name="observacoes" value="{e(a["observacoes"])}"></label>'
            f'<button type="submit" class="btn btn-sec">Salvar</button></form></details>'
            f'<form method="post" action="{p}/aulas/excluir" class="form-inline" '
            f'onsubmit="return confirm(\'Excluir este registro de aula?\')">'
            f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="aula_id" value="{aid}">'
            f'<button type="submit" class="btn btn-perigo">Excluir</button></form>')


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
                         f"<td><b>{e(a['disciplina'])}</b> — {e(a['conteudo'])}</td><td><span class='tag'>Registrado</span></td>"
                         f"<td>{_acoes_aula(ctx, a)}</td></tr>")
    registros_html = f"""<div class="caixa"><h2>Registros Diários</h2><p class="sub">Aulas registradas nesta turma (conteúdo ministrado). A coordenação acompanha estes registros e o status do diário.</p>
    <table><tr><th>Data</th><th>Dia</th><th>Bimestre</th><th>Aulas</th><th>Conteúdo</th><th>Status</th><th></th></tr>{linhas_aulas or '<tr><td colspan="7">Nenhuma aula registrada ainda. Use o formulário acima.</td></tr>'}</table></div>""" if turma_sel else ""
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
    <div class="caixa"><h2>🎓 Boletim da turma</h2><p class="sub">Médias por disciplina, faltas e situação (regra de referência, ajustável em db.py: média ≥ 6,0 aprovado · 4,0–5,9 recuperação · frequência &lt; 75% = risco por faltas). Clique no aluno para o detalhe.</p>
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
        ano = config.ANO_LETIVO
        inicio, fim = _date(ano, 2, 1), _date(ano, 12, 15)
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
        <p style="font-size:12px;color:#7b8aa0;line-height:1.6;margin-top:18px">As conversas são separadas por escola. O envio em tempo real entra numa próxima etapa.</p></div>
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
    <label>Conteúdo CSV</label><textarea id="csv" name="csv" rows="8" required placeholder="nome;matricula;turma&#10;Maria Silva;2027001;1º ANO A MATUTINO"></textarea>
    <p style="margin-top:14px"><button type="submit">Importar para esta escola</button></p></form></div>"""
    return layout("Importar do EduGestão", ctx, conteudo, "importar")


def pagina_ano_letivo(ctx, anos, msg="", bimestres=None):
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
    conteudo += _bloco_bimestres(ctx, bimestres or {})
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


def pagina_perfil(ctx, msg="", erro=""):
    u = ctx["usuario"]
    papel_nome = {"professor": "Professor(a)", "coordenador": "Coordenação pedagógica",
                  "gestor": "Gestão da rede"}.get(u["papel"], u["papel"])
    aviso_troca = ('<div class="erro">Você entrou com uma senha provisória. Crie uma nova senha para continuar.</div>'
                   if ctx.get("trocar_senha") else "")
    bloco_msg = f"<div class='ok'>{e(msg)}</div>" if msg else ""
    bloco_erro = f"<div class='erro'>{e(erro)}</div>" if erro else ""
    conteudo = f"""
    <h2 style="font-size:22px;color:#102a4c;margin-bottom:18px">Meu Perfil</h2>
    {bloco_msg}{bloco_erro}
    <div class="caixa"><h2>👤 Meus dados</h2><p class="sub">Dados de acesso ao sistema</p>
      <div class="form-grid">
        <div><label>Nome</label><div class="campo-falso">{e(u['nome'])}</div></div>
        <div><label>CPF (login)</label><div class="campo-falso">{e(_cpf_fmt(u['cpf']))}</div></div>
        <div><label>Perfil</label><div class="campo-falso">{e(papel_nome)}</div></div>
        <div><label>Escola</label><div class="campo-falso">{e(ctx['escola']['nome'])} · {e(ctx['escola']['municipio'])}</div></div>
      </div></div>
    <div class="caixa"><h2>🔒 Alterar senha</h2>
      <p class="sub">Mínimo de 8 caracteres, com letras e números. A nova senha não pode ser o seu CPF.</p>
      {aviso_troca}
      <form method="post" action="{ctx['prefixo']}/perfil/senha">
        <input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
        <div class="form-grid">
          <div class="form-cheio"><label>Senha atual</label><input type="password" name="senha_atual" required autocomplete="current-password"></div>
          <div><label>Nova senha</label><input type="password" name="nova_senha" required minlength="8" autocomplete="new-password"></div>
          <div><label>Confirmar nova senha</label><input type="password" name="confirmar_senha" required minlength="8" autocomplete="new-password"></div>
        </div>
        <p style="margin-top:14px"><button type="submit">Salvar nova senha</button></p>
      </form></div>"""
    return layout("Meu Perfil", ctx, conteudo, "perfil")
