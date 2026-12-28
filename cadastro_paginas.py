"""Telas de cadastro da gestão: professores, disciplinas, quadro de aulas e configuração inicial.

Os campos seguem os prints de cadastro da Escola Paroquial Padre Pio.
"""
import html

import db
from paginas import _aviso_msg, _campo, _select, layout


def e(valor):
    return html.escape(str(valor if valor is not None else ""), quote=True)


def _tabela(cabecalho, linhas):
    cab = "".join(f"<th>{e(c)}</th>" for c in cabecalho)
    corpo = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in linha) + "</tr>" for linha in linhas)
    if not linhas:
        corpo = f'<tr><td colspan="{len(cabecalho)}">Nenhum registro encontrado.</td></tr>'
    return f'<div class="tabela-wrap"><table class="tabela"><thead><tr>{cab}</tr></thead><tbody>{corpo}</tbody></table></div>'


def _filtro_busca(p, rota, busca, rotulo):
    return (f'<form method="get" action="{p}/{rota}" class="form-inline">'
            f'<label>{e(rotulo)}<input name="busca" value="{e(busca)}"></label>'
            '<button class="btn" type="submit">Buscar</button></form>')


# ---------------------------------------------------------------- professores

def pagina_professores(ctx, lista, busca="", msg="", erro=""):
    p, csrf = ctx["prefixo"], e(ctx["csrf"])
    linhas = []
    for u in lista:
        situacao = "Ativo" if u["ativo"] else "Inativo"
        linhas.append([
            f'<a href="{p}/professores/{u["id"]}">{e(u["nome"])}</a>',
            e(u["cpf"] or ""), e(u["formacao"] or ""), e(u["celular"] or u["telefone"] or ""),
            e(u["disciplinas"] or "Sem turma"), e(situacao),
        ])
    tabela = _tabela(["Nome", "CPF", "Formação", "Contato", "Disciplinas", "Situação"], linhas)
    cadastro = (
        f'<details class="caixa cadastro"><summary><b>Cadastrar professor</b> <small>ficha completa</small></summary>'
        f'<form method="post" action="{p}/professores/salvar" class="grade-form">'
        f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="usuario_id" value="0">'
        + _campo("nome", "Nome completo", extra="required")
        + _campo("cpf", "CPF", extra="required maxlength=14")
        + _campo("rg", "RG")
        + _campo("data_admissao", "Data de admissão", tipo="date")
        + _campo("email", "E-mail", tipo="email")
        + _campo("telefone", "Telefone")
        + _campo("celular", "Celular")
        + _campo("formacao", "Formação")
        + _campo("especializacao", "Especialização")
        + _campo("cep", "CEP")
        + _campo("logradouro", "Endereço")
        + _campo("numero", "Número")
        + _campo("complemento", "Complemento")
        + _campo("bairro", "Bairro")
        + _campo("cidade", "Cidade")
        + _campo("uf", "UF", extra="maxlength=2")
        + _campo("observacoes", "Observações")
        + '<button type="submit" class="btn">Cadastrar professor</button></form></details>'
    )
    conteudo = (f'{_aviso_msg(msg)}{_aviso_msg(erro)}'
                f'{_filtro_busca(p, "professores", busca, "Nome ou CPF")}{tabela}{cadastro}')
    return layout("Professores", ctx, conteudo, "professores")


def pagina_professor_ficha(ctx, u, msg="", erro=""):
    p, csrf = ctx["prefixo"], e(ctx["csrf"])
    uid = u["id"]
    campos = (
        _campo("nome", "Nome completo", u["nome"], extra="required")
        + _campo("cpf", "CPF", u["cpf"], extra="required maxlength=14")
        + _campo("rg", "RG", u["rg"])
        + _campo("data_admissao", "Data de admissão", u["data_admissao"], tipo="date")
        + _campo("email", "E-mail", u["email"], tipo="email")
        + _campo("telefone", "Telefone", u["telefone"])
        + _campo("celular", "Celular", u["celular"])
        + _campo("formacao", "Formação", u["formacao"])
        + _campo("especializacao", "Especialização", u["especializacao"])
        + _campo("cep", "CEP", u["cep"])
        + _campo("logradouro", "Endereço", u["logradouro"])
        + _campo("numero", "Número", u["numero"])
        + _campo("complemento", "Complemento", u["complemento"])
        + _campo("bairro", "Bairro", u["bairro"])
        + _campo("cidade", "Cidade", u["cidade"])
        + _campo("uf", "UF", u["uf"], extra="maxlength=2")
        + _campo("observacoes", "Observações", u["observacoes"])
        + _select("status", "Situação", [("Ativo", "Ativo"), ("Inativo", "Inativo")],
                  "Ativo" if u["ativo"] else "Inativo")
    )
    form = (f'<form method="post" action="{p}/professores/salvar" class="grade-form">'
            f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="usuario_id" value="{uid}">'
            f'{campos}<button type="submit" class="btn">Salvar ficha</button></form>')
    conteudo = (f'{_aviso_msg(msg)}{_aviso_msg(erro)}'
                f'<p><a href="{p}/professores">Voltar à lista de professores</a></p>'
                f'<section class="caixa"><h2>{e(u["nome"])}</h2>{form}</section>')
    return layout(u["nome"], ctx, conteudo, "professores")


# ---------------------------------------------------------------- disciplinas

def pagina_disciplinas(ctx, lista, busca="", msg="", erro=""):
    p, csrf = ctx["prefixo"], e(ctx["csrf"])
    linhas = []
    for d in lista:
        acao = (f'<form method="post" action="{p}/disciplinas/excluir" class="form-inline">'
                f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="disciplina_id" value="{d["id"]}">'
                '<button class="btn" type="submit">Excluir</button></form>')
        linhas.append([e(d["nome"]), e(d["carga_horaria"] or 0), e(d["turmas"]),
                       e("Ativa" if d["ativa"] else "Inativa"), acao])
    tabela = _tabela(["Disciplina", "Carga horária (h/a)", "Turmas", "Situação", ""], linhas)
    cadastro = (
        '<details class="caixa cadastro"><summary><b>Cadastrar disciplina</b></summary>'
        f'<form method="post" action="{p}/disciplinas/cadastrar" class="grade-form">'
        f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="disciplina_id" value="0">'
        + _campo("nome", "Nome da disciplina", extra="required")
        + _campo("carga_horaria", "Carga horária (h/a)", "0", tipo="number")
        + '<button type="submit" class="btn">Cadastrar disciplina</button></form></details>'
    )
    conteudo = (f'{_aviso_msg(msg)}{_aviso_msg(erro)}'
                f'{_filtro_busca(p, "disciplinas", busca, "Nome")}{tabela}{cadastro}')
    return layout("Disciplinas", ctx, conteudo, "disciplinas")


# ---------------------------------------------------------------- quadro de aulas

def pagina_aulas(ctx, aulas, turmas, professores, disciplinas, filtros=None, msg="", erro=""):
    p, csrf = ctx["prefixo"], e(ctx["csrf"])
    filtros = filtros or {}
    dias = dict(db.DIAS_HORARIO)
    linhas = []
    for a in aulas:
        acao = (f'<form method="post" action="{p}/quadro/excluir" class="form-inline">'
                f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="aula_id" value="{a["id"]}">'
                '<button class="btn" type="submit">Excluir</button></form>')
        linhas.append([e(a["turma_nome"]), e(dias.get(a["dia"], "")), e(f'{a["hora"]} às {a["hora_fim"] or ""}'),
                       e(a["disciplina"]), e(a["professor_nome"] or ""), e(a["sala"] or ""), acao])
    tabela = _tabela(["Turma", "Dia", "Horário", "Disciplina", "Professor", "Sala", ""], linhas)
    filtro = (f'<form method="get" action="{p}/aulas" class="form-inline">'
              + _select("turma_id", "Turma", [("", "Todas")] + [(t["id"], t["nome"]) for t in turmas],
                        filtros.get("turma_id", ""))
              + _select("professor_id", "Professor", [("", "Todos")] + [(x["id"], x["nome"]) for x in professores],
                        filtros.get("professor_id", ""))
              + '<button class="btn" type="submit">Filtrar</button></form>')
    opcoes_dia = [(d, n) for d, n in db.DIAS_HORARIO]
    cadastro = (
        '<details class="caixa cadastro"><summary><b>Cadastrar aula no quadro</b> <small>turma, professor, disciplina, dia, horário e sala</small></summary>'
        f'<form method="post" action="{p}/quadro/salvar" class="grade-form">'
        f'<input type="hidden" name="csrf" value="{csrf}"><input type="hidden" name="aula_id" value="0">'
        + _select("turma_id", "Turma", [(t["id"], t["nome"]) for t in turmas])
        + _select("professor_id", "Professor", [(x["id"], x["nome"]) for x in professores])
        + _select("disciplina", "Disciplina", [(d, d) for d in disciplinas])
        + _select("dia", "Dia da semana", opcoes_dia)
        + _campo("hora_inicio", "Início (HH:MM)", extra="required")
        + _campo("hora_fim", "Fim (HH:MM)", extra="required")
        + _campo("sala", "Sala")
        + '<button type="submit" class="btn">Salvar aula</button></form></details>'
    )
    conteudo = (f'{_aviso_msg(msg)}{_aviso_msg(erro)}{filtro}{tabela}{cadastro}')
    return layout("Quadro de aulas", ctx, conteudo, "aulas")


# ---------------------------------------------------------------- configuração inicial

def pagina_configuracao(ctx, etapas):
    p = ctx["prefixo"]
    linhas = []
    for i, et in enumerate(etapas, 1):
        situacao = "Feito" if et["feito"] else "Pendente"
        linhas.append([str(i), f'<a href="{p}{et["link"]}">{e(et["etapa"])}</a>', e(et["quantidade"]), e(situacao)])
    conteudo = ('<section class="caixa"><h2>Configuração inicial do ano letivo</h2>'
                '<p>Cadastre nesta ordem: professores, disciplinas, turmas, aulas e alunos.</p>'
                + _tabela(["Etapa", "Tela", "Cadastrados", "Situação"], linhas) + '</section>')
    return layout("Configuração", ctx, conteudo, "configuracao")
