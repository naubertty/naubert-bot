"""Paginas HTML do clone (visual refinado a partir das referencias do Professor Online)."""
import html
import urllib.parse
from datetime import date as _date
from datetime import datetime

import config
from db import AULAS_MAX, DIAS_HORARIO, NIVEL_ENSINO_PADRAO, MEDIA_APROVACAO, FREQUENCIA_MINIMA, BIMESTRES
BIMESTRES_LISTA = BIMESTRES
FREQUENCIA_MINIMA_CFG = FREQUENCIA_MINIMA
import calendario
import db
from db import DISCIPLINAS as DISCIPLINAS_LISTA
from tema import CSS_TEMA, ICONES, JS_TEMA

def e(valor):
    return html.escape(str(valor if valor is not None else ""))

CSS = ""

NAV_PRINCIPAL = [
    ("dashboard", "Dashboard", ""), ("preencher", "Área do Professor", ""), ("turmas", "Minhas Turmas", ""), ("alunos", "Alunos", ""),
    ("diario", "Diário de Classe", ""), ("planejamento", "Planejamento", ""),
    ("notas", "Avaliações", ""), ("calendario", "Calendário", ""),
    ("comunicados", "Comunicados", ""), ("batepapo", "Bate-Papo", ""),
    ("tutorial", "Tutorial", ""),
]
NAV_GESTAO = [
    ("boletim", "Boletim", ""),
]
NAV_REDE = [
    ("professores", "Professores", ""), ("disciplinas", "Disciplinas", ""), ("aulas", "Quadro de aulas", ""),
    ("configuracao", "Configuração inicial", ""),
    ("escolas", "Escolas conectadas", ""), ("importar", "Importar do EduGestão", "⤒"),
    ("usuarios", "Equipe e acessos", ""), ("dados", "Dados e backup", ""), ("ano-letivo", "Ano Letivo", ""), ("auditoria", "Auditoria", ""),
]
PAPEIS = {"professor": "Professor(a)", "coordenador": "Coordenação", "gestor": "Gestão da rede"}
ITENS_GESTAO = {"usuarios", "ano-letivo", "auditoria", "dados", "professores", "disciplinas", "aulas", "configuracao"}
NAV = NAV_PRINCIPAL + NAV_GESTAO + NAV_REDE
ICONES.setdefault("alunos", ICONES["usuarios"])
ICONES.setdefault("dados", ICONES["diario"])

LOGIN_DEMO = [
    # chave do /login-demo/<chave>, nome ficticio, escola (slug), cpf, senha, rotulo do botao
    ("maria", "Maria José da Silva", "escola-paroquial-padre-pio", "11111111111", "prof123",
     "Maria José — Professora, Escola Paroquial Padre Pio"),
    ("carlos", "Carlos Eduardo Pereira", "escola-exemplo", "22222222222", "prof123",
     "Carlos Eduardo — Professor, escola parceira"),
    ("ana", "Ana Paula Ribeiro", "escola-paroquial-padre-pio", "00000000000", "admin123",
     "Ana Paula — Gestora da rede (qualquer escola)"),
    ("fernanda", "Fernanda Costa", "escola-paroquial-padre-pio", "33333333333", "coord123",
     "Fernanda Costa — Coordenadora (corrige planos), Padre Pio"),
    ("ricardo", "Ricardo Almeida", "escola-exemplo", "44444444444", "coord123",
     "Ricardo Almeida — Coordenador, escola parceira"),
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
document.addEventListener('submit',function(e){try{var f=e.target;var url=new URL(f.action||location.href);if(url.origin!==location.origin)return;if((f.method||'get').toLowerCase()==='get'){if(!f.querySelector('input[name="s"]')){var h=document.createElement('input');h.type='hidden';h.name='s';h.value=t;f.appendChild(h);}}else if(!url.searchParams.get('s')){url.searchParams.set('s',t);f.action=url.toString();}}catch(err){}},true);}})();</script>
"""


def _links_nav(p, itens, ativo):
    return "".join(
        f'<a href="{p}/{slug}" class="{"ativo" if slug==ativo else ""}"><span class="ic">{ICONES.get(slug, ic)}</span><span>{rot}</span></a>'
        for slug, rot, ic in itens)


def _aviso(ctx):
    if not ctx.get("aviso"):
        return ""
    return ('<div class="erro" style="background:#fef3c7;color:#92400e;border:1px solid #fcd34d">'
            '' + e(ctx["aviso"]) + '</div>')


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
    return ('<div class="caixa"><h2>Fechamento de bimestres — ' + str(ano) + '</h2>'
            '<p class="sub">Com o bimestre fechado, diário, aulas, notas e planejamento daquele período ficam somente '
            'leitura. Só a coordenação ou a gestão reabre.</p>'
            '<table><tr><th>Bimestre</th><th>Situação</th><th></th><th></th></tr>' + linhas + '</table></div>')


def layout(titulo, ctx, conteudo, ativo="dashboard"):
    p = ctx["prefixo"]
    u = ctx["usuario"]
    ini = "".join(x[0] for x in u["nome"].split() if x[0].isalpha())[:2].upper()
    nav_rede = NAV_REDE if u["papel"] in ("coordenador", "gestor") else [i for i in NAV_REDE if i[0] not in ITENS_GESTAO]
    links = (
        _links_nav(p, NAV_PRINCIPAL, ativo)
        + '<div class="nav-grupo">Notas e desempenho</div>' + _links_nav(p, NAV_GESTAO, ativo)
        + '<div class="nav-grupo">Rede municipal</div>' + _links_nav(p, nav_rede, ativo)
    )
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)} · Professor Online</title><style>{CSS}</style></head><body class="app">
<aside><div class="logo"><img class="logo-img" src="/assets/logo-escola.png" alt="Logo da escola"><span><b>Professor Online</b><small>Diário de Classe</small></span></div>
<nav>{links}</nav>
<div class="rodape"><nav>
<a href="{p}/perfil" class="{"ativo" if ativo=="perfil" else ""}">{ICONES["perfil"]}<span>Meu Perfil</span></a>
<a href="{p}/sair">{ICONES["sair"]}<span>Sair</span></a></nav></div></aside>
<main><div class="topo"><button type="button" class="hamb" aria-label="Recolher ou abrir menu"></button><h1>{e(titulo)}</h1>
<span class="selo-escola" title="Escola ativa">{e(ctx['escola']['nome'])} · {ctx.get('ano', config.ANO_LETIVO)}</span>
<div class="dir"><a href="{p}/comunicados" title="Comunicados" aria-label="Comunicados">{ICONES["comunicados"]}</a>
<div style="text-align:right;line-height:1.2"><b style="font-size:13.5px">{e(u['nome'])}</b><br><small style="font-size:12px">{e(PAPEIS.get(u['papel'], u['papel']))}</small></div>
<div class="avatar">{e(ini)}</div></div></div>
<div class="conteudo">{_aviso(ctx)}{conteudo}</div></main>{SCRIPT_TOKEN}{JS_TEMA}</body></html>"""


def _kpi(icone, titulo, valor, sub):
    return (f'<div class="kpi4"><div><small>{titulo}</small><b>{valor}</b><span>{sub}</span></div>'
            f'<span class="kpi4-icone">{ICONES[icone]}</span></div>')


def _acesso(p, cor, icone, badge, titulo, sub, href):
    selo = f'<span class="acc-badge">{badge}</span>' if badge is not None else ""
    return (f'<a class="acc acc-{cor}" href="{p}{href}"><div class="acc-topo">'
            f'<span class="acc-icone">{ICONES[icone]}</span>{selo}</div>'
            f'<b>{titulo}</b><small>{sub}</small></a>')


def _zero_traco(n):
    return "-" if not n else str(n)


def pagina_dashboard(ctx, resumo, turmas_lista, total_turmas_escola, stats=None):
    p, esc_nome = ctx["prefixo"], ctx["escola"]["nome"]
    stats = stats or {}
    cont = {pt["turma"]["id"]: pt["alunos"] for pt in stats.get("por_turma", [])}
    comunicados = len(stats.get("comunicados_recentes", []))
    kpis = (_kpi("turmas", "Minhas Turmas", resumo["turmas"], "turmas atribuídas")
            + _kpi("usuarios", "Alunos", resumo["alunos"], "em todas as turmas")
            + _kpi("diario", "Aulas Hoje", _zero_traco(resumo.get("aulas_hoje", 0)), "aulas registradas")
            + _kpi("avaliacoes", "Avaliações", _zero_traco(resumo["pendentes"]), "pendentes de correção"))
    acessos = (_acesso(p, "azul", "turmas", resumo["turmas"], "Minhas Turmas",
                       "Visualize suas turmas e alunos", "/turmas")
               + _acesso(p, "verde", "diario", resumo["alunos"], "Diário de Classe",
                         "Frequência e notas dos alunos", "/diario")
               + _acesso(p, "roxo", "planejamento", None, "Planejamento",
                         "Planos de aula e cronograma", "/planejamento")
               + _acesso(p, "laranja", "avaliacoes", resumo["pendentes"], "Avaliações",
                         "Provas e trabalhos pendentes", "/avaliacoes")
               + _acesso(p, "celeste", "calendario", None, "Calendário Escolar",
                         "Visualize o calendário do ano letivo", "/calendario")
               + _acesso(p, "vermelho", "comunicados", comunicados, "Comunicados",
                         "Mensagens e ofícios recebidos", "/comunicados"))
    cards = ""
    for t in turmas_lista:
        serie_turno = " • ".join(x for x in (t["serie"], t["turno"]) if x)
        cards += (f'<div class="turma-card"><div class="turma-topo"><div><b>{e(t["nome"])}</b>'
                  f'<small>{e(serie_turno)}</small></div>'
                  f'<span class="tag-papel{"" if t["regente"] else " outro"}">'
                  f'{"Regente" if t["regente"] else "Professor"}</span></div>'
                  f'<div class="turma-rodape"><span>{cont.get(t["id"], 0)} alunos</span>'
                  f'<span class="turma-links"><a href="{p}/turmas/{t["id"]}">Alunos</a>'
                  f'<a href="{p}/diario?turma_id={t["id"]}">Diário</a>'
                  f'<a href="{p}/boletim?turma_id={t["id"]}">Boletim</a></span></div></div>')
    cards = cards or '<p class="sub">Nenhuma turma atribuída a você neste ano letivo.</p>'
    conteudo = f"""
    <div class="escola-ativa"><span class="ea-icone">{ICONES["escolas"]}</span>
      <span>Escola Ativa:</span><b>{e(esc_nome)}</b></div>
    <div class="kpis4">{kpis}</div>
    <h2 class="titulo-secao">Acesso Rápido</h2>
    <div class="acessos">{acessos}</div>
    <section class="caixa minhas-turmas"><h2>Minhas Turmas</h2>
      <p class="sub">Turmas atribuídas a você neste ano letivo</p>
      <div class="turmas-grid">{cards}</div></section>"""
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


def horario_grade_html(grade):
    """Grade semanal (Seg a Sex) com siglas coloridas, como na tela de horário do diário."""
    if not grade or (not grade["celulas"] and not any(grade["aulas"].values())):
        return ('<p class="sub hor-vazio-txt">Horário ainda não cadastrado. '
                'A coordenação monta o horário na tela da turma.</p>')
    cab = "".join(f"<th>{d}</th>" for _, d in DIAS_HORARIO)
    linhas = ""
    for n in range(1, grade["maxima"] + 1):
        hora = grade["aulas"].get(n) or "--:--"
        celulas = ""
        for dia, _ in DIAS_HORARIO:
            c = grade["celulas"].get((dia, n))
            if c:
                celulas += (f'<td><span class="hor-chip" title="{e(c["disciplina"])}">{e(c["sigla"])}</span>'
                            f'<small class="hor-prof">{e(c["professor"])}</small></td>')
            else:
                celulas += '<td><span class="hor-traco">–</span></td>'
        linhas += f'<tr><td class="hor-aula"><b>{n}ª</b><small>{e(hora)}</small></td>{celulas}</tr>'
    return f'<div class="hor-scroll"><table class="hor-tab"><tr><th>Aula</th>{cab}</tr>{linhas}</table></div>'


def horario_editor_html(ctx, turma, grade, professores, disciplinas):
    p, csrf, tid = ctx["prefixo"], e(ctx["csrf"]), turma["id"]
    prof_ops = [("", "Professor da disciplina")] + [(x["id"], x["nome"]) for x in professores]
    dia_ops = [(d, n) for d, n in DIAS_HORARIO]
    aula_ops = [(n, f"{n}ª aula") for n in range(1, AULAS_MAX + 1)]
    disc_ops = [(d, d) for d in DISCIPLINAS_LISTA]
    return (f'<form method="post" action="{p}/horarios/salvar" class="grade-form hor-form">'
            f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="turma_id" value="{tid}">'
            + _select("dia", "Dia", dia_ops, 1)
            + _select("aula", "Aula", aula_ops, 1)
            + _campo("hora", "Início", extra='placeholder="07:15" maxlength="5"')
            + _select("disciplina", "Disciplina", disc_ops, DISCIPLINAS_LISTA[0])
            + _select("professor_id", "Professor", prof_ops)
            + '<div class="hor-acoes"><button type="submit" class="btn">Salvar aula</button>'
            + f'<button type="submit" class="btn btn-perigo" formaction="{p}/horarios/excluir">Limpar esta aula</button>'
            + '</div></form>')


def modal_horario(ctx, turma, grade):
    tid = turma["id"]
    return (f'<dialog class="hor-modal" id="hor-{tid}"><div class="hor-head"><b>{ICONES["calendario"]} '
            f'Horário - {e(turma["nome"])}</b>'
            f'<button type="button" class="hor-x" aria-label="Fechar" '
            f'onclick="this.closest(\'dialog\').close()">×</button></div>'
            f'{horario_grade_html(grade)}'
            f'<div class="hor-foot"><button type="button" class="btn btn-sec" '
            f'onclick="this.closest(\'dialog\').close()">Fechar</button></div></dialog>')


def pagina_turmas(ctx, turmas_lista, contagens, professores=None, pode_criar=False, msg="", horarios=None):
    p = ctx["prefixo"]
    horarios = horarios or {}
    cards = "".join(f"""
      <div class="turma-card"><div class="turma-topo"><div><b>{e(t['nome'])}</b>
      <small>{e(t['serie'])} · Turno: {e(t['turno'])}</small></div>
      <span class="tag-papel{'' if t['regente'] else ' outro'}">{'Regente' if t['regente'] else 'Professor'}</span></div>
      <div class="turma-meta"><span>{ICONES['usuarios']} {contagens.get(t['id'], 0)} alunos</span>
      <span>{ICONES['diario']} Ano {ctx.get("ano", config.ANO_LETIVO)}</span></div>
      <div class="turma-acoes"><a class="btn btn-sec" href="{p}/diario?turma_id={t['id']}">{ICONES['diario']} Diário</a>
      <button type="button" class="btn btn-sec" onclick="document.getElementById('hor-{t['id']}').showModal()">{ICONES['calendario']} Horário</button></div>
      </div>""" for t in turmas_lista) + "".join(modal_horario(ctx, t, horarios.get(t["id"])) for t in turmas_lista)
    cards = cards or '<div class="caixa empty"><div class="vazio-icone"></div>Nenhuma turma atribuída nesta escola.</div>'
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
                         pode_alunos=False, msg="", grade=None):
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
                  + '<button type="submit" class="btn">Salvar alterações</button></form></details>'
                  + f'<form method="post" action="{p}/turmas/excluir" class="form-inline" style="margin-top:10px" '
                    f'onsubmit="return confirm(\'Excluir esta turma? Só é possível se não houver alunos nem registros.\')">'
                    f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="turma_id" value="{tid}">'
                    f'<button type="submit" class="btn btn-perigo">Excluir turma</button></form>')

    linhas = ""
    for a in alunos:
        if pode_alunos:
            acoes = (f'<b>{e(a["nome"])}</b> <a href="{p}/alunos/{a["id"]}" class="btn btn-sec">Ficha</a> '
                     f'<form method="post" action="{p}/alunos/excluir" class="form-inline" '
                     f'onsubmit="return confirm(\'Excluir este aluno? Só é possível se ele não tiver frequência ou notas.\')">'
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
        novo_aluno = (f'<details class="caixa cadastro"><summary><b>+ Adicionar aluno</b> <small>ficha completa em Alunos</small></summary>'
                      f'<form method="post" action="{p}/alunos/salvar" class="grade-form">'
                      f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="turma_id" value="{tid}">'
                      + _campo("nome", "Nome completo", extra="required")
                      + _campo("matricula", "Matrícula", extra="required")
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

    if pode_gerir:
        bloco_horario = (f'<details class="caixa cadastro" open><summary><b>Horário semanal</b> '
                         f'<small>monte as aulas da semana e confira a grade</small></summary>'
                         f'{horario_editor_html(ctx, turma, grade, professores, disciplinas)}'
                         f'{horario_grade_html(grade)}</details>')
    else:
        bloco_horario = f'<div class="caixa"><h2>Horário semanal</h2>{horario_grade_html(grade)}</div>'

    return layout(f"Turma {turma['nome']}", ctx, f"""{_aviso_msg(msg)}
    <div class="caixa"><h2>{e(turma['nome'])}</h2><p class="sub">{e(turma['serie'] or 'Série não informada')} · {e(turma['turno'] or 'Turno não informado')} · {len(alunos)} aluno(s) · ano {turma['ano']}</p>
    <p style="display:flex;gap:10px;flex-wrap:wrap;margin-top:12px">
      <a class="btn" href="{p}/diario?turma_id={tid}">Lançar faltas e aulas</a>
      <a class="btn btn-sec" href="{p}/notas?turma_id={tid}">Lançar notas</a>
      <a class="btn btn-sec" href="{p}/boletim?turma_id={tid}">Boletim da turma</a>
      <a class="btn btn-sec" href="{p}/planejamento?turma_id={tid}">Planos de aula</a></p></div>
    {editar}
    {bloco_horario}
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


MESES_CURTOS = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
DIAS_LONGOS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]


def meta_diario(slots, ano_cfg, eventos=None):
    """Meta de aulas por disciplina e mes: aulas previstas no horario em cada dia letivo do ano."""
    ano, inicio, fim, res_cal = calendario_letivo(ano_cfg, eventos)
    eh_letivo = res_cal["eh_letivo"]
    por_dia = {}
    for s_ in slots:
        por_dia.setdefault(s_["dia"], []).append((s_["disciplina"], s_["n"]))
    meta, dias = {}, 0
    d = inicio
    from datetime import timedelta as _td
    while d <= fim:
        if eh_letivo(d):
            dias += 1
            for disc, n in por_dia.get(d.weekday() + 1, []):
                meta.setdefault(disc, [0] * 13)[d.month] += n
        d += _td(days=1)
    return {"meta": meta, "dias_letivos": dias, "ano": ano}


def _mes_atual_do_ano(ano):
    hoje = _date.today()
    if ano > hoje.year:
        return 0
    if ano < hoje.year:
        return 12
    return hoje.month


def _celula_meta(meta_n, real_n, mes, mes_atual):
    if mes > mes_atual:
        if meta_n:
            return f'<span class="mc mc-prev" title="agendadas (data futura, ainda não contam)">+{meta_n}</span>'
        return '<span class="mc mc-vazio">–</span>'
    if not meta_n:
        return f'<span class="mc mc-ok">{real_n}</span>' if real_n else '<span class="mc mc-vazio">–</span>'
    if real_n >= meta_n:
        cls = "mc-ok"
    elif real_n > 0 and real_n >= meta_n / 2:
        cls = "mc-parc"
    elif real_n > 0:
        cls = "mc-baixo"
    else:
        cls = "mc-sem"
    return f'<span class="mc {cls}">{real_n}</span>'


def _quadro_meta(disciplinas, meta_info, aulas):
    """Tabela Meta de Aulas por Disciplina (mes a mes), progresso geral e total."""
    ano = meta_info["ano"]
    mes_atual = _mes_atual_do_ano(ano)
    real = {}
    for a in aulas:
        try:
            mes = int(a["data"][5:7])
        except (TypeError, ValueError):
            continue
        real.setdefault(a["disciplina"], [0] * 13)[mes] += a["quantidade"]
    cab = "".join(f"<th>{m}</th>" for m in MESES_CURTOS)
    linhas, tot_real, tot_meta = "", 0, 0
    for disc in disciplinas:
        m_meta = meta_info["meta"].get(disc, [0] * 13)
        m_real = real.get(disc, [0] * 13)
        celulas = "".join(f"<td>{_celula_meta(m_meta[m], m_real[m], m, mes_atual)}</td>" for m in range(1, 13))
        t_meta = sum(m_meta[m] for m in range(1, 13 if mes_atual == 12 else mes_atual + 1))
        t_real = sum(m_real)
        tot_real += t_real
        tot_meta += sum(m_meta)
        cls = "mc-ok" if t_meta and t_real >= t_meta else "mc-parc"
        linhas += (f'<tr><td class="disc-nome">{e(disc)}</td>{celulas}'
                   f'<td class="mc-total"><b class="{cls}">{t_real}</b>/{sum(m_meta)}</td></tr>')
    pct = min(100, round(100 * tot_real / tot_meta)) if tot_meta else 0
    tabela = (f'<div class="meta-scroll"><table class="meta-tab"><tr><th>Disciplina</th>{cab}<th>Total</th></tr>'
              f'{linhas}</table></div>') if disciplinas else ""
    legenda = ('<div class="meta-legenda"><span><i class="mc-ok"></i>≥ meta</span>'
               '<span><i class="mc-parc"></i>parcial</span>'
               '<span><i class="mc-prev"></i>agendadas (futuro)</span>'
               '<span><i class="mc-baixo"></i>baixo</span>'
               '<span><i class="mc-sem"></i>sem registro</span></div>')
    return tabela, legenda, pct


def _freq_modal(alunos, lanc_data):
    if not alunos:
        return '<p class="sub">Nenhum aluno cadastrado nesta turma.</p>'
    linhas = ""
    for i, a in enumerate(alunos, 1):
        l = lanc_data.get(a["id"]) if lanc_data else None
        if l is None:
            st = '<span class="tag tag-cinza">–</span>'
        elif l["presente"]:
            st = '<span class="tag">P</span>'
        else:
            st = ('<span class="tag tag-amarela">J</span>' if l["justificada"]
                  else '<span class="tag tag-vermelha">F</span>')
        linhas += f'<tr><td class="num-col">{i}</td><td>{e(a["nome"])}</td><td class="st-col">{st}</td></tr>'
    return f'<div class="freq-scroll"><table class="freq-tab">{linhas}</table></div>'


def _modal_registro(ctx, a, alunos, lanc_data):
    try:
        d = _date.fromisoformat(a["data"])
        data_br, dia_sem = d.strftime("%d/%m/%Y"), DIAS_LONGOS[d.weekday()]
    except Exception:
        data_br, dia_sem = a["data"], ""
    return (f'<dialog class="hor-modal reg-modal" id="reg-{a["id"]}">'
            f'<div class="hor-head"><b>Registro - {e(data_br)} <span class="tag">Registrado</span></b>'
            f'<button type="button" class="hor-x" aria-label="Fechar" '
            f'onclick="this.closest(\'dialog\').close()">×</button></div>'
            f'<div class="reg-corpo">'
            f'<div class="reg-info"><div><small>Dia</small><b>{e(dia_sem)}</b></div>'
            f'<div><small>Disciplina</small><b>{e(a["disciplina"])}</b></div>'
            f'<div><small>Quantidade de aulas</small><b>{a["quantidade"]}</b></div>'
            f'<div><small>Registrado por</small><b>{e(a["professor_nome"] or "—")}</b></div></div>'
            f'<h4>Conteúdo ministrado</h4><p class="reg-texto">{e(a["conteudo"])}</p>'
            f'<h4>Observações</h4><p class="reg-texto">{e(a["observacoes"] or "Nenhuma observação.")}</p>'
            f'<h4>Frequência dos alunos</h4>{_freq_modal(alunos, lanc_data)}'
            f'</div><div class="hor-foot">{_acoes_aula(ctx, a)}'
            f'<button type="button" class="btn btn-sec" onclick="this.closest(\'dialog\').close()">Fechar</button>'
            f'</div></dialog>')


def pagina_diario(ctx, turmas_lista, turma_sel, disciplinas, disc_sel, meta_info, aulas, alunos,
                  lanc, lanc_turma, data, pag=1, msg="", faltas_acum=None, resumo=None,
                  bim_fechados=None, por_pagina=10):
    p = ctx["prefixo"]
    faltas_acum = faltas_acum or {}
    bim_fechados = bim_fechados or []
    opt_turma = "".join(f'<option value="{t["id"]}" {"selected" if turma_sel and t["id"] == turma_sel["id"] else ""}>'
                        f'{e(t["nome"])}</option>' for t in turmas_lista)
    opt_disc = '<option value="">Escolha uma disciplina</option>' + "".join(
        f'<option value="{e(d)}" {"selected" if d == disc_sel else ""}>{e(d)}</option>' for d in disciplinas)
    filtros = f"""<form method="get" action="{p}/diario" class="diario-filtros">
      <label>Turma: <select name="turma_id" onchange="this.form.requestSubmit()"><option value="">Escolha uma turma</option>{opt_turma}</select></label>
      <label>Disciplina: <select name="disciplina" onchange="this.form.requestSubmit()" {'disabled' if not turma_sel else ''}>{opt_disc}</select></label>
      <noscript><button type="submit" class="btn">Ver</button></noscript></form>"""
    if not turma_sel:
        vazio = ("", "Selecione uma turma", "Escolha uma turma acima para visualizar e gerenciar o diário de classe.")
    elif not disc_sel:
        vazio = ("", "Selecione uma disciplina", "Escolha uma disciplina para ver os registros do diário.")
    else:
        vazio = None
    if vazio:
        return layout("Diário de Classe", ctx, f"""{_aviso_msg(msg)}{filtros}
          <div class="caixa diario-vazio"><div class="vazio-icone">{ICONES["diario"]}</div>
          <h2>{vazio[1]}</h2><p class="sub">{vazio[2]}</p></div>""", "diario")

    ano = meta_info["ano"]
    tabela_meta, legenda, pct = _quadro_meta(disciplinas, meta_info, aulas)
    bim_txt = ", ".join(b.split(" ")[0] for b in bim_fechados)
    aviso_bim = (f'<div class="aviso-bim">{ICONES["cadeado"]} '
                 f'{bim_txt} bimestre(s) fechado(s) pela gestão. Não é possível lançar ou alterar registros.</div>'
                 if bim_fechados else "")
    meta_card = f"""<section class="caixa meta-card">
      <div class="meta-topo"><div><h2>{ICONES["diario"]} Meta de Aulas por Disciplina</h2>
      <p class="sub">Meta calculada com base no horário da turma, sobre os dias letivos do calendário escolar de {ano}.</p></div>
      <div class="meta-badges"><span class="badge-cinza">{len(aulas)} registros no ano</span>
      <span class="badge-verde">Calendário {ano}: {meta_info["dias_letivos"]} dias letivos</span></div></div>
      <div class="barra-geral"><span style="width:{pct}%"></span></div>
      <p class="sub" style="margin:6px 0 10px">Progresso geral: {pct}%</p>
      {tabela_meta or '<p class="sub">Cadastre o horário da turma para calcular a meta.</p>'}
      {legenda}</section>"""

    registros = [a for a in aulas if a["disciplina"] == disc_sel]
    total_pag = max(1, -(-len(registros) // por_pagina))
    pag = min(max(1, pag), total_pag)
    pagina_regs = registros[(pag - 1) * por_pagina: pag * por_pagina]
    modais, linhas = "", ""
    for a in pagina_regs:
        try:
            d = _date.fromisoformat(a["data"])
            dia_sem, bim, data_br = DIAS_LONGOS[d.weekday()], f"{(d.month - 1) // 3 + 1}º Bim.", d.strftime("%d/%m/%Y")
        except Exception:
            dia_sem, bim, data_br = "", "", a["data"]
        resumo_txt = a["conteudo"] if len(a["conteudo"]) <= 90 else a["conteudo"][:87] + "..."
        linhas += (f'<tr><td><b>{e(data_br)}</b></td><td>{e(dia_sem)}</td><td><span class="bim-pill">{e(bim)}</span></td>'
                   f'<td>{a["quantidade"]}</td><td class="cont-col">{e(resumo_txt)}</td>'
                   f'<td><span class="tag">Registrado</span></td>'
                   f'<td><button type="button" class="olho" aria-label="Ver registro" '
                   f'onclick="document.getElementById(\'reg-{a["id"]}\').showModal()">{ICONES["olho"]}</button></td></tr>')
        modais += _modal_registro(ctx, a, alunos, lanc_turma.get(a["data"], {}))
    if not registros:
        corpo = '<tr><td colspan="7" class="vazio-td">Nenhum registro nesta disciplina ainda. Use “+ Registrar aula”.</td></tr>'
    else:
        corpo = linhas
    links = ""
    if total_pag > 1:
        base = f"{p}/diario?turma_id={turma_sel['id']}&disciplina={urllib.parse.quote(disc_sel)}&data={e(data)}"
        links = "".join(f'<a class="pg{" pg-atual" if n == pag else ""}" href="{base}&pag={n}">{n}</a>'
                        for n in range(1, total_pag + 1))
    paginacao = (f'<div class="paginacao"><span>Mostrando {(pag - 1) * por_pagina + 1 if registros else 0} a '
                 f'{min(pag * por_pagina, len(registros))} de {len(registros)} registros</span>'
                 f'<div>{links}</div></div>') if registros else ""
    tabela = (f'<div class="reg-scroll"><table class="reg-tab"><tr><th>Data</th><th>Dia</th><th>Bimestre</th>'
              f'<th>Aulas</th><th>Conteúdo</th><th>Status</th><th></th></tr>{corpo}</table></div>')
    nova_aula = ""
    if turma_sel:
        nova_aula = f"""<dialog class="hor-modal" id="nova-aula"><div class="hor-head"><b>Registrar aula</b>
          <button type="button" class="hor-x" aria-label="Fechar" onclick="this.closest('dialog').close()">×</button></div>
          <form method="post" action="{p}/diario/aula" class="reg-form">
          <input type="hidden" name="csrf" value="{e(ctx['csrf'])}"><input type="hidden" name="turma_id" value="{turma_sel['id']}">
          <div class="form-grid">
            <div><label>Data da aula</label><input type="date" name="data" value="{e(data)}"></div>
            <div><label>Disciplina</label><select name="disciplina">{''.join(f'<option value="{e(d)}" {"selected" if d == disc_sel else ""}>{e(d)}</option>' for d in disciplinas)}</select></div>
            <div><label>Quantidade de aulas</label><input type="number" name="quantidade" value="1" min="1" max="10"></div>
            <div class="form-cheio"><label>Conteúdo ministrado *</label><input name="conteudo" required placeholder="Ex.: Contagem de coleções até 30"></div>
            <div class="form-cheio"><label>Observações</label><input name="observacoes" placeholder="Opcional"></div>
          </div>
          <div class="hor-foot"><button type="button" class="btn btn-sec" onclick="this.closest('dialog').close()">Cancelar</button>
          <button type="submit" class="btn">Registrar aula</button></div></form></dialog>"""
    registros_card = f"""<section class="caixa">
      <div class="reg-topo"><div><h2>{ICONES["diario"]} Registros Diários</h2>
      <p class="sub">{e(turma_sel['nome'])} • {e(turma_sel['serie'] or '')} • {e(turma_sel['turno'] or '')} • {e(disc_sel)}</p></div>
      <button type="button" class="btn" onclick="document.getElementById('nova-aula').showModal()">+ Registrar aula</button></div>
      {aviso_bim}{tabela}{paginacao}</section>"""

    # chamada do dia (mantem o lancamento de presenca, faltas e notas rapidas)
    presentes = faltas = justif = 0
    linhas_ch = ""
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
        linhas_ch += (f'<tr><td>{e(a["nome"])}</td><td>{e(a["matricula"])}</td>'
                      f'<td><input type="checkbox" name="presente_{a["id"]}" {marcado} style="width:auto"></td>'
                      f'<td><input type="checkbox" name="justificada_{a["id"]}" {just} style="width:auto" '
                      f'title="Falta justificada (continua contando no %)"></td>'
                      f'<td><input name="nota_{a["id"]}" value="{e(nota)}" inputmode="decimal" placeholder="—" style="width:90px"></td>'
                      f'<td>{faltas_acum.get(a["id"], 0)}</td></tr>')
    chamada = f"""<details class="caixa chamada"><summary><b>Chamada do dia</b>
      <small>presença, faltas justificadas e nota rápida de {e(data)}</small></summary>
      <form method="get" action="{p}/diario" class="diario-filtros" style="margin-top:12px">
        <input type="hidden" name="turma_id" value="{turma_sel['id']}"><input type="hidden" name="disciplina" value="{e(disc_sel)}">
        <label>Data: <input type="date" name="data" value="{e(data)}" onchange="this.form.requestSubmit()"></label></form>
      <p class="sub">Neste dia: <b>{presentes}</b> presente(s) · <b>{faltas}</b> falta(s) ({justif} justificada(s)).
      Desmarque “Presente” só para quem faltou. A nota rápida é um registro do dia; as notas oficiais ficam em Notas.</p>
      <form method="post" action="{p}/diario/salvar">
      <input type="hidden" name="csrf" value="{e(ctx['csrf'])}"><input type="hidden" name="turma_id" value="{turma_sel['id']}">
      <input type="hidden" name="data" value="{e(data)}">
      <div class="reg-scroll"><table><tr><th>Aluno</th><th>Matrícula</th><th>Presente</th><th>Falta justif.</th><th>Nota rápida</th><th>Faltas acum.</th></tr>
      {linhas_ch or '<tr><td colspan="6" class="vazio-td">Nenhum aluno cadastrado nesta turma.</td></tr>'}</table></div>
      <p style="margin-top:14px"><button type="submit">Salvar chamada</button></p></form></details>"""

    resumo_html = ""
    if resumo:
        itens = "".join(
            f"<li><a href=\"{p}/boletim/aluno/{r['aluno']['id']}\">{e(r['aluno']['nome'])}</a> — {r['faltas']} falta(s), "
            f"{fmt(r['frequencia'])}% de frequência {tag_situacao(r['situacao'])}</li>" for r in resumo)
        resumo_html = (f"<details class='caixa'><summary><b>Faltas acumuladas na turma</b> "
                       f"<small>quem mais faltou no período (mínimo 75% de presença)</small></summary>"
                       f"<ul style='margin:12px 0 0 20px;line-height:2'>{itens}</ul></details>")

    conteudo = f"""{_aviso_msg(msg)}{filtros}{meta_card}{registros_card}{chamada}{resumo_html}{nova_aula}{modais}"""
    return layout("Diário de Classe", ctx, conteudo, "diario")


def _nl(txt):
    return e(txt).replace("\n", "<br>")


def tag_status_plano(s):
    cor = {"Validado": "tag", "Pendente": "tag tag-amarela", "Devolvido": "tag tag-vermelha",
           "Rascunho": "tag tag-cinza"}.get(s, "tag tag-cinza")
    return f'<span class="{cor}">{e(s or "Rascunho")}</span>'


COMPETENCIAS_BNCC = [
    "Conhecimento", "Pensamento Científico, Crítico e Criativo", "Repertório Cultural", "Comunicação",
    "Cultura Digital", "Trabalho e Projeto de Vida", "Argumentação", "Autoconhecimento e Autocuidado",
    "Empatia e Cooperação", "Responsabilidade e Cidadania",
]
TIPOS_PERIODO = ["Bimestral"]
EXTENSOES_ANEXO = (".pdf", ".doc", ".docx", ".odt", ".png", ".jpg", ".jpeg")
PILL_STATUS = {"Validado": ("pill-aprovado", "Aprovado"), "Pendente": ("pill-pendente", "Pendente"),
               "Devolvido": ("pill-revisao", "Em revisão"), "Rascunho": ("pill-rascunho", "Rascunho")}


def _pill_tipo(tipo):
    return f'<span class="pill pill-tipo">{e(tipo or "Prova")}</span>'


def _media_pond(notas_por_av, avaliacoes, aluno_id):
    soma = peso = 0.0
    for av in avaliacoes:
        n = notas_por_av.get(av["id"], {}).get(aluno_id)
        if n is not None:
            p_ = float(av["peso"] or 1)
            soma += n * p_
            peso += p_
    return round(soma / peso, 1) if peso else None


def pagina_notas(ctx, turmas_lista, turma_sel, disciplinas, disc_sel, bim_sel, bimestres, fechados,
                 alunos, avaliacoes, notas_por_av, final_linhas=None, msg=""):
    p = ctx["prefixo"]
    csrf = e(ctx["csrf"])
    eh_final = bim_sel == "Resultado Final"
    op_turma = "".join(f'<option value="{t["id"]}" {"selected" if turma_sel and t["id"] == turma_sel["id"] else ""}>{e(t["nome"])}</option>'
                       for t in turmas_lista)
    op_disc = "".join(f'<option {"selected" if d == disc_sel else ""}>{e(d)}</option>' for d in disciplinas)
    op_bim = "".join(f'<option {"selected" if b == bim_sel else ""}>{e(b)}</option>' for b in bimestres + ["Resultado Final"])
    filtros = f"""<form method="get" action="{p}/notas" class="diario-filtros">
      <label>Turma: <select name="turma_id" onchange="this.form.requestSubmit()">{op_turma}</select></label>
      <label>Disciplina: <select name="disciplina" onchange="this.form.requestSubmit()">{op_disc}</select></label>
      <label>Bimestre: <select name="bimestre" onchange="this.form.requestSubmit()">{op_bim}</select></label>
      <noscript><button type="submit" class="btn">Ver</button></noscript></form>"""
    if not turma_sel:
        return layout("Avaliações", ctx, f"""{_aviso_msg(msg)}{filtros}
          <div class="caixa diario-vazio"><div class="vazio-icone">{ICONES["avaliacoes"]}</div>
          <h2>Selecione uma turma</h2><p class="sub">Escolha uma turma acima para gerenciar as avaliações e notas.</p></div>""", "notas")

    fechado = bim_sel in fechados and not eh_final
    banner = (f'<div class="aviso-bim aviso-bim-erro">{ICONES["cadeado"]} <div><b>Bimestre fechado pela gestão</b><br>'
              f'O {e(bim_sel.split(" ")[0])} bimestre está fechado. Os registros deste período ficam somente leitura. '
              f'Procure a gestão da escola para reabrir.</div></div>') if fechado else ""

    # indicadores da visao atual
    if eh_final and final_linhas is not None:
        medias = [l["mf"] for l in final_linhas if l["mf"] is not None]
        aprovados = sum(1 for l in final_linhas if l["situacao"] == "Aprovado")
        reprovados = sum(1 for l in final_linhas if l["situacao"].startswith("Reprovado"))
        total_alunos = len(final_linhas)
    else:
        medias_bim = [_media_pond(notas_por_av, avaliacoes, a["id"]) for a in alunos]
        medias = [m for m in medias_bim if m is not None]
        aprovados = sum(1 for m in medias if m >= MEDIA_APROVACAO)
        reprovados = sum(1 for m in medias if m < MEDIA_APROVACAO)
        total_alunos = len(alunos)
    media_turma = fmt(round(sum(medias) / len(medias), 1)) if medias else "—"
    cards = (_kpi_nota("usuarios", total_alunos, "Total de alunos")
             + _kpi_nota("sol", aprovados, "Aprovados", "ok")
             + _kpi_nota("avaliacoes", reprovados, "Reprovados", "erro")
             + _kpi_nota("diario", media_turma, "Média da turma"))

    if eh_final:
        corpo = _bloco_resultado_final(ctx, turma_sel, disc_sel, final_linhas or [], csrf)
        modais = ""
    else:
        corpo, modais = _bloco_bimestre(ctx, turma_sel, disc_sel, bim_sel, alunos, avaliacoes, notas_por_av,
                                        fechado, csrf, disciplinas, bimestres, turmas_lista)
    conteudo = f"""{_aviso_msg(msg)}{filtros}{banner}
    <div class="kpis4 kpis-notas">{cards}</div>
    {corpo}{modais}"""
    return layout("Avaliações", ctx, conteudo, "notas")


def _kpi_nota(icone, valor, rotulo, tom=""):
    return (f'<div class="kpi4 kpi-nota {("kpi-" + tom) if tom else ""}"><div><small>{rotulo}</small>'
            f'<b>{valor}</b></div><span class="kpi4-icone">{ICONES[icone]}</span></div>')


def _bloco_bimestre(ctx, turma, disc, bim, alunos, avaliacoes, notas_por_av, fechado, csrf, disciplinas,
                    bimestres, turmas_lista):
    p = ctx["prefixo"]
    modais = ""
    linhas = ""
    for av in avaliacoes:
        try:
            data_br = _date.fromisoformat(av["data"]).strftime("%d/%m/%Y") if av["data"] else "—"
        except (TypeError, ValueError):
            data_br = av["data"] or "—"
        linhas += (f'<tr><td>{_pill_tipo(av["tipo"])}</td><td><b>{e(av["titulo"])}</b></td><td>{data_br}</td>'
                   f'<td>10</td><td>{fmt(float(av["peso"] or 1))}</td>'
                   f'<td><button type="button" class="olho" aria-label="Ver avaliação" '
                   f'onclick="document.getElementById(\'av-{av["id"]}\').showModal()">{ICONES["olho"]}</button></td></tr>')
        linhas_notas = ""
        for i, al in enumerate(alunos, 1):
            nota = notas_por_av.get(av["id"], {}).get(al["id"])
            linhas_notas += (f'<tr><td class="num-col">{i}</td><td>{e(al["nome"])}</td>'
                             f'<td class="nota-col">{fmt(nota) if nota is not None else "—"}</td></tr>')
        modais += (f'<dialog class="hor-modal reg-modal" id="av-{av["id"]}"><div class="hor-head"><b>{e(av["titulo"])} {_pill_tipo(av["tipo"])}</b>'
                   f'<button type="button" class="hor-x" aria-label="Fechar" onclick="this.closest(\'dialog\').close()">×</button></div>'
                   f'<div class="reg-corpo"><div class="reg-info"><div><small>Data</small><b>{data_br}</b></div>'
                   f'<div><small>Bimestre</small><b>{e(av["bimestre"])}</b></div><div><small>Nota máxima</small><b>10</b></div>'
                   f'<div><small>Peso</small><b>{fmt(float(av["peso"] or 1))}</b></div></div>'
                   f'<h4>Notas dos alunos</h4><div class="freq-scroll"><table class="freq-tab">{linhas_notas}</table></div></div>'
                   f'<div class="hor-foot"><button type="button" class="btn btn-sec" onclick="this.closest(\'dialog\').close()">Fechar</button></div></dialog>')
    tabela_av = (f'<div class="reg-scroll"><table class="reg-tab"><tr><th>Tipo</th><th>Título</th><th>Data</th>'
                 f'<th>Nota máx.</th><th>Peso</th><th></th></tr>{linhas}</table></div>'
                 if avaliacoes else '<p class="vazio-td">Nenhuma avaliação neste bimestre ainda.</p>')
    op_turma = "".join(f'<option value="{t["id"]}" {"selected" if t["id"] == turma["id"] else ""}>{e(t["nome"])}</option>'
                       for t in turmas_lista)
    op_disc = "".join(f'<option {"selected" if d == disc else ""}>{e(d)}</option>' for d in disciplinas)
    op_bim = "".join(f'<option {"selected" if b == bim else ""}>{e(b)}</option>' for b in bimestres)
    op_tipo = "".join(f"<option>{t}</option>" for t in ["Prova", "Trabalho", "Atividade", "Exercício", "Simulado"])
    nova = ""
    if not fechado:
        nova = (f'<button type="button" class="btn btn-novo" onclick="document.getElementById(\'nova-av\').showModal()">+ Nova avaliação</button>'
                f'<dialog class="hor-modal" id="nova-av"><div class="hor-head"><b>Nova avaliação</b>'
                f'<button type="button" class="hor-x" aria-label="Fechar" onclick="this.closest(\'dialog\').close()">×</button></div>'
                f'<form method="post" action="{p}/notas/criar" class="reg-form"><input type="hidden" name="csrf" value="{csrf}">'
                f'<div class="form-grid"><div><label>Turma</label><select name="turma_id">{op_turma}</select></div>'
                f'<div><label>Disciplina</label><select name="disciplina">{op_disc}</select></div>'
                f'<div><label>Tipo</label><select name="tipo">{op_tipo}</select></div>'
                f'<div><label>Bimestre</label><select name="bimestre">{op_bim}</select></div>'
                f'<div class="form-cheio"><label>Título da avaliação *</label><input name="titulo" required placeholder="Ex.: Prova de Matemática — Unidade I"></div>'
                f'<div><label>Data</label><input type="date" name="data"></div>'
                f'<div><label>Peso</label><input name="peso" value="1" inputmode="decimal"></div></div>'
                f'<div class="hor-foot"><button type="button" class="btn btn-sec" onclick="this.closest(\'dialog\').close()">Cancelar</button>'
                f'<button type="submit" class="btn">Criar avaliação</button></div></form></dialog>')
    # resumo: uma coluna por avaliacao, com campo para lancar/corrigir
    cab = "".join(f'<th>{e(av["titulo"])}<small>Peso {fmt(float(av["peso"] or 1))}</small></th>' for av in avaliacoes)
    linhas_res = ""
    for i, al in enumerate(alunos, 1):
        celulas = ""
        for av in avaliacoes:
            v = notas_por_av.get(av["id"], {}).get(al["id"])
            if fechado:
                celulas += f'<td class="nota-col">{fmt(v) if v is not None else "—"}</td>'
            else:
                celulas += (f'<td><input class="nota-input" name="nota_{av["id"]}_{al["id"]}" '
                            f'value="{fmt(v) if v is not None else ""}" inputmode="decimal" placeholder="0–10"></td>')
        media = _media_pond(notas_por_av, avaliacoes, al["id"])
        linhas_res += (f'<tr><td class="num-col">{i}</td><td class="disc-nome">{e(al["nome"])}</td>{celulas}'
                       f'<td class="media-col"><b>{fmt(media) if media is not None else "—"}</b></td></tr>')
    if avaliacoes and alunos:
        tabela_res = (f'<div class="reg-scroll"><table class="reg-tab resumo-tab"><tr><th>Nº</th><th>Aluno</th>{cab}'
                      f'<th>Média</th></tr>{linhas_res}</table></div>')
    else:
        tabela_res = '<p class="vazio-td">Crie uma avaliação para lançar as notas dos alunos.</p>'
    botao_salvar = "" if (fechado or not avaliacoes or not alunos) else '<button type="submit" class="btn">Salvar notas</button>'
    form_res = (f'<form method="post" action="{p}/notas/salvar_grade">'
                f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="turma_id" value="{turma["id"]}">'
                f'<input type="hidden" name="bimestre" value="{e(bim)}"><input type="hidden" name="disciplina" value="{e(disc)}">'
                f'{tabela_res}<div class="acoes-res">{botao_salvar}</div></form>')
    corpo = f"""<section class="caixa"><div class="reg-topo"><div><h2>{ICONES["avaliacoes"]} Avaliações — {e(bim)}</h2>
      <p class="sub">{e(turma["nome"])} • {e(turma["serie"] or "")} • {e(turma["turno"] or "")} • {e(disc)}</p></div>{nova}</div>
      {tabela_av}</section>
    <section class="caixa"><div class="reg-topo"><div><h2>Resumo de Notas — {e(bim)}</h2>
      <p class="sub">Notas de 0 a 10. A média do bimestre pondera cada avaliação pelo seu peso.</p></div></div>
      {form_res}</section>"""
    return corpo, modais


def _bloco_resultado_final(ctx, turma, disc, linhas, csrf):
    p = ctx["prefixo"]
    cab_bim = "".join(f"<th>{b.split(' ')[0]}B</th>" for b in BIMESTRES_LISTA)
    corpo_linhas = ""
    for i, l in enumerate(linhas, 1):
        bims = "".join(f"<td>{fmt(v) if v is not None else '—'}</td>" for v in l["bimestres"])
        rf_val = fmt(l["rf"]) if l["rf"] is not None else ""
        classe = "sit-ok" if l["situacao"] == "Aprovado" else ("sit-erro" if l["situacao"].startswith("Reprovado") else "sit-aviso")
        corpo_linhas += (f'<tr><td class="num-col">{i}</td><td class="disc-nome">{e(l["aluno"]["nome"])}</td>{bims}'
                         f'<td><b>{fmt(l["ma"]) if l["ma"] is not None else "—"}</b></td>'
                         f'<td>{fmt(l["freq"]) + "%" if l["freq"] is not None else "—"}</td>'
                         f'<td><input class="nota-input" name="rf_{l["aluno"]["id"]}" value="{rf_val}" inputmode="decimal" placeholder="—"></td>'
                         f'<td><b>{fmt(l["mf"]) if l["mf"] is not None else "—"}</b></td>'
                         f'<td><span class="pill {classe}">{e(l["situacao"])}</span></td></tr>')
    tabela = (f'<div class="reg-scroll"><table class="reg-tab resumo-tab"><tr><th>Nº</th><th>Aluno</th>{cab_bim}'
              f'<th>MA</th><th>Freq.</th><th>RF</th><th>MF</th><th>Situação</th></tr>{corpo_linhas}</table></div>'
              if linhas else '<p class="vazio-td">Nenhum aluno cadastrado nesta turma.</p>')
    return f"""<section class="caixa"><div class="reg-topo"><div class="rf-cab"><img class="logo-img" src="/assets/logo-escola.png" alt="Logo da escola"><div>
      <h2>{ICONES["avaliacoes"]} Resultado Final — {e(turma["nome"])}</h2>
      <p class="sub">{e(turma["nome"])} • {e(turma["serie"] or "")} • {e(turma["turno"] or "")} • {e(disc)} • {config.ANO_LETIVO}</p></div></div>
      <div class="rf-botoes"><a class="btn btn-sec" href="{p}/notas/imprimir?turma_id={turma["id"]}&disciplina={urllib.parse.quote(disc)}" target="_blank">Imprimir</a></div></div>
      <form method="post" action="{p}/notas/salvar_rf"><input type="hidden" name="csrf" value="{csrf}">
      <input type="hidden" name="turma_id" value="{turma["id"]}"><input type="hidden" name="disciplina" value="{e(disc)}">
      {tabela}
      <div class="acoes-res"><button type="submit" class="btn">Salvar recuperação final</button></div></form>
      <p class="sub legenda-rf"><b>MA</b> = média anual (média dos bimestres) · <b>RF</b> = recuperação final · <b>MF</b> = média final (quando há RF, MF = média entre MA e RF) ·
      Frequência mínima {fmt(config_freq_min())}% · Média mínima para aprovação {fmt(MEDIA_APROVACAO_CFG())}.</p></section>"""


def config_freq_min():
    return FREQUENCIA_MINIMA_CFG


def MEDIA_APROVACAO_CFG():
    return config.MEDIA_MINIMA


def pagina_resultado_impressao(turma, disciplina, linhas, ano):
    """Versao para impressao do resultado final (sem menu)."""
    cab_bim = "".join(f"<th>{b.split(' ')[0]}B</th>" for b in BIMESTRES_LISTA)
    corpo = ""
    for i, l in enumerate(linhas, 1):
        bims = "".join(f"<td>{fmt(v) if v is not None else '—'}</td>" for v in l["bimestres"])
        corpo += (f"<tr><td>{i}</td><td class='al'>{e(l['aluno']['nome'])}</td>{bims}"
                  f"<td>{fmt(l['ma']) if l['ma'] is not None else '—'}</td>"
                  f"<td>{fmt(l['freq']) + '%' if l['freq'] is not None else '—'}</td>"
                  f"<td>{fmt(l['rf']) if l['rf'] is not None else '—'}</td>"
                  f"<td><b>{fmt(l['mf']) if l['mf'] is not None else '—'}</b></td>"
                  f"<td>{e(l['situacao'])}</td></tr>")
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Resultado Final — {e(turma['nome'])}</title>
<style>
body{{font-family:Arial,Helvetica,sans-serif;color:#111;margin:24px;font-size:12px}}
.topo{{display:flex;align-items:center;gap:16px;border:1px solid #ccc;padding:10px 14px}}
.logo-box{{width:90px;height:50px;border:1px dashed #999;display:flex;align-items:center;justify-content:center;color:#777;font-size:11px}}
.cab{{text-align:center;flex:1}} .cab small{{display:block;color:#444}}
h1{{font-size:17px;text-align:center;margin:18px 0 2px}} .sub{{text-align:center;color:#555;margin:0 0 12px}}
table{{width:100%;border-collapse:collapse}} th,td{{border:1px solid #bbb;padding:5px 6px;text-align:center}}
th{{background:#f3f4f6}} td.al{{text-align:left}}
.leg{{margin-top:12px;font-size:11px;color:#333;line-height:1.6}}
.acoes{{margin-bottom:12px}} @media print{{.acoes{{display:none}} body{{margin:8mm}}}}
</style></head><body>
<div class="acoes"><button onclick="window.print()">Imprimir</button></div>
<div class="topo"><img class="logo-img" src="/assets/logo-escola.png" alt="Logo da escola"><div class="cab">
<small>PREFEITURA MUNICIPAL DE {e(config.MUNICIPIO.split('/')[0].upper())}</small>
<b>{e(config.NOME_ESCOLA.upper())}</b><small>Secretaria Municipal de Educação</small></div><div style="width:90px"></div></div>
<h1>Resultado Final — {e(turma['nome'])} — {e(turma['serie'] or '')} — {e(disciplina)}</h1>
<p class="sub">Turno: {e(turma['turno'] or '—')} • Ano Letivo: {ano}</p>
<table><tr><th>Nº</th><th>Aluno</th>{cab_bim}<th>MA</th><th>Freq.</th><th>RF</th><th>MF</th><th>Situação</th></tr>{corpo}</table>
<div class="leg"><b>Legenda:</b> MA = Média Anual · RF = Recuperação Final · MF = Média Final · Freq. = Frequência (%)<br>
Frequência mínima: {fmt(FREQUENCIA_MINIMA_CFG)}% (LDB — Lei nº 9.394/1996, Art. 24, VI)<br>
Média mínima para aprovação: {fmt(config.MEDIA_MINIMA)}</div>
</body></html>"""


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
    <div class="caixa"><h2>Boletim da turma</h2><p class="sub">Médias por disciplina, faltas e situação (regra de referência, ajustável em db.py: média ≥ 6,0 aprovado · 4,0–5,9 recuperação · frequência &lt; 75% = risco por faltas). Clique no aluno para o detalhe.</p>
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
    <p style="margin-bottom:14px"><a href="{p}/boletim?turma_id={detalhe['turma']['id'] if detalhe['turma'] else ''}">Voltar ao boletim da turma</a></p>
    <div class="caixa"><h2>{e(aluno['nome'])}</h2><p class="sub">{e(detalhe['turma']['nome'] if detalhe['turma'] else '')} · matrícula {e(aluno['matricula'])} · {e(ctx['escola']['nome'])}</p>
    <div class="grid3" style="margin-top:6px">
      <div class="card-stat"><small>Média geral</small><div class="num">{fmt(r['media'])}</div><span>{r['num_notas']} nota(s) lançada(s)</span></div>
      <div class="card-stat"><small>Frequência</small><div class="num">{fmt(r['frequencia'])}%</div><span>{r['faltas']} falta(s) em {r['registros']} dia(s)</span></div>
      <div class="card-stat"><small>Situação</small><div class="num" style="font-size:18px;padding-top:8px">{tag_situacao(r['situacao'])}</div><span>{r['justificadas']} falta(s) justificada(s)</span></div>
    </div>
    <p style="font-size:13px;color:#6b7280">Médias por disciplina: {" · ".join(f"{d}: {fmt(v)}" for d, v in sorted(r['por_disciplina'].items())) or "—"}</p></div>
    <div class="grid2">
      <div class="caixa"><h2>Notas lançadas</h2><table style="margin-top:10px"><tr><th>Avaliação</th><th>Disciplina</th><th>Bimestre</th><th>Data</th><th>Nota</th></tr>{notas}</table></div>
      <div class="caixa"><h2>Faltas registradas</h2><table style="margin-top:10px"><tr><th>Data</th><th>Tipo</th></tr>{faltas}</table></div>
    </div>"""
    return layout("Boletim do aluno", ctx, conteudo, "boletim")


def _valor_plano(plano, campo, padrao=""):
    if plano is None:
        return padrao
    try:
        return plano[campo] or padrao
    except (KeyError, IndexError):
        return padrao


def _campos_plano(ctx, turmas_lista, disciplinas, plano=None):
    """Campos do formulario de plano (mesmos do modal 'Novo Plano de Aula')."""
    v = lambda c, padrao="": _valor_plano(plano, c, padrao)  # noqa: E731
    ano = ctx.get("ano", config.ANO_LETIVO)
    op_turma = '<option value="">Selecionar turma</option>' + "".join(
        f'<option value="{t["id"]}" {"selected" if plano is not None and t["id"] == plano["turma_id"] else ""}>'
        f'{e(t["nome"])}</option>' for t in turmas_lista)
    atual_disc = v("disciplina")
    op_disc = '<option value="">Selecionar disciplina</option>' + "".join(
        f'<option {"selected" if d == atual_disc else ""}>{e(d)}</option>' for d in disciplinas)
    op_tipo = "".join(f'<option {"selected" if v("tipo_periodo", "Bimestral") == t else ""}>{t}</option>'
                      for t in TIPOS_PERIODO)
    op_per = "".join(f'<option {"selected" if v("periodo", "1º Bimestre") == b else ""}>{b}</option>'
                     for b in db.BIMESTRES)
    marcadas = set(x.strip() for x in v("competencias").split(",") if x.strip())
    comps = "".join(
        f'<label class="comp-item"><input type="checkbox" name="competencias" value="{n}" '
        f'{"checked" if str(n) in marcadas else ""}><span><b>{n}.</b> {e(nome)}</span></label>'
        for n, nome in enumerate(COMPETENCIAS_BNCC, 1))
    anexo_atual = ""
    if plano is not None and _valor_plano(plano, "arquivo_nome"):
        anexo_atual = (f'<small class="anexo-atual">Arquivo atual: <a href="{ctx["prefixo"]}/planejamento/anexo/{plano["id"]}">'
                       f'{e(_valor_plano(plano, "arquivo_nome"))}</a> (envie outro para substituir)</small>')
    area = lambda campo, rotulo, ph="": (  # noqa: E731
        f'<div class="form-cheio"><label>{rotulo}</label><textarea name="{campo}" rows="3" '
        f'placeholder="{e(ph)}">{e(v(campo))}</textarea></div>')
    return f"""
    <div class="plano-secao"><h4>Dados básicos</h4><div class="form-grid">
      <div><label>Ano letivo</label><input value="{ano}" disabled></div>
      <div><label>Turma *</label><select name="turma_id" required>{op_turma}</select></div>
      <div><label>Nível de ensino</label><input name="nivel_ensino_info" value="{NIVEL_ENSINO_PADRAO}" disabled></div>
      <div><label>Componente curricular *</label><select name="disciplina" required>{op_disc}</select></div>
      <div><label>Tipo de período</label><select name="tipo_periodo">{op_tipo}</select></div>
      <div><label>Período</label><select name="periodo">{op_per}</select></div>
    </div></div>
    <div class="plano-secao"><h4>Plano externo (opcional)</h4>
      <p class="sub">Envie um arquivo com o plano elaborado fora do sistema. Ao anexar um arquivo, o plano será considerado como preenchido.</p>
      <label class="upload"><span>{ICONES["sol"]} Selecionar arquivo</span>
        <input type="file" name="arquivo" accept="{','.join(EXTENSOES_ANEXO)}"></label>
      {anexo_atual}</div>
    <div class="plano-secao"><h4>Conteúdo pedagógico</h4><div class="form-grid">
      {area("unidade_tematica", "Unidade temática", "Descreva a unidade temática conforme a BNCC...")}
      {area("objeto_conhecimento", "Objeto de conhecimento", "Descreva os objetos de conhecimento conforme a BNCC...")}
      <div class="form-cheio"><label>Competências gerais da BNCC</label>
        <div class="comp-lista">{comps}</div></div>
      {area("metodologia", "Metodologias", "Descreva as metodologias que serão utilizadas...")}
      {area("recursos", "Recursos", "Liste os recursos necessários (materiais, tecnológicos, etc.)...")}
      {area("atividade_avaliativa", "Avaliação", "Descreva os critérios e instrumentos de avaliação...")}
      {area("referencia", "Referências", "Liste as referências bibliográficas e materiais de apoio...")}
    </div></div>"""


def _form_plano(ctx, turmas_lista, disciplinas, status_lista=None, plano=None):
    """Formulario inline (usado no detalhe do plano)."""
    oculto = f'<input type="hidden" name="plano_id" value="{plano["id"]}">' if plano is not None else ""
    return (f'<form method="post" action="{ctx["prefixo"]}/planejamento/salvar" enctype="multipart/form-data" class="plano-form">'
            f'<input type="hidden" name="csrf" value="{e(ctx["csrf"])}">{oculto}'
            f'{_campos_plano(ctx, turmas_lista, disciplinas, plano)}'
            f'<div class="plano-acoes"><button type="submit" name="status" value="Rascunho" class="btn btn-sec">Salvar rascunho</button>'
            f'<button type="submit" name="status" value="Pendente" class="btn">Salvar Planejamento</button></div></form>')


def _modal_plano(ctx, dialog_id, titulo, turmas_lista, disciplinas, plano=None):
    oculto = f'<input type="hidden" name="plano_id" value="{plano["id"]}">' if plano is not None else ""
    return (f'<dialog class="hor-modal plano-modal" id="{dialog_id}"><div class="hor-head"><b>{ICONES["diario"]} {titulo}</b>'
            f'<button type="button" class="hor-x" aria-label="Fechar" onclick="this.closest(\'dialog\').close()">×</button></div>'
            f'<form method="post" action="{ctx["prefixo"]}/planejamento/salvar" enctype="multipart/form-data" class="plano-form">'
            f'<input type="hidden" name="csrf" value="{e(ctx["csrf"])}">{oculto}'
            f'<div class="plano-corpo">{_campos_plano(ctx, turmas_lista, disciplinas, plano)}</div>'
            f'<div class="hor-foot"><button type="button" class="btn btn-sec" onclick="this.closest(\'dialog\').close()">Cancelar</button>'
            f'<span class="plano-acoes-direita"><button type="submit" name="status" value="Rascunho" class="btn btn-sec">Salvar rascunho</button>'
            f'<button type="submit" name="status" value="Pendente" class="btn">Salvar Planejamento</button></span></div></form></dialog>')


def _pill_status(status):
    cls, rotulo = PILL_STATUS.get(status, ("pill-rascunho", status or "Rascunho"))
    return f'<span class="pill {cls}">{e(rotulo)}</span>'


def bloco_inferior_planejamento(ctx, turmas_lista, disciplinas, status_lista, papel):
    p = ctx["prefixo"]
    if papel in ("coordenador", "gestor"):
        return f"""<section class="caixa" id="correcao"><h2>Correção de planos</h2>
    <p class="sub">A coordenação não cria o plano do professor: confere e corrige. Use os filtros de status para abrir a fila e clique em <b>Corrigir / validar</b>.</p>
    <p class="plano-atalhos"><a class="btn" href="{p}/planejamento?status=Pendente">Ver pendentes</a>
    <a class="btn btn-sec" href="{p}/planejamento?status=Devolvido">Ver devolvidos</a></p></section>"""
    return ""


def pagina_planejamento(ctx, turmas_lista, planos, disciplinas, status_lista, msg="", turma_sel="", status_sel="",
                        stats=None, anos=None, ano_sel="", disc_sel="", fechados=None):
    p = ctx["prefixo"]
    papel = ctx["usuario"]["papel"]
    eh_coord = papel in ("coordenador", "gestor")
    stats = stats or []
    fechados = set(fechados or [])
    anos = anos or []

    def contar(status):
        return sum(1 for x in stats if x["status"] == status)

    cards = (_kpi_plano("planejamento", "Total", len(stats), "planos no ano")
             + _kpi_plano("avaliacoes", "Pendentes", contar("Pendente"), "aguardando correção")
             + _kpi_plano("sol", "Aprovados", contar("Validado"), "validados pela coordenação")
             + _kpi_plano("comunicados", "Em revisão", contar("Devolvido"), "devolvidos ao professor"))
    op_ano = '<option value="">Ano letivo atual</option><option value="todos" {}>Todos os anos</option>'.format(
        "selected" if ano_sel == "todos" else "") + "".join(
        f'<option value="{a}" {"selected" if str(a) == str(ano_sel) else ""}>{a}</option>' for a in anos)
    op_turma = '<option value="">Todas as turmas</option>' + "".join(
        f'<option value="{t["id"]}" {"selected" if str(t["id"]) == str(turma_sel) else ""}>{e(t["nome"])}</option>'
        for t in turmas_lista)
    op_disc = '<option value="">Todas as disciplinas</option>' + "".join(
        f'<option {"selected" if d == disc_sel else ""}>{e(d)}</option>' for d in disciplinas)
    op_status = '<option value="">Todos os status</option>' + "".join(
        f'<option value="{s}" {"selected" if s == status_sel else ""}>{PILL_STATUS.get(s, ("", s))[1]}</option>'
        for s in status_lista)
    filtros = f"""<form method="get" action="{p}/planejamento" class="diario-filtros plano-filtros">
      <label><select name="ano" onchange="this.form.requestSubmit()" aria-label="Ano letivo">{op_ano}</select></label>
      <label><select name="turma_id" onchange="this.form.requestSubmit()" aria-label="Turma">{op_turma}</select></label>
      <label><select name="disciplina" onchange="this.form.requestSubmit()" aria-label="Disciplina">{op_disc}</select></label>
      <label><select name="status" onchange="this.form.requestSubmit()" aria-label="Status">{op_status}</select></label>
      <noscript><button type="submit" class="btn">Filtrar</button></noscript></form>"""

    modais, linhas = "", ""
    for pl in planos:
        travado = papel == "professor" and pl["status"] in ("Pendente", "Validado")
        bloqueado = pl["periodo"] in fechados
        lock = ('<small class="lock-txt">Bimestre fechado</small>' if bloqueado else "")
        data_st = ""
        try:
            d = _date.fromisoformat(str(pl["atualizado_em"])[:10])
            data_st = f'<small class="data-st">{d.strftime("%d/%m/%Y")}</small>'
        except (TypeError, ValueError):
            pass
        acoes = []
        if eh_coord:
            acoes.append(f'<a href="{p}/planejamento/{pl["id"]}">Corrigir / validar</a>')
        else:
            acoes.append(f'<a href="{p}/planejamento/{pl["id"]}">Ver detalhes</a>')
            if not travado:
                acoes.append(f'<button type="button" class="link-btn" onclick="document.getElementById(\'edita-{pl["id"]}\').showModal()">Editar</button>')
                modais += _modal_plano(ctx, f"edita-{pl['id']}", "Editar Plano de Aula", turmas_lista, disciplinas, pl)
            if not travado:
                acoes.append(f'<form method="post" action="{p}/planejamento/excluir" class="form-inline" '
                             f'onsubmit="return confirm(\'Excluir este plano?\')"><input type="hidden" name="csrf" value="{e(ctx["csrf"])}">'
                             f'<input type="hidden" name="plano_id" value="{pl["id"]}"><button type="submit" class="link-btn perigo">Excluir</button></form>')
        acoes_html = (f'<details class="acoes-menu"><summary aria-label="Ações">⋯</summary>'
                      f'<div class="acoes-lista">{"".join(acoes)}</div></details>')
        linhas += (f'<tr><td><b>{e(pl["turma_nome"])}</b></td><td>{e(pl["disciplina"])}</td>'
                   f'<td>{e(pl["tipo_periodo"] or "Bimestral")}</td><td>{e(pl["periodo"] or "—")}</td>'
                   f'<td>{_pill_status(pl["status"])}{lock}{data_st}</td><td class="acoes-col">{acoes_html}</td></tr>')
    tabela = (f'<div class="reg-scroll"><table class="reg-tab plano-tab"><tr><th>Turma</th><th>Disciplina</th>'
              f'<th>Tipo período</th><th>Período</th><th>Validação</th><th>Ações</th></tr>{linhas}</table></div>'
              if planos else '<p class="vazio-td">Nenhum plano encontrado com esses filtros.</p>')
    botao_novo = ""
    modal_novo = ""
    if not eh_coord and turmas_lista:
        botao_novo = ('<button type="button" class="btn btn-novo" onclick="document.getElementById(\'novo-plano\').showModal()">'
                      '+ Novo Plano de Aula</button>')
        modal_novo = _modal_plano(ctx, "novo-plano", "Novo Plano de Aula", turmas_lista, disciplinas)
    abas = ('<div class="abas"><span class="aba ativa">Planos de Aula</span>'
            '<span class="aba" title="Os planos anuais entram numa próxima etapa">Planos Anuais · em breve</span></div>')
    conteudo = f"""{_aviso_msg(msg)}
    <div class="plano-topo"><div><h2 class="plano-titulo">Planejamento Pedagógico</h2>
      <p class="sub">Gerencie seus planos de aula e planos anuais alinhados à BNCC.</p></div>{botao_novo}</div>
    {abas}
    <div class="kpis-plano">{cards}</div>
    {filtros}
    <section class="caixa">{tabela}</section>
    {bloco_inferior_planejamento(ctx, turmas_lista, disciplinas, status_lista, papel)}
    {modal_novo}{modais}"""
    return layout("Planejamento", ctx, conteudo, "planejamento")


def _kpi_plano(icone, titulo, valor, sub):
    return (f'<div class="kpi-plano"><span class="kpi-plano-icone">{ICONES[icone]}</span>'
            f'<div><b>{valor}</b><small>{titulo}</small><span>{sub}</span></div></div>')


def pagina_plano_detalhe(ctx, plano, turmas_lista, disciplinas, status_lista, msg=""):
    def bloco(rotulo, campo):
        v = _valor_plano(plano, campo)
        corpo = _nl(v) or '<span style="color:#9ca3af">não preenchido</span>'
        return f"<h3 style='margin:16px 0 4px;font-size:14px'>{rotulo}</h3><p style='line-height:1.6'>{corpo}</p>"

    papel = ctx["usuario"]["papel"]
    eh_coord = papel in ("coordenador", "gestor")
    travado = (papel == "professor" and plano["status"] in ("Pendente", "Validado"))
    op_parecer = "".join(f'<option {"selected" if plano["status"]==s else ""}>{e(s)}</option>' for s in ["Pendente", "Validado", "Devolvido"])
    parecer_txt = _valor_plano(plano, "parecer")
    bloco_parecer = ""
    if parecer_txt:
        bloco_parecer = (f"<div class='caixa' style='border-color:#9fd0ff'><h2>Devolutiva da coordenação</h2>"
                         f"<p style='line-height:1.7'>{_nl(parecer_txt)}</p>"
                         f"<p class='sub'>Status atual: {tag_status_plano(plano['status'])}</p></div>")
    anexo = ""
    if _valor_plano(plano, "arquivo_nome"):
        anexo = (f"<h3 style='margin:16px 0 4px;font-size:14px'>Plano externo anexado</h3>"
                 f"<p><a href='{ctx['prefixo']}/planejamento/anexo/{plano['id']}'>{e(_valor_plano(plano, 'arquivo_nome'))}</a></p>")
    comp_marc = [x.strip() for x in _valor_plano(plano, "competencias").split(",") if x.strip()]
    comp_txt = ", ".join(f"{n}. {COMPETENCIAS_BNCC[int(n) - 1]}" for n in comp_marc if n.isdigit() and 0 < int(n) <= 10)
    form_coord = ""
    if eh_coord:
        form_coord = f"""<section class="caixa"><h2>Correção da coordenação</h2>
        <p class="sub">Confira turma, componente e competências. Se estiver tudo certo, <b>valide</b>. Se precisar de ajuste, <b>devolva</b> com a orientação escrita.</p>
        <form method="post" action="{ctx['prefixo']}/planejamento/parecer">
          <input type="hidden" name="csrf" value="{e(ctx['csrf'])}"><input type="hidden" name="plano_id" value="{plano['id']}">
          <label>Decisão</label><select name="status">{op_parecer}</select>
          <label>Parecer / observação para o professor</label>
          <textarea name="parecer" rows="4" placeholder="Ex.: Validado. Sugestão: incluir uma dinâmica de fechamento.">{e(parecer_txt or '')}</textarea>
          <p style="margin-top:14px"><button type="submit">Salvar parecer</button></p></form></section>"""
    if travado:
        bloco_edicao = ("<section class='caixa'><h2>Plano enviado para a coordenação</h2>"
                        "<p class='sub'>Enquanto estiver <b>Pendente</b> ou <b>Validado</b>, o professor não edita o plano. "
                        "Se a coordenação <b>devolver</b>, ele volta a ficar editável aqui.</p></section>")
    elif eh_coord:
        bloco_edicao = ""
    else:
        bloco_edicao = ("<section class='caixa'><h2>Editar plano</h2>"
                        "<p class='sub'>Para enviar para correção, salve como <b>Salvar Planejamento</b> (Pendente). Em rascunho ele ainda é só seu.</p>"
                        + _form_plano(ctx, turmas_lista, disciplinas, status_lista, plano) + "</section>")
    conteudo = f"""
    {_aviso_msg(msg)}
    <p style="margin-bottom:14px"><a href="{ctx['prefixo']}/planejamento">Todos os planos</a></p>
    <section class="caixa"><h2>{e(plano['disciplina'])} — {e(plano['turma_nome'])}</h2>
    <p class="sub">{e(_valor_plano(plano, 'periodo') or 'período não informado')} · {e(_valor_plano(plano, 'tipo_periodo') or 'Bimestral')} · {e(_valor_plano(plano, 'nivel_ensino') or NIVEL_ENSINO_PADRAO)} · {tag_status_plano(plano['status'])}</p>
    {bloco("Unidade temática", "unidade_tematica")}
    {bloco("Objeto de conhecimento", "objeto_conhecimento")}
    <h3 style='margin:16px 0 4px;font-size:14px'>Competências gerais da BNCC</h3>
    <p style='line-height:1.6'>{e(comp_txt) or '<span style="color:#9ca3af">não preenchido</span>'}</p>
    {bloco("Metodologias", "metodologia")}
    {bloco("Recursos", "recursos")}
    {bloco("Avaliação", "atividade_avaliativa")}
    {bloco("Referências", "referencia")}
    {anexo}
    </section>
    {bloco_parecer}{form_coord}{bloco_edicao}"""
    return layout("Plano de Aula", ctx, conteudo, "planejamento")


def pagina_comunicados(ctx, lista, msg="", busca="", aba="recebidos"):
    p = ctx["prefixo"]
    uid = ctx["usuario"]["id"]
    recebidos = [c for c in lista if c["autor_id"] != uid]
    enviados = [c for c in lista if c["autor_id"] == uid]
    mostrar = enviados if aba == "enviados" else recebidos

    def cartao(c):
        autor = e(c["autor"] or "Secretaria")
        return (f'<article class="com-card"><div class="com-topo"><span class="com-icone">{ICONES["comunicados"]}</span>'
                f'<div class="com-titulo"><b>{e(c["titulo"])}</b><small>Por {autor} · {e(ctx["escola"]["nome"])}</small></div>'
                f'<time>{e(c["criado_em"])}</time></div><p>{_nl(c["corpo"])}</p></article>')

    if mostrar:
        corpo = "".join(cartao(c) for c in mostrar)
    elif aba == "enviados":
        corpo = ('<div class="vazio-bloco"><div class="vazio-icone">' + ICONES["comunicados"] + '</div>'
                 '<b>Nenhum comunicado enviado</b><span>Publique um comunicado para a comunidade escolar.</span></div>')
    else:
        corpo = ('<div class="vazio-bloco"><div class="vazio-icone">' + ICONES["comunicados"] + '</div>'
                 '<b>Nenhum comunicado recebido</b><span>Os comunicados da Secretaria e outras escolas aparecerão aqui.</span></div>')

    def aba_link(chave, rotulo, qtd):
        extra = f' <span class="contador">{qtd}</span>' if qtd is not None else ""
        cls = "seg-item ativa" if aba == chave else "seg-item"
        q = urllib.parse.urlencode({"aba": chave, "q": busca})
        return f'<a class="{cls}" href="{p}/comunicados?{q}">{rotulo}{extra}</a>'

    dialogo = f"""<dialog class="hor-modal" id="novo-comunicado"><div class="hor-head"><b>Novo Comunicado</b>
      <button type="button" class="hor-x" aria-label="Fechar" onclick="this.closest('dialog').close()">×</button></div>
      <form method="post" action="{p}/comunicados" class="reg-form"><input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
      <div class="form-grid"><div class="form-cheio"><label>Título *</label><input name="titulo" required placeholder="Ex.: Reunião pedagógica"></div>
      <div class="form-cheio"><label>Mensagem *</label><textarea name="corpo" rows="5" required placeholder="Escreva o comunicado..."></textarea></div></div>
      <div class="hor-foot"><button type="button" class="btn btn-sec" onclick="this.closest('dialog').close()">Cancelar</button>
      <button type="submit" class="btn">Publicar</button></div></form></dialog>"""

    conteudo = f"""{_aviso_msg(msg)}
    <div class="reg-topo"><div><h2>Comunicados</h2><p class="sub">Comunicados oficiais da escola e envio para alunos</p></div>
      <button type="button" class="btn btn-novo" onclick="document.getElementById('novo-comunicado').showModal()">+ Novo Comunicado</button></div>
    <div class="com-barra">
      <nav class="seg">{aba_link("recebidos", "Recebidos", None)}{aba_link("enviados", "Enviados", len(enviados))}</nav>
    </div>
    <form method="get" action="{p}/comunicados" class="com-busca">
      <input type="hidden" name="aba" value="{e(aba)}">
      <span class="com-lupa"></span>
      <input name="q" value="{e(busca)}" placeholder="Buscar comunicados..." aria-label="Buscar comunicados">
    </form>
    <section class="caixa com-lista">{corpo}</section>
    {dialogo}"""
    return layout("Comunicados", ctx, conteudo, "comunicados")


def pagina_batepapo(ctx):
    esc = e(ctx["escola"]["nome"])
    conteudo = f"""
    <div class="caixa chat-layout">
      <div class="chat-lista"><div class="chat-cab"><h2>Conversas</h2><button type="button" class="chat-mais" aria-label="Nova conversa">+</button></div>
        <div class="search-box chat-busca"><span></span><input placeholder="Buscar conversa..." aria-label="Buscar conversa"></div>
        <div class="conversa"><span class="conv-icone">{ICONES["escolas"]}</span><div class="conv-texto"><b>{esc}</b><small>Sem mensagens</small></div></div>
        <div class="conversa"><span class="conv-icone">#</span><div class="conv-texto"><b>Geral</b><small>Sem mensagens</small></div></div></div>
      <div class="chat-vazio"><div class="chat-vazio-icone">{ICONES["batepapo"]}</div><p>Selecione uma conversa para começar</p></div>
    </div>"""
    return layout("Bate-Papo", ctx, conteudo, "batepapo")


def calendario_letivo(ano_cfg, eventos=None):
    """Ano, inicio, fim e resumo do calendario (compartilhado com o Diario de Classe)."""
    ano = ano_cfg["ano"] if ano_cfg else config.ANO_LETIVO
    inicio, fim = calendario.datas_do_ano(ano_cfg, ano, _date(ano, 2, 1), _date(ano, 12, 15))
    if eventos is None:
        eventos = calendario.eventos_padrao(ano, inicio, fim)
    r = calendario.resumo(ano, inicio, fim, eventos)
    return ano, inicio, fim, r


MESES_ANO = ["JANEIRO", "FEVEREIRO", "MARÇO", "ABRIL", "MAIO", "JUNHO",
             "JULHO", "AGOSTO", "SETEMBRO", "OUTUBRO", "NOVEMBRO", "DEZEMBRO"]


def _data_br(d):
    return d.strftime("%d/%m/%Y")


def _periodo_txt(ev):
    if ev["ini"] == ev["fim"]:
        return f"{ev['ini'].day:02d}"
    if ev["ini"].month == ev["fim"].month:
        return f"{ev['ini'].day:02d} a {ev['fim'].day:02d}"
    return f"{ev['ini'].day:02d}/{ev['ini'].month:02d} a {ev['fim'].day:02d}/{ev['fim'].month:02d}"


def _chip_tipo(tipo, cor):
    return f'<span class="cal-chip"><i style="background:{cor}"></i>{e(tipo)}</span>'


def pagina_calendario(ctx, ano, inicio, fim, eventos, pode_editar=False, msg=""):
    p = ctx["prefixo"]
    r = calendario.resumo(ano, inicio, fim, eventos)
    total = r["total"]
    meta = ("Atingida" if total >= 200 else f"Faltam {200 - total}")
    kpis = f"""<div class="kpis4">
      <div class="kpi4"><div><small>Dias letivos</small><b>{total}</b><span>Meta: 200 dias (LDB)</span></div><span class="kpi4-icone">{ICONES["calendario"]}</span></div>
      <div class="kpi4 kpi-ok"><div><small>Meta LDB</small><b>{meta}</b><span>{total} de 200 dias · 800h</span></div><span class="kpi4-icone">{ICONES["sol"]}</span></div>
      <div class="kpi4 kpi-erro"><div><small>Feriados</small><b>{r["feriados"]}</b><span>dias não letivos por feriado</span></div><span class="kpi4-icone">{ICONES["alerta"]}</span></div>
      <div class="kpi4"><div><small>Total de eventos</small><b>{len(eventos)}</b><span>registrados no calendário</span></div><span class="kpi4-icone">{ICONES["avaliacoes"]}</span></div>
    </div>"""
    legenda = "".join(_chip_tipo(t, c) for t, c, _ in calendario.TIPOS) + '<span class="cal-chip"><i style="background:#e2e8f0"></i>Fim de Semana</span>'

    por_dia = r["dias"]
    cards = ""
    for mes in range(1, 13):
        semanas = ""
        for semana in calendario.dias_do_mes(ano, mes):
            celulas = ""
            for dia in semana:
                if not dia:
                    celulas += "<td></td>"
                    continue
                d = _date(ano, mes, dia)
                if not (inicio <= d <= fim):
                    celulas += f'<td class="cal-fora">{dia}</td>'
                    continue
                evs = por_dia.get(d, [])
                cor = calendario.cor_do_dia(evs)
                titulo = "; ".join(f"{ev['tipo']}: {ev['titulo']}" for ev in evs)
                if cor:
                    celulas += f'<td class="cal-marcado" style="background:{cor}" title="{e(titulo)}">{dia}</td>'
                elif d.weekday() >= 5:
                    celulas += f'<td class="cal-fds">{dia}</td>'
                else:
                    celulas += f"<td>{dia}</td>"
            semanas += f"<tr>{celulas}</tr>"
        do_mes = sorted((ev for ev in eventos if ev["ini"] <= _date(ano, mes, 28 if mes == 2 else 30) and ev["fim"] >= _date(ano, mes, 1)),
                        key=lambda ev: ev["ini"])
        lista = "".join(
            f'<li><span class="cal-dot" style="background:{calendario.COR.get(ev["tipo"], "#94a3b8")}"></span>'
            f'<b class="{"cal-txt-feriado" if ev["tipo"] == "Feriado" else ""}">{_periodo_txt(ev)}</b> — {e(ev["titulo"])} '
            f'<small>({e(ev["tipo"])})</small></li>' for ev in do_mes)
        cards += f"""<div class="mes-card"><div class="mes-head"><span>{MESES_ANO[mes - 1]}</span>
          <span class="mes-badge">DIAS LETIVOS: {r["letivos_mes"][mes]}</span></div>
          <div class="mes-corpo"><table class="cal-table"><tr><th>D</th><th>S</th><th>T</th><th>Q</th><th>Q</th><th>S</th><th>S</th></tr>{semanas}</table>
          <ul class="mes-lista">{lista or "<li class='vazio-td'>Sem eventos marcados.</li>"}</ul></div></div>"""

    periodos = "".join(
        f"<tr><td><b>{i + 1}º Período</b></td><td>{_data_br(pi)} a {_data_br(pf)}</td><td class='dias-col'><b>{n} DIAS</b></td></tr>"
        for i, (pi, pf, n) in enumerate(r["periodos"]))
    total_per = sum(n for _, _, n in r["periodos"])

    linhas = ""
    for ev in sorted(eventos, key=lambda x: (x["ini"], x["fim"], x["titulo"])):
        data_txt = _data_br(ev["ini"]) if ev["ini"] == ev["fim"] else f"{_data_br(ev['ini'])} à {_data_br(ev['fim'])}"
        pill = ('<span class="pill pill-sim">Sim</span>' if ev["letivo"] else '<span class="pill pill-nao">Não</span>')
        acao = ""
        if pode_editar and ev["origem"] == "escola" and ev["id"]:
            acao = (f'<form method="post" action="{p}/calendario/evento/excluir" class="inline" '
                    f'onsubmit="return confirm(\'Excluir este evento do calendário?\')">'
                    f'<input type="hidden" name="csrf" value="{e(ctx["csrf"])}"><input type="hidden" name="id" value="{ev["id"]}">'
                    f'<button class="btn-mini perigo" type="submit">Excluir</button></form>')
        elif ev["origem"] == "padrao":
            acao = "<small class='sub'>padrão</small>"
        linhas += (f'<tr><td><span class="cal-dot" style="background:{calendario.COR.get(ev["tipo"], "#94a3b8")}"></span>{e(ev["tipo"])}</td>'
                   f'<td><b>{e(ev["titulo"])}</b></td><td>{data_txt}</td><td>{pill}</td><td>{acao}</td></tr>')

    opcoes_tipo = "".join(f"<option>{e(t)}</option>" for t, _, _ in calendario.TIPOS)
    form_novo = ""
    if pode_editar:
        form_novo = f"""<button type="button" class="btn btn-novo" onclick="document.getElementById('cal-novo').showModal()">+ Novo evento</button>
        <dialog class="hor-modal" id="cal-novo"><div class="hor-head"><b>Novo evento do calendário</b>
          <button type="button" class="hor-x" aria-label="Fechar" onclick="this.closest('dialog').close()">×</button></div>
          <form method="post" action="{p}/calendario/evento/salvar" class="reg-form"><input type="hidden" name="csrf" value="{e(ctx["csrf"])}">
          <div class="form-grid"><div><label>Tipo</label><select name="tipo">{opcoes_tipo}</select></div>
          <div><label>Dia letivo</label><select name="dia_letivo"><option value="padrao">Padrão do tipo</option><option value="sim">Sim</option><option value="nao">Não</option></select></div>
          <div class="form-cheio"><label>Título *</label><input name="titulo" required placeholder="Ex.: Sábado letivo — Festa junina"></div>
          <div><label>Data inicial *</label><input type="date" name="data_ini" required min="{inicio.isoformat()}" max="{fim.isoformat()}"></div>
          <div><label>Data final (se for mais de um dia)</label><input type="date" name="data_fim"></div></div>
          <div class="hor-foot"><button type="button" class="btn btn-sec" onclick="this.closest('dialog').close()">Cancelar</button>
          <button type="submit" class="btn">Salvar evento</button></div></form></dialog>"""

    conteudo = f"""{_aviso_msg(msg)}
    <div class="reg-topo"><div><h2>{ICONES["calendario"]} Calendário Escolar {ano}</h2>
      <p class="sub">{_data_br(inicio)} — {_data_br(fim)} · feriados nacionais e eventos da escola</p></div>{form_novo}</div>
    {kpis}
    <div class="caixa cal-legenda"><b>Legenda</b><div class="cal-chips">{legenda}</div></div>
    <div class="cal-grid">{cards}</div>
    <section class="caixa"><div class="reg-topo"><h2>Períodos letivos</h2></div>
      <table class="reg-tab"><tr><th>Período</th><th>Datas</th><th class="dias-col">Dias letivos</th></tr>{periodos}
      <tr class="total-linha"><td><b>TOTAL</b></td><td></td><td class="dias-col"><b>{total_per} DIAS</b></td></tr></table></section>
    <section class="caixa"><h2>Eventos do calendário</h2>
      <div class="reg-scroll"><table class="reg-tab"><tr><th>Tipo</th><th>Título</th><th>Data</th><th>Dia letivo</th><th></th></tr>{linhas}</table></div></section>"""
    return layout("Calendário Escolar", ctx, conteudo, "calendario")


def pagina_tutorial(ctx):
    p = ctx["prefixo"]
    modulos = [
        ("", "Dashboard", "Visão geral do painel do professor com resumo de turmas, alunos e atividades.", 4, "dashboard",
         ["Ao entrar, você é direcionado automaticamente ao Dashboard.", "Os cards mostram turmas, alunos, aulas e avaliações pendentes da escola ativa.", "Se atuar em mais de uma escola, confira a escola ativa no cabeçalho antes de lançar.", "Use o menu lateral para acessar rapidamente qualquer módulo."]),
        ("", "Minhas Turmas", "Visualize suas turmas, alunos matriculados, horários e grade curricular.", 4, "turmas",
         ["A lista mostra somente turmas da escola selecionada.", "Cada card traz nome, série, turno e número de alunos.", "Use Diário para lançar a frequência da turma.", "Use Horário/alunos para ver a relação de estudantes."]),
        ("", "Diário de Classe", "Registre aulas, frequência dos alunos e conteúdos ministrados.", 5, "diario",
         ["Primeiro selecione a turma desejada; apenas turmas da escola ativa aparecem.", "Confira a data do lançamento.", "Desmarque Presente para registrar falta e marque a justificativa quando houver.", "A nota rápida é um apoio do dia; notas oficiais ficam em Avaliações.", "Salve o diário e confira as faltas acumuladas."]),
        ("", "Planejamento", "Crie e gerencie planos de aula e planos anuais com base na BNCC.", 5, "planejamento",
         ["O módulo possui Planos de Aula e, numa próxima etapa, Planos Anuais.", "Clique em Novo Plano e selecione turma, disciplina e período.", "Preencha tema, objeto de conhecimento, habilidade BNCC, metodologia, recursos e avaliação.", "Acompanhe o status: Rascunho, Pendente, Validado ou Devolvido.", "Revise o plano salvo na lista ou na tela de detalhes."]),
        ("", "Avaliações", "Crie avaliações, lance notas e acompanhe o desempenho dos alunos.", 5, "avaliacoes",
         ["Filtre por turma, disciplina e bimestre.", "Crie a avaliação em Lançar Notas informando tipo, data e conteúdo.", "Lance a nota de cada aluno na escala de 0 a 10.", "Confira o resumo de notas e a média por aluno.", "Abra o Boletim para médias, faltas, frequência e situação."]),
        ("", "Calendário", "Consulte o calendário escolar com feriados, eventos e períodos letivos.", 3, "calendario",
         ["Confira dias letivos, meta da LDB, feriados e total de eventos.", "Veja os meses e os principais eventos de cada período.", "Acompanhe avaliações e planos próximos da sua escola."]),
        ("", "Comunicados", "Receba e visualize ofícios e comunicados da secretaria e gestão escolar.", 3, "comunicados",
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
    <div style="display:flex;gap:14px;align-items:flex-start;margin-bottom:18px"><span class="icone-azul" style="width:48px;height:48px;font-size:22px"></span>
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


def _iso_br(iso):
    """Data aaaa-mm-dd (texto do banco) em dd/mm/aaaa; vazio se não houver data."""
    try:
        return datetime.strptime(str(iso or "")[:10], "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        return ""


def _tag_situacao(sit):
    classe = {"Ativo": "tag tag-verde", "Transferido": "tag tag-amarela", "Desistente": "tag tag-vermelha"}
    return f'<span class="{classe.get(sit, "tag")}">{e(sit or "Ativo")}</span>'


def _form_aluno(ctx, aluno, turmas, turma_fixa=None):
    """Campos da ficha do aluno (usados no cadastro e na edicao)."""
    a = dict(aluno) if aluno else {}
    turma_ops = [(t["id"], t["nome"]) for t in turmas]
    atual_turma = a.get("turma_id") or turma_fixa or (turma_ops[0][0] if turma_ops else "")
    campos = (_campo("nome", "Nome completo", a.get("nome", ""), extra="required")
              + _campo("matricula", "Número de matrícula", a.get("matricula", ""), extra="required")
              + _campo("data_nascimento", "Data de nascimento", a.get("data_nascimento", ""), tipo="date")
              + _select("turma_id", "Turma", turma_ops, atual_turma)
              + _campo("responsavel", "Nome do responsável", a.get("responsavel", ""))
              + _campo("contato", "Telefone do responsável", a.get("contato", ""), extra='placeholder="(99) 99999-9999"'))
    if a.get("id"):
        campos += _select("situacao", "Situação", [(s, s) for s in db.SITUACOES_ALUNO], a.get("situacao") or "Ativo")
    return campos


def pagina_alunos(ctx, alunos, turmas, filtros, pode_cadastrar=False, msg="", erro=""):
    p = ctx["prefixo"]
    csrf = e(ctx["csrf"])
    turma_filtro = [("", "Todas as turmas")] + [(t["id"], t["nome"]) for t in turmas]
    sit_filtro = [("", "Todas as situações")] + [(s, s) for s in db.SITUACOES_ALUNO]
    filtro = (f'<form method="get" action="{p}/alunos" class="grade-form" style="margin-bottom:14px">'
              + _select("turma_id", "Turma", turma_filtro, filtros.get("turma_id", ""))
              + _select("situacao", "Situação", sit_filtro, filtros.get("situacao", ""))
              + _campo("q", "Buscar por nome ou matrícula", filtros.get("q", ""))
              + '<button type="submit" class="btn btn-sec">Filtrar</button></form>')
    linhas = "".join(
        f"<tr><td>{e(a['matricula'])}</td><td><b>{e(a['nome'])}</b></td><td>{e(a['turma_nome'])}</td>"
        f"<td>{e(_iso_br(a['data_nascimento']))}</td><td>{e(a['responsavel'] or '—')}</td>"
        f"<td>{_tag_situacao(a['situacao'])}</td>"
        f"<td><a href=\"{p}/alunos/{a['id']}\">{'Ficha' if pode_cadastrar else 'Ver ficha'}</a></td></tr>"
        for a in alunos)
    tabela = (f'<table><tr><th>Matrícula</th><th>Aluno</th><th>Turma</th><th>Nascimento</th>'
              f'<th>Responsável</th><th>Situação</th><th></th></tr>{linhas}</table>'
              if linhas else '<p class="sub">Nenhum aluno encontrado com estes filtros.</p>')
    novo = ""
    if pode_cadastrar:
        opcoes_turma = [(t["id"], t["nome"]) for t in turmas]
        novo = (f'<details class="caixa cadastro"><summary><b>Importar alunos de uma turma</b> '
                f'<small>envie PDF, Word ou CSV; você confere a lista antes de gravar</small></summary>'
                f'<form method="post" action="{p}/alunos/importar" enctype="multipart/form-data" class="grade-form">'
                f'<input type="hidden" name="csrf" value="{csrf}">'
                + _select("turma_id", "Turma", opcoes_turma)
                + '<label>Arquivo da lista<input type="file" name="arquivo" accept=".pdf,.docx,.csv,.txt" required></label>'
                + '<button type="submit" class="btn">Ler arquivo</button></form>'
                + '<p class="sub">Em PDF e Word, cada linha precisa ter o nome e o número de matrícula. '
                  'Em CSV, use as colunas nome;matrícula;data de nascimento;responsável;telefone.</p></details>'
                + f'<details class="caixa cadastro"><summary><b>+ Novo aluno</b> '
                f'<small>cadastro completo; a matrícula é única na escola</small></summary>'
                f'<form method="post" action="{p}/alunos/ficha" class="grade-form">'
                f'<input type="hidden" name="csrf" value="{csrf}">'
                + _form_aluno(ctx, None, turmas)
                + '<button type="submit" class="btn">Cadastrar aluno</button></form></details>')
    conteudo = f"""{_aviso_msg(msg)}{_aviso_msg(erro) if erro else ''}
    <div class="caixa"><p class="no-print" style="text-align:right;margin:0 0 8px"><button type="button" class="btn btn-sec" onclick="window.print()">Imprimir lista</button></p><h2>Alunos</h2><p class="sub">{len(alunos)} aluno(s) no ano letivo ativo ·
    {e(ctx['escola']['nome'])}</p>{filtro}{tabela}</div>{novo}"""
    return layout("Alunos", ctx, conteudo, "alunos")


def pagina_aluno_ficha(ctx, aluno, turmas, pode_editar=False, msg="", erro=""):
    p = ctx["prefixo"]
    csrf = e(ctx["csrf"])
    aid = aluno["id"]
    if pode_editar:
        corpo = (f'<form method="post" action="{p}/alunos/ficha" class="grade-form">'
                 f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="aluno_id" value="{aid}">'
                 + _form_aluno(ctx, aluno, turmas)
                 + '<button type="submit" class="btn">Salvar ficha</button></form>')
        excluir = (f'<form method="post" action="{p}/alunos/excluir" class="form-inline" style="margin-top:18px" '
                   f'onsubmit="return confirm(\'Excluir este aluno? Só é possível se ele não tiver frequência ou notas.\')">'
                   f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="turma_id" value="{aluno["turma_id"]}">'
                   f'<input type="hidden" name="aluno_id" value="{aid}"><button type="submit" class="btn btn-perigo">'
                   f'Excluir aluno</button></form>')
    else:
        corpo = (f'<dl class="ficha"><dt>Matrícula</dt><dd>{e(aluno["matricula"])}</dd>'
                 f'<dt>Turma</dt><dd>{e(aluno["turma_nome"])}</dd>'
                 f'<dt>Nascimento</dt><dd>{e(_iso_br(aluno["data_nascimento"]) or "—")}</dd>'
                 f'<dt>Responsável</dt><dd>{e(aluno["responsavel"] or "—")}</dd>'
                 f'<dt>Telefone</dt><dd>{e(aluno["contato"] or "—")}</dd>'
                 f'<dt>Situação</dt><dd>{_tag_situacao(aluno["situacao"])}</dd></dl>')
        excluir = ""
    conteudo = f"""{_aviso_msg(msg)}{_aviso_msg(erro) if erro else ''}
    <div class="caixa"><p style="margin-bottom:12px"><a href="{p}/alunos">← Voltar para alunos</a></p>
    <h2>{e(aluno["nome"])}</h2>
    <p class="sub">Turma {e(aluno["turma_nome"])} · matrícula {e(aluno["matricula"])} · {_tag_situacao(aluno["situacao"])}</p>
    <p style="display:flex;gap:10px;flex-wrap:wrap;margin:12px 0"><a class="btn btn-sec" href="{p}/boletim/aluno/{aid}">Boletim do aluno</a>
    <a class="btn btn-sec" href="{p}/turmas/{aluno["turma_id"]}">Turma</a></p>{corpo}{excluir}</div>"""
    return layout(f"Aluno {aluno['nome']}", ctx, conteudo, "alunos")


SITUACAO_USUARIO = [("1", "Ativo"), ("0", "Inativo (sem acesso)")]


def pagina_dados(ctx, copias, msg=""):
    p = ctx["prefixo"]
    recentes = "".join(f"<li>{e(c)}</li>" for c in copias[-5:][::-1])
    lista_copias = f"<ul>{recentes}</ul>" if recentes else '<p class="sub">Nenhuma cópia automática ainda.</p>'
    conteudo = f"""{_aviso_msg(msg)}
    <div class="caixa"><h2>Cópia de segurança</h2>
    <p class="sub">Cópia completa do sistema: alunos, turmas, notas, diário, planos e equipe. Guarde o arquivo em local
    seguro (pen drive, Google Drive ou e-mail institucional). Ele contém CPF e dados de alunos.</p>
    <p><a class="btn" href="{p}/backup">Baixar cópia completa (.db)</a></p>
    <h3 style="margin-top:18px">Cópias automáticas do servidor</h3>
    <p class="sub">Uma cópia por dia; são mantidas as últimas 30.</p>{lista_copias}</div>
    <div class="caixa"><h2>Planilhas (CSV)</h2>
    <p class="sub">Abrem no Excel e no LibreOffice, com separador ponto e vírgula e acentos.</p>
    <p style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-sec" href="{p}/exportar/alunos">Alunos</a>
    <a class="btn btn-sec" href="{p}/exportar/turmas">Turmas</a><a class="btn btn-sec" href="{p}/exportar/equipe">Equipe</a></p></div>
    <div class="caixa"><h2>Impressão</h2>
    <p class="sub">As listas têm o botão Imprimir. A impressão sai sem menus nem botões.</p></div>"""
    return layout("Dados e backup", ctx, conteudo, "dados")


def pagina_usuarios(ctx, usuarios_lista, msg="", erro="", vinculos=None):
    p = ctx["prefixo"]
    vinculos = vinculos or {}
    linhas = ""
    for u in usuarios_lista:
        esc = e(u["escola_nome"] or "Rede (todas as escolas)")
        vin = vinculos.get(u["id"], [])
        vin_txt = "; ".join(vin) if vin else "Sem vínculo"
        situ = ('<span class="tag tag-verde">Ativo</span>' if u["ativo"] else
                '<span class="tag tag-vermelha">Inativo</span>')
        acao = (f'<a href="{p}/usuarios/{u["id"]}">Editar</a>'
                if u["escola_id"] is not None else "—")
        linhas += (f"<tr><td><b>{e(u['nome'])}</b></td><td>{e(_cpf_fmt(u['cpf']))}</td>"
                   f"<td>{e(PAPEIS.get(u['papel'], u['papel']))}</td><td>{situ}</td>"
                   f"<td><small>{e(vin_txt)}</small></td><td>{esc}</td><td>{acao}</td></tr>")
    op_papel = '<option value="professor">Professor(a)</option><option value="coordenador">Coordenação</option>'
    if ctx["usuario"]["papel"] == "gestor":
        op_papel += '<option value="gestor">Gestão da rede</option>'
    conteudo = f"""
    {_aviso_msg(msg)}{_aviso_msg(erro) if erro else ''}
    <div class="caixa"><h2>Equipe e acessos</h2><p class="sub">Professores e coordenação da escola. Cada pessoa entra com
    CPF e senha próprios. Quem está inativo não consegue entrar, e os vínculos com turmas aparecem ao lado do nome.</p>
    <table><tr><th>Nome</th><th>CPF (login)</th><th>Papel</th><th>Situação</th><th>Vínculos</th><th>Escola</th><th></th></tr>
    {linhas or '<tr><td colspan="7">Nenhum usuário.</td></tr>'}</table></div>
    <div class="caixa"><h2>Novo usuário</h2><p class="sub">A senha inicial é definida aqui. A pessoa troca a senha no primeiro acesso.</p>
    <form method="post" action="{p}/usuarios/criar"><input type="hidden" name="csrf" value="{e(ctx['csrf'])}">
    <div class="form-grid">
      <div><label>Nome completo *</label><input name="nome" required placeholder="Ex.: Joana Pereira"></div>
      <div><label>CPF (só números) *</label><input name="cpf" required inputmode="numeric" maxlength="11" placeholder="00000000000"></div>
      <div><label>Papel *</label><select name="papel">{op_papel}</select></div>
      <div><label>Senha inicial *</label><input name="senha" required type="text" placeholder="mín. 8, com letras e números"></div>
    </div><p style="margin-top:14px"><button type="submit">Criar usuário</button></p></form></div>"""
    return layout("Equipe e acessos", ctx, conteudo, "usuarios")


def pagina_usuario_editar(ctx, u, vinculos, msg="", erro=""):
    p = ctx["prefixo"]
    csrf = e(ctx["csrf"])
    op_papel = [("professor", "Professor(a)"), ("coordenador", "Coordenação")]
    if ctx["usuario"]["papel"] == "gestor" or u["papel"] == "gestor":
        op_papel.append(("gestor", "Gestão da rede"))
    lista_vinc = ("<ul>" + "".join(f"<li>{e(v)}</li>" for v in vinculos) + "</ul>") if vinculos else \
        '<p class="sub">Sem vínculos. Para vincular, use a turma (regente ou disciplina).</p>'
    proprio = ctx["usuario"]["id"] == u["id"]
    aviso_proprio = '<p class="sub">Esta é a sua conta: você não pode desativá-la nem trocar o seu papel.</p>' if proprio else ""
    conteudo = f"""{_aviso_msg(msg)}{_aviso_msg(erro) if erro else ''}
    <div class="caixa"><p style="margin-bottom:12px"><a href="{p}/usuarios">← Voltar para equipe e acessos</a></p>
    <h2>{e(u['nome'])}</h2><p class="sub">CPF {e(_cpf_fmt(u['cpf']))} · {e(PAPEIS.get(u['papel'], u['papel']))}</p>
    <form method="post" action="{p}/usuarios/editar" class="grade-form">
      <input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="usuario_id" value="{u['id']}">
      <label>Nome completo<input name="nome" value="{e(u['nome'])}" required></label>
      {_select("papel", "Papel", op_papel, u["papel"])}
      {_select("ativo", "Situação", SITUACAO_USUARIO, "1" if u["ativo"] else "0")}
      <button type="submit" class="btn">Salvar</button>
    </form>{aviso_proprio}
    <h2 style="margin-top:22px">Vínculos com turmas</h2>{lista_vinc}
    <p class="sub">Para desativar ou mudar o papel, retire antes os vínculos na tela da turma.</p></div>
    <div class="caixa"><h2>Redefinir senha</h2><p class="sub">Define uma senha provisória. A pessoa será obrigada a trocá-la no próximo acesso.</p>
    <form method="post" action="{p}/usuarios/senha" class="grade-form">
      <input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="usuario_id" value="{u['id']}">
      <label>Senha provisória<input name="senha" type="text" required placeholder="mín. 8, com letras e números"></label>
      <button type="submit" class="btn btn-sec">Definir senha provisória</button>
    </form></div>"""
    return layout(f"Usuário {u['nome']}", ctx, conteudo, "usuarios")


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
    <div class="caixa"><h2>Meus dados</h2><p class="sub">Dados de acesso ao sistema</p>
      <div class="form-grid">
        <div><label>Nome</label><div class="campo-falso">{e(u['nome'])}</div></div>
        <div><label>CPF (login)</label><div class="campo-falso">{e(_cpf_fmt(u['cpf']))}</div></div>
        <div><label>Perfil</label><div class="campo-falso">{e(papel_nome)}</div></div>
        <div><label>Escola</label><div class="campo-falso">{e(ctx['escola']['nome'])} · {e(ctx['escola']['municipio'])}</div></div>
      </div></div>
    <div class="caixa"><h2>Alterar senha</h2>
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


def pagina_previa_importacao(ctx, turma, registros, nao_lidas, existentes, dados_json):
    p, csrf = ctx["prefixo"], e(ctx["csrf"])
    novos = [r for r in registros if r["matricula"] not in existentes]
    linhas = []
    for r in registros:
        ja = r["matricula"] in existentes
        situacao = "Já cadastrada (não será duplicada)" if ja else "Será cadastrado"
        cor = "#6b7280" if ja else "#0b5e43"
        linhas.append(f"<tr><td>{e(r['matricula'])}</td><td><b>{e(r['nome'])}</b></td>"
                      f"<td>{e(r['data_nascimento'] or '—')}</td><td>{e(r['responsavel'] or '—')}</td>"
                      f"<td style=\"color:{cor}\">{situacao}</td></tr>")
    tabela = ('<table><tr><th>Matrícula</th><th>Aluno</th><th>Nascimento</th><th>Responsável</th><th>Situação</th></tr>'
              + "".join(linhas) + "</table>")
    aviso_nao_lidas = ""
    if nao_lidas:
        itens = "".join(f"<li>{e(x)}</li>" for x in nao_lidas[:50])
        aviso_nao_lidas = (f'<details class="caixa"><summary><b>{len(nao_lidas)} linha(s) não reconhecida(s)</b> '
                           f'<small>não serão cadastradas; confira se faltou matrícula ou nome</small></summary>'
                           f'<ul>{itens}</ul></details>')
    botao = (f'<button type="submit" class="btn">Cadastrar {len(novos)} aluno(s) na turma {e(turma["nome"])}</button>'
             if novos else '<p class="sub">Todos os alunos desta lista já estão cadastrados.</p>')
    conteudo = (f'<section class="caixa"><h2>Conferir lista da turma {e(turma["nome"])}</h2>'
                f'<p class="sub">{len(registros)} aluno(s) reconhecido(s) · {len(novos)} novo(s) · '
                f'{len(registros) - len(novos)} já cadastrado(s)</p>{tabela}{aviso_nao_lidas}'
                f'<form method="post" action="{p}/alunos/importar/confirmar" class="form-inline" style="margin-top:14px">'
                f'<input type="hidden" name="csrf" value="{csrf}">'
                f'<input type="hidden" name="dados" value="{e(dados_json)}">{botao}</form>'
                f'<p style="margin-top:10px"><a href="{p}/alunos">Cancelar e voltar aos alunos</a></p></section>')
    return layout("Conferir importação", ctx, conteudo, "alunos")
