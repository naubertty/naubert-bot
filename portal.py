"""Pagina inicial publica e tela de entrada do Professor Online.

Fica fora do `paginas.py` (area logada): a raiz do site (`/`) mostra a
apresentacao institucional da escola sem exigir sessao, e `/login` mostra a
tela de acesso. Usa os mesmos tokens visuais do sistema (`tema.CSS_TEMA`).
"""
import config
import paginas
from paginas import e
from tema import CSS_TEMA, ICONES

NOME = config.NOME_ESCOLA
SIGLA = "".join(p[0] for p in NOME.split()[:2]).upper() or "ES"

CSS_PORTAL = """
/* ---- pagina inicial institucional ---- */
.site-topo{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 28px;background:#fff;border-bottom:1px solid var(--line)}
.site-marca b{display:block;font-size:16px;color:var(--ink)}
.site-marca small{color:var(--muted);font-size:13px}
.site-main{max-width:900px;margin:0 auto;padding:44px 24px}
.site-main h1{font-size:30px;color:var(--ink);margin:0 0 10px}
.site-main h2{font-size:18px;color:var(--ink);margin:36px 0 12px}
.site-resumo{color:var(--ink-2);font-size:16px;line-height:1.6;margin:0 0 22px;max-width:680px}
.tabela-site{width:100%;background:#fff;border:1px solid var(--line);border-radius:var(--r-s);border-collapse:collapse}
.tabela-site th,.tabela-site td{text-align:left;padding:11px 14px;border-bottom:1px solid var(--line);font-size:14px}
.tabela-site th{background:#f8fafc;color:var(--ink-2);font-size:12.5px;text-transform:uppercase;letter-spacing:.04em}
.tabela-site tr:last-child td{border-bottom:0}
.site-rodape{max-width:900px;margin:0 auto;padding:22px 24px 40px;color:var(--muted);font-size:13px;border-top:1px solid var(--line)}
.login-pagina{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:24px;background:#f5f7fb}
.login-card{width:min(420px,100%);background:#fff;border:1px solid #e5eaf2;border-radius:18px;padding:30px 30px 24px;box-shadow:0 18px 40px rgba(15,23,42,.08);text-align:center}
.login-logo{width:56px;height:56px;border-radius:14px;background:#e8f1fb;color:var(--brand);display:inline-flex;align-items:center;justify-content:center;margin-bottom:14px}
.login-logo .svg{width:26px;height:26px}
.login-logo-img{width:84px;height:84px;border-radius:50%;object-fit:cover;display:block;margin:0 auto 14px}
.login-card h1{font-size:22px;color:#0f172a;margin:0}
.login-sub{font-size:13px;color:#64748b;margin:6px 0 18px}
.login-form{text-align:left}
.login-form label{display:block;font-size:13px;font-weight:600;color:#0f172a;margin:14px 0 6px}
.login-form input,.login-form select{width:100%;padding:12px 14px;border:1px solid #dbe3ee;border-radius:12px;background:#f8fafc;font-size:14px}
.login-form .senha{position:relative}
.login-form .senha input{padding-right:46px}
.login-form .senha button{position:absolute;right:8px;top:50%;transform:translateY(-50%);background:transparent;border:0;color:#475569;padding:6px;box-shadow:none;cursor:pointer}
.login-form .senha button .svg{width:18px;height:18px}
.login-form .entrar{width:100%;margin-top:18px;padding:12px;border-radius:999px;background:var(--brand);color:#fff;border:0;font-weight:700;font-size:15px;cursor:pointer}
.link-acao{background:none;border:0;color:var(--brand);font-size:14px;margin-top:14px;cursor:pointer;box-shadow:none}
.login-ou{display:flex;align-items:center;gap:12px;margin:16px 0;color:#94a3b8;font-size:12px}
.login-ou:before,.login-ou:after{content:"";flex:1;height:1px;background:#e5eaf2}
.btn-aluno{display:flex;align-items:center;justify-content:center;gap:10px;padding:12px;border:1px solid #dbe3ee;border-radius:12px;background:#f8fafc;color:#0f172a;font-weight:700;text-decoration:none}
.btn-aluno .svg{width:18px;height:18px}
.login-rodape{font-size:12px;color:#64748b;margin-top:18px}
.voltar-login{display:block;margin-top:14px;font-size:13px;color:var(--brand);text-decoration:none}
.aviso-login{background:#eff6ff;color:#1e40af;border-radius:10px;padding:10px 12px;font-size:13px;margin:0 0 6px;text-align:left}
.acesso-demo{text-align:left;margin-top:14px}
.recup-nota{font-size:12px;color:#64748b;margin-top:10px}
"""


def _doc(titulo, corpo):
    return (f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<meta name="description" content="Diário de classe digital de {e(NOME)}">'
            f'<title>{e(titulo)} · {e(NOME)}</title><style>{CSS_TEMA}{CSS_PORTAL}</style></head>'
            f'<body>{corpo}</body></html>')


AVISO_DEMO_RODAPE = (" Ambiente de demonstração — nomes, CPFs, alunos e notas são dados de exemplo."
                     if config.MODO_DEMO else "")

MODULOS = [
    ("Diário de Classe", "Registro de aulas, conteúdo ministrado e frequência dos alunos."),
    ("Planejamento", "Planos de aula com as competências da BNCC e revisão pela coordenação."),
    ("Avaliações e notas", "Avaliações, lançamento de notas e resultado final por turma."),
    ("Boletim", "Situação de cada aluno por disciplina, com frequência e médias."),
    ("Calendário", "Dias letivos, feriados, períodos do ano e eventos da escola."),
    ("Comunicados", "Comunicados oficiais da escola."),
]


def pagina_inicio():
    linhas = "".join(f"<tr><td><b>{e(t)}</b></td><td>{e(d)}</td></tr>" for t, d in MODULOS)
    return _doc("Início", f"""
<header class="site-topo"><div class="site-marca"><img class="logo-img" src="/assets/logo-escola.png" alt=""><div><b>{e(NOME)}</b><small>{e(config.MUNICIPIO)}</small></div></div>
<a class="btn" href="/login">Entrar</a></header>
<main class="site-main">
  <h1>Diário de Classe</h1>
  <p class="site-resumo">Sistema de registro escolar da {e(NOME)} para professores, coordenação e gestão.
  Ano letivo {config.ANO_LETIVO}.</p>
  <a class="btn" href="/login">Acessar o sistema</a>
  <h2>Módulos</h2>
  <table class="tabela-site"><tr><th>Módulo</th><th>Descrição</th></tr>{linhas}</table>
</main>
<footer class="site-rodape" id="contato"><span>Dúvidas ou problemas de acesso: procure a gestão da escola.{e(AVISO_DEMO_RODAPE)}</span></footer>""")


def demos_html(_escolas):
    return "".join(f'<a href="/acesso-demo/{c}">{e(r)}</a>' for c, *_, r in paginas.LOGIN_DEMO)


def _aviso_login(erro="", aviso=""):
    if erro:
        return f'<p class="erro">{e(erro)}</p>'
    if aviso:
        return f'<p class="aviso-login">{e(aviso)}</p>'
    return ""


def _cartao_login(corpo_form, titulo, sub, extra="", erro="", aviso=""):
    return f"""<div class="login-pagina"><div class="login-card">
      <img class="login-logo-img" src="/assets/logo-escola.png" alt="Logo da escola">
      <h1>{titulo}</h1><p class="login-sub">{sub}</p>
      {_aviso_login(erro, aviso)}
      {corpo_form}{extra}
    </div></div>"""


def pagina_login(escolas_lista, slug_sel="", erro="", aviso=""):
    tag_demo = ('<span class="demo-aviso">Ambiente de demonstração</span>' if config.MODO_DEMO else "")
    bloco_demo = ""
    if config.MODO_DEMO:
        bloco_demo = (f"<details class='acesso-demo'><summary>Acesso de demonstração (dados fictícios)</summary>{demos_html(escolas_lista)}"
                      '<p style="margin-top:10px">Senhas: prof123 (professores) · coord123 (coordenação) · admin123 (gestora)</p></details>')
    slug_sel = slug_sel or config.ESCOLA_SLUG
    escolha = ""
    if len(escolas_lista) > 1:
        opcoes = "".join(f'<option value="{e(x["slug"])}"{" selected" if x["slug"] == slug_sel else ""}>{e(x["nome"])}</option>'
                         for x in escolas_lista)
        escolha = f'<label for="escola">Escola</label><select id="escola" name="escola_slug">{opcoes}</select>'
    else:
        escolha = f'<input type="hidden" name="escola_slug" value="{e(slug_sel)}">'
    corpo = f"""{tag_demo}<form method="post" action="/login" class="login-form">
      {escolha}
      <label for="cpf">CPF</label><input id="cpf" name="cpf" inputmode="numeric" maxlength="14" placeholder="000.000.000-00" autocomplete="username" required>
      <label for="senha">Senha</label>
      <div class="senha"><input id="senha" name="senha" type="password" autocomplete="current-password" required>
        <button type="button" id="ver" aria-label="Mostrar senha">{ICONES["olho"]}</button></div>
      <button class="entrar" type="submit">Entrar</button>
    </form>
    <button type="button" class="link-acao" onclick="document.getElementById('recuperar').showModal()">Esqueci minha senha</button>
    <div class="login-ou"><span>ou</span></div>
    <a class="btn-aluno" href="/login/aluno">{ICONES["escolas"]} Sou Aluno</a>
    <p class="login-rodape">Problemas para acessar? Entre em contato com a gestão da escola.</p>
    {bloco_demo}
    <dialog class="hor-modal" id="recuperar"><div class="hor-head"><b>Recuperar senha</b>
      <button type="button" class="hor-x" aria-label="Fechar" onclick="this.closest('dialog').close()">×</button></div>
      <form method="post" action="/login/recuperar" class="reg-form">
        <p class="sub">Digite seu CPF. A coordenação da escola recebe o pedido e redefine o seu acesso.</p>
        <label for="cpf-rec">CPF</label><input id="cpf-rec" name="cpf" inputmode="numeric" maxlength="14" placeholder="000.000.000-00" required>
        <p class="sub recup-nota">Importante: nesta versão o pedido é registrado na secretaria da escola; o e-mail de recuperação ainda não é enviado automaticamente.</p>
        <div class="hor-foot"><button type="button" class="btn btn-sec" onclick="this.closest('dialog').close()">Cancelar</button>
        <button type="submit" class="btn" id="enviar-rec" disabled>Enviar</button></div>
      </form></dialog>
    <script>
    (function(){{
      var c=document.getElementById('cpf'),s=document.getElementById('senha'),v=document.getElementById('ver');
      function mascara(el){{el.value=el.value.replace(/\\D/g,'').slice(0,11).replace(/(\\d{{3}})(\\d)/,'$1.$2').replace(/(\\d{{3}})(\\d)/,'$1.$2').replace(/(\\d{{3}})(\\d{{1,2}})$/,'$1-$2')}}
      c.oninput=function(){{mascara(c)}};
      var r=document.getElementById('cpf-rec'),b=document.getElementById('enviar-rec');
      r.oninput=function(){{mascara(r);b.disabled=r.value.replace(/\\D/g,'').length!==11}};
      v.onclick=function(){{var o=s.type==='password';s.type=o?'text':'password';v.setAttribute('aria-label',o?'Ocultar senha':'Mostrar senha')}};
    }})();
    </script>"""
    return _doc("Entrar", _cartao_login(corpo, "Entrar", f"{e(NOME)} · {e(config.MUNICIPIO)}", erro=erro, aviso=aviso))


def pagina_login_aluno(erro="", aviso=""):
    corpo = """<form method="post" action="/login/aluno" class="login-form">
      <label for="matricula">Número de matrícula</label><input id="matricula" name="matricula" placeholder="2027.000001" required>
      <label for="nasc">Data de nascimento</label><input id="nasc" name="nascimento" type="date" required>
      <button class="entrar" type="submit">Entrar</button></form>
      <a class="voltar-login" href="/login">Voltar ao login</a>
      <p class="login-rodape">Problemas para acessar? Entre em contato com a sua escola.</p>"""
    return _doc("Acesso do aluno", _cartao_login(corpo, "Acesso do Aluno", "Entre com seu número de matrícula e data de nascimento",
                                                 erro=erro, aviso=aviso))
