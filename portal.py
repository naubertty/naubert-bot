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
body{background:var(--bg);min-height:100vh}
.topbar{position:sticky;top:0;z-index:10;display:flex;align-items:center;gap:18px;max-width:1180px;margin:0 auto;padding:16px 24px;backdrop-filter:saturate(1.4) blur(12px);-webkit-backdrop-filter:saturate(1.4) blur(12px);background:rgba(245,247,251,.8)}
.marca{display:flex;align-items:center;gap:12px;margin-right:auto;font-weight:800;color:var(--ink);text-decoration:none}
.marca small{display:block;font-weight:500;color:var(--muted);font-size:12px}
.logo-icone{width:40px;height:40px;border-radius:12px;background:linear-gradient(135deg,#818cf8,#4f46e5);display:flex;align-items:center;justify-content:center;color:#fff;box-shadow:0 6px 16px rgba(79,70,229,.35);flex-shrink:0}
.logo-icone .svg{width:21px;height:21px}
.topbar a.link{color:var(--ink-2);font-size:14px;font-weight:600;text-decoration:none;padding:8px 6px}
.topbar a.link:hover{color:var(--brand)}
.btn-grande{display:inline-flex;align-items:center;gap:8px;background:linear-gradient(135deg,#4f46e5,#6d5dfc);color:#fff!important;padding:11px 20px;border-radius:12px;font-weight:700;font-size:14.5px;text-decoration:none;box-shadow:0 8px 20px rgba(79,70,229,.3);transition:transform .2s var(--ease),box-shadow .2s}
.btn-grande:hover{transform:translateY(-2px);box-shadow:0 12px 26px rgba(79,70,229,.35);text-decoration:none}
.heroi{max-width:1180px;margin:0 auto;padding:40px 24px 10px;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}
.selo-pill{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 14px 6px 8px;font-size:13px;font-weight:600;color:var(--ink-2);box-shadow:var(--sh)}
.selo-pill i{width:8px;height:8px;border-radius:50%;background:#22c55e;box-shadow:0 0 0 4px rgba(34,197,94,.18)}
.heroi h1{font-size:44px;line-height:1.1;font-weight:850;letter-spacing:-.025em;margin:18px 0 14px;color:var(--ink)}
.heroi h1 span{background:linear-gradient(90deg,#4f46e5,#0ea5e9);-webkit-background-clip:text;background-clip:text;color:transparent}
.heroi p.lema{font-size:17px;color:var(--ink-2);max-width:560px;line-height:1.6}
.acoes-hero{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.acoes-hero .btn-sec{padding:11px 18px}
.provas{display:flex;gap:18px;flex-wrap:wrap;margin-top:26px;font-size:13.5px;color:var(--muted)}
.provas span::before{content:"✓ ";color:var(--ok);font-weight:800}
.painel{background:#fff;border:1px solid var(--line);border-radius:22px;box-shadow:0 24px 60px rgba(79,70,229,.14);padding:22px;position:relative;animation:subir .7s var(--ease) backwards .15s}
.painel-topo{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.painel-topo b{font-size:15px}
.painel-linha{display:flex;align-items:center;gap:12px;padding:12px;border-radius:14px;background:#f8faff;margin-bottom:10px;border:1px solid #eef2ff}
.painel-linha .icone{width:38px;height:38px;border-radius:11px;font-size:18px}
.painel-linha b{font-size:14px;display:block}.painel-linha small{font-size:12px}
.painel-linha .tag{margin-left:auto}
.painel-flutua{position:absolute;right:-14px;bottom:-16px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 16px;box-shadow:var(--sh-h);font-size:13px;animation:flutuar 4s ease-in-out infinite}
.painel-flutua b{font-size:20px;color:var(--ok);display:block}
@keyframes flutuar{50%{transform:translateY(-8px)}}
.faixa-modulos{max-width:1180px;margin:0 auto;padding:44px 24px 10px}
.faixa-modulos h2{font-size:26px;text-align:center;margin-bottom:6px}
.faixa-modulos .sub{text-align:center;font-size:15px;margin-bottom:26px}
.modulos{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.modulo{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:22px;box-shadow:var(--sh);transition:transform .25s var(--ease),box-shadow .25s,border-color .25s}
.modulo:hover{transform:translateY(-4px);box-shadow:var(--sh-h);border-color:var(--brand-l)}
.modulo .icone{margin-bottom:12px}
.modulo h3{font-size:16px;color:var(--ink)}
.modulo p{color:var(--muted);font-size:14px;line-height:1.55;margin-top:6px}
.rodape-site{max-width:1180px;margin:40px auto 0;padding:26px 24px;border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;color:var(--muted);font-size:13px}
.rodape-site p{line-height:1.6}
@media(max-width:900px){.heroi{grid-template-columns:1fr;padding-top:24px}.heroi h1{font-size:34px}.painel-flutua{display:none}}
/* ---- entrada ---- */
.entrada{min-height:100vh;display:grid;grid-template-columns:1fr 1fr}
.entrada-arte{background:linear-gradient(150deg,#1b2456,#4f46e5 60%,#0ea5e9);color:#fff;padding:48px;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden}
.entrada-arte::before{content:"";position:absolute;width:420px;height:420px;border-radius:50%;background:rgba(255,255,255,.08);right:-140px;top:-120px}
.entrada-arte::after{content:"";position:absolute;width:300px;height:300px;border-radius:50%;background:rgba(255,255,255,.07);left:-120px;bottom:-100px}
.entrada-arte>*{position:relative;z-index:1}
.entrada-arte h1{font-size:34px;line-height:1.15;letter-spacing:-.02em;max-width:460px}
.entrada-arte p{color:rgba(255,255,255,.85);font-size:15px;margin-top:12px;max-width:440px;line-height:1.6}
.entrada-arte ul{list-style:none;padding:0;margin:26px 0 0;display:grid;gap:12px}
.entrada-arte li{display:flex;gap:12px;align-items:center;font-size:14.5px;color:#e0e7ff}
.entrada-arte li .icone{background:rgba(255,255,255,.18);color:#fff;width:36px;height:36px;border-radius:10px}
.entrada-form{display:flex;align-items:center;justify-content:center;padding:36px 24px;background:var(--bg)}
.cartao{width:min(420px,100%);background:#fff;border:1px solid var(--line);border-radius:22px;padding:34px 30px;box-shadow:0 20px 50px rgba(15,23,42,.08);animation:subir .6s var(--ease) backwards}
.cartao .logo-icone{margin-bottom:16px}
.cartao h2{font-size:24px;letter-spacing:-.01em}
.cartao .sub{font-size:14px;margin-bottom:6px}
.cartao label{display:block;margin:16px 0 6px}
.cartao .entrar{width:100%;margin-top:22px;padding:13px;font-size:15px;border-radius:12px}
.senha{position:relative}
.senha input{padding-right:70px}
.senha button{position:absolute;right:6px;top:50%;transform:translateY(-50%);background:none;color:var(--brand);box-shadow:none;padding:6px 8px;font-size:13px;border:0}
.senha button:hover{background:var(--brand-s);transform:translateY(-50%);box-shadow:none}
.demo-aviso{display:inline-flex;align-items:center;gap:6px;background:var(--warn-s);border:1px solid #fde68a;color:#92400e;border-radius:999px;padding:5px 12px;font-size:12px;font-weight:700;margin-bottom:10px}
details{margin-top:18px;font-size:13.5px;color:var(--muted)}
summary{cursor:pointer;color:var(--brand);font-weight:600;list-style:none}
details a{display:block;margin-top:8px;color:var(--brand);font-weight:600;text-decoration:none}
.voltar{display:block;text-align:center;margin-top:20px;font-size:13.5px;color:var(--muted);text-decoration:none}
.voltar:hover{color:var(--brand)}
@media(max-width:860px){.entrada{grid-template-columns:1fr}.entrada-arte{padding:28px 24px}.entrada-arte h1{font-size:26px}.entrada-arte ul{display:none}}

/* ---- login no layout do print: cartao centralizado ---- */
.login-pagina{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:24px;background:#f5f7fb}
.login-card{width:min(420px,100%);background:#fff;border:1px solid #e5eaf2;border-radius:18px;padding:30px 30px 24px;box-shadow:0 18px 40px rgba(15,23,42,.08);text-align:center}
.login-logo{width:56px;height:56px;border-radius:14px;background:#e8f1fb;color:#0876ce;display:inline-flex;align-items:center;justify-content:center;margin-bottom:14px}
.login-logo .svg{width:26px;height:26px}
.login-card h1{font-size:22px;color:#0f172a;margin:0}
.login-sub{font-size:13px;color:#64748b;margin:6px 0 18px}
.login-form{text-align:left}
.login-form label{display:block;font-size:13px;font-weight:600;color:#0f172a;margin:14px 0 6px}
.login-form input,.login-form select{width:100%;padding:12px 14px;border:1px solid #dbe3ee;border-radius:12px;background:#f8fafc;font-size:14px}
.login-form .senha{position:relative}
.login-form .senha input{padding-right:46px}
.login-form .senha button{position:absolute;right:8px;top:50%;transform:translateY(-50%);background:transparent;border:0;color:#475569;padding:6px;box-shadow:none;cursor:pointer}
.login-form .senha button .svg{width:18px;height:18px}
.login-form .entrar{width:100%;margin-top:18px;padding:12px;border-radius:999px;background:#3b9ddd;color:#fff;border:0;font-weight:700;font-size:15px;cursor:pointer}
.link-acao{background:none;border:0;color:#2b8bd6;font-size:14px;margin-top:14px;cursor:pointer;box-shadow:none}
.login-ou{display:flex;align-items:center;gap:12px;margin:16px 0;color:#94a3b8;font-size:12px}
.login-ou:before,.login-ou:after{content:"";flex:1;height:1px;background:#e5eaf2}
.btn-aluno{display:flex;align-items:center;justify-content:center;gap:10px;padding:12px;border:1px solid #dbe3ee;border-radius:12px;background:#f8fafc;color:#0f172a;font-weight:700;text-decoration:none}
.btn-aluno .svg{width:18px;height:18px}
.login-rodape{font-size:12px;color:#64748b;margin-top:18px}
.voltar-login{display:block;margin-top:14px;font-size:13px;color:#2b8bd6;text-decoration:none}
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
    ("diario", "Diário de classe", "Frequência, faltas justificadas e conteúdo ministrado em cada aula."),
    ("planejamento", "Planejamento", "Planos de aula alinhados à BNCC, com revisão da coordenação."),
    ("avaliacoes", "Avaliações e notas", "Provas, trabalhos, médias e lançamento de notas por turma."),
    ("boletim", "Boletim", "Situação de cada aluno, com frequência e alertas antes do fim do bimestre."),
    ("calendario", "Calendário", "Períodos letivos, eventos, feriados e aulas registradas."),
    ("comunicados", "Comunicados", "Avisos e ofícios da escola em um só lugar."),
]


def pagina_inicio():
    modulos = "".join(
        f'<div class="modulo"><span class="icone">{ICONES[i]}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>'
        for i, t, d in MODULOS)
    return _doc("Início", f"""
<header class="topbar"><a class="marca" href="/"><span class="logo-icone">{ICONES["diario"]}</span>
<span>{e(NOME)}<small>Diário de Classe Digital</small></span></a>
<a class="link" href="#modulos">Módulos</a><a class="link" href="#contato">Contato</a>
<a class="btn-grande" href="/login">Entrar {ICONES["sair"].replace('class="svg"', 'class="svg" style="transform:rotate(180deg)"')}</a></header>
<section class="heroi"><div>
  <span class="selo-pill"><i></i>Ano letivo {config.ANO_LETIVO} · {e(config.MUNICIPIO)}</span>
  <h1>O diário da sua escola, <span>simples de usar.</span></h1>
  <p class="lema">Frequência, conteúdo das aulas, planos de aula, notas e boletim em um só lugar,
  para professores, coordenação e gestão. Menos planilhas, mais tempo para ensinar.</p>
  <div class="acoes-hero"><a class="btn-grande" href="/login">Acessar o sistema</a>
  <a class="btn btn-sec" href="#modulos">Conhecer os módulos</a></div>
  <div class="provas"><span>Dados isolados por escola</span><span>Acesso protegido</span><span>Funciona no celular</span></div>
</div>
<div class="painel" aria-hidden="true">
  <div class="painel-topo"><b>Hoje na escola</b><span class="tag">Em dia</span></div>
  <small style="display:block;margin:-6px 0 10px">Exemplo ilustrativo</small>
  <div class="painel-linha"><span class="icone">{ICONES["diario"]}</span><div><b>Diário registrado</b><small>Turma 6º A · Matemática</small></div><span class="tag">Salvo</span></div>
  <div class="painel-linha"><span class="icone">{ICONES["planejamento"]}</span><div><b>Plano enviado</b><small>Aguardando revisão da coordenação</small></div><span class="tag tag-amarela">Revisão</span></div>
  <div class="painel-linha"><span class="icone">{ICONES["avaliacoes"]}</span><div><b>Notas da prova</b><small>Média da turma atualizada</small></div><span class="tag tag-azul">Média</span></div>
  <div class="painel-flutua"><b>95%</b>frequência média</div>
</div></section>
<section class="faixa-modulos" id="modulos"><h2>Tudo o que a escola precisa</h2>
<p class="sub">Módulos pensados para a rotina da sala de aula e da secretaria.</p>
<div class="modulos">{modulos}</div></section>
<footer class="rodape-site" id="contato"><div><b style="color:var(--ink)">{e(NOME)}</b><p>Dúvidas ou problemas de acesso: procure a gestão da escola.{e(AVISO_DEMO_RODAPE)}</p></div>
<a class="btn btn-sec" href="/login">Entrar no sistema</a></footer>""")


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
      <div class="login-logo">{ICONES["diario"]}</div>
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
    return _doc("Entrar", _cartao_login(corpo, "Professor Online", f"{e(NOME)} · {e(config.MUNICIPIO)}", erro=erro, aviso=aviso))


def pagina_login_aluno(erro="", aviso=""):
    corpo = """<form method="post" action="/login/aluno" class="login-form">
      <label for="matricula">Número de matrícula</label><input id="matricula" name="matricula" placeholder="2027.000001" required>
      <label for="nasc">Data de nascimento</label><input id="nasc" name="nascimento" type="date" required>
      <button class="entrar" type="submit">Entrar</button></form>
      <a class="voltar-login" href="/login">← Voltar ao login</a>
      <p class="login-rodape">Problemas para acessar? Entre em contato com a sua escola.</p>"""
    return _doc("Acesso do aluno", _cartao_login(corpo, "Acesso do Aluno", "Entre com seu número de matrícula e data de nascimento",
                                                 erro=erro, aviso=aviso))
