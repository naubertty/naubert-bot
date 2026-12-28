"""Pagina inicial publica e login da Escola Paroquial Padre Pio.

Fica fora do `paginas.py` (area logada) para a raiz do site (`/`) mostrar a
pagina institucional da escola sem exigir sessao, e o `/login` usar um
cartao simples no mesmo padrao visual do restante do sistema.
"""
import config
import paginas
from paginas import e
from tema import ICONES

NOME = config.NOME_ESCOLA
SIGLA = "".join(p[0] for p in NOME.split()[:2]).upper() or "ES"

CSS = """
*{box-sizing:border-box;margin:0;padding:0;font-family:'Segoe UI',system-ui,-apple-system,Roboto,sans-serif}
html{scroll-behavior:smooth}body{background:#f8f9fb;color:#17233b}a{text-decoration:none;color:#1769b5}
header,section,footer{max-width:1100px;margin:auto;padding:16px 20px;text-align:center}
header{display:flex;align-items:center;gap:18px;flex-wrap:wrap;text-align:left}header .marca{margin-right:auto;font-weight:800;color:#102a4c}
header small{display:block;color:#64748b;font-weight:400}header a{color:#52627a;font-size:14px}
.btn,button.entrar{display:inline-block;background:#1769b5;color:#fff!important;border:0;border-radius:8px;padding:12px 26px;font-size:15px;font-weight:700;cursor:pointer}
.btn:hover,.entrar:hover{background:#0f4c87}
.faixa{display:flex;align-items:center;gap:24px;text-align:left;max-width:700px;margin:34px auto;padding:28px 30px;border-radius:12px;color:#fff;background:#0f4c87;box-shadow:0 1px 3px rgba(23,50,80,.12)}
.selo{width:88px;height:88px;flex-shrink:0;border-radius:10px;background:#fff;color:#0f4c87;display:flex;align-items:center;justify-content:center;font-size:29px;font-weight:900}
.faixa h1{font-size:27px;line-height:1.25}.faixa p{opacity:.88;margin-top:4px}
.lema{font-size:18px;line-height:1.6;color:#52627a;max-width:660px;margin:0 auto 30px}
.pilulas{display:flex;justify-content:center;gap:10px;flex-wrap:wrap;margin-top:32px}
.pilulas span{background:#fff;border:1px solid #dbe7f3;border-radius:999px;padding:10px 20px;font-size:14px;color:#52627a}
.modulos{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px;margin-top:24px;text-align:left}
.modulos div{background:#fff;border:1px solid #dbe7f3;border-radius:10px;padding:22px;box-shadow:0 1px 3px rgba(23,50,80,.05)}
.modulos div:hover{border-color:#9fd0ff}
.modulos h3{color:#102a4c;font-size:16px}.modulos p{color:#64748b;margin-top:6px;font-size:14px;line-height:1.55}
.modulos .svg{width:26px;height:26px;margin-bottom:10px;color:#1769b5}
h2{font-size:26px;color:#17324e;margin-top:38px}
footer p{color:#7b8aa0;font-size:13px;line-height:1.7}
.centro{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px}
.cartao{width:min(430px,100%);background:#fff;border:1px solid #dbe7f3;border-radius:12px;padding:26px;box-shadow:0 1px 3px rgba(23,50,80,.08);text-align:center}
.cartao .selo{margin:0 auto 14px;background:#e3f1ff;width:72px;height:72px;font-size:24px}
.cartao h1{color:#102a4c;font-size:24px}.cartao .sub{color:#64748b;margin:8px 0 14px;font-size:14px;line-height:1.6}
.demo-aviso{display:inline-block;background:#fffbeb;border:1px solid #fcd34d;color:#92400e;border-radius:999px;padding:5px 12px;font-size:12px;font-weight:700;margin-bottom:12px}
label{display:block;text-align:left;margin:14px 0 6px;font-size:14px;font-weight:600}
input,select{width:100%;padding:11px 12px;border:1px solid #cfdce9;border-radius:8px;background:#fff;font-size:15px;color:#17233b}
.senha{position:relative}.senha button{position:absolute;right:6px;top:6px;border:0;background:none;padding:6px 8px;cursor:pointer;color:#0f4c87;font-size:13px;font-weight:600}
.entrar{width:100%;margin-top:18px}details{margin-top:16px;font-size:14px;color:#64748b;text-align:left}summary{cursor:pointer;color:#1769b5;font-weight:600}
details a{display:block;margin-top:8px;line-height:1.5}.erro{background:#fee2e2;color:#991b1b;padding:10px 12px;border-radius:8px;font-size:14px;text-align:left}
@media(max-width:560px){.faixa{flex-direction:column;text-align:center}}
"""


def _doc(titulo, corpo):
    return (f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{e(titulo)} · {NOME}</title><style>{CSS}</style></head><body>{corpo}</body></html>')


AVISO_DEMO_RODAPE = (" Ambiente de demonstração — nomes, CPFs, alunos e notas são dados de exemplo."
                     if config.MODO_DEMO else "")


def pagina_inicio():
    modulos = "".join(f"<div>{ICONES[i]}<h3>{t}</h3><p>{d}</p></div>" for i, t, d in [
        ("diario", "Diário de classe", "Frequência, faltas justificadas e conteúdo ministrado de cada aula."),
        ("planejamento", "Planejamento", "Planos de aula alinhados à BNCC, com correção da coordenação."),
        ("avaliacoes", "Avaliações", "Provas, trabalhos, notas, médias e boletim."),
        ("calendario", "Calendário", "Períodos letivos, eventos, feriados e aulas registradas."),
        ("comunicados", "Comunicados", "Avisos e ofícios da escola em um só lugar."),
        ("turmas", "Turmas", "Alunos e turmas de cada professor.")])
    pilulas = "".join(f"<span>{x}</span>" for x in ("Gestão", "Secretaria", "Coordenação", "Professor", "Alunos e famílias"))
    return _doc("Início", f"""<header><div class="marca">{NOME}<small>Diário de Classe Digital</small></div>
<a href="#modulos">Módulos</a><a href="#contato">Contato</a><a class="btn" href="/login">Entrar</a></header>
<section><div class="faixa"><div class="selo">{SIGLA}</div><div><h1>{NOME}</h1><p>Diário de Classe Digital</p></div></div>
<p class="lema">Diário de classe digital para a rotina da escola: planejamento, frequência, conteúdo das aulas, notas e boletim conectados para gestão, coordenação, professores, alunos e famílias.</p>
<a class="btn" href="/login">Acessar o sistema</a><div class="pilulas">{pilulas}</div></section>
<section id="modulos"><h2>Módulos do sistema</h2><div class="modulos">{modulos}</div></section>
<footer id="contato"><p>Dúvidas ou problemas de acesso: procure a gestão da escola.{AVISO_DEMO_RODAPE}</p></footer>""")


def demos_html(_escolas):
    return "".join(f'<a href="/login-demo/{c}">{e(r)}</a>' for c, *_, r in paginas.LOGIN_DEMO)


def pagina_login(escolas_lista, slug_sel="", erro=""):
    tag_demo = '<span class="demo-aviso">Ambiente fictício de demonstração</span>' if config.MODO_DEMO else ""
    bloco_demo = ""
    if config.MODO_DEMO:
        bloco_demo = ("<details><summary>Acesso de demonstração (dados fictícios)</summary>" + demos_html(escolas_lista)
                      + '<p style="margin-top:10px">Senhas: prof123 (professores) · coord123 (coordenação) · admin123 (gestora)</p></details>')
    slug_sel = slug_sel or config.ESCOLA_SLUG
    opcoes = "".join(f'<option value="{e(x["slug"])}"{" selected" if x["slug"] == slug_sel else ""}>{e(x["nome"])}</option>' for x in escolas_lista)
    demos = "".join(f'<a href="/login-demo/{c}">{e(r)}</a>' for c, *_, r in paginas.LOGIN_DEMO)
    aviso = f'<p class="erro">{e(erro)}</p>' if erro else ""
    return _doc("Entrar", f"""<div class="centro"><div class="cartao"><div class="selo">{SIGLA}</div><h1>Diário de Classe</h1>
<p class="sub">{NOME}</p>{tag_demo}{aviso}<form method="post" action="/login">
<label for="escola">Escola</label><select id="escola" name="escola_slug">{opcoes}</select>
<label for="cpf">CPF</label><input id="cpf" name="cpf" inputmode="numeric" maxlength="14" placeholder="000.000.000-00" required>
<label for="senha">Senha</label><div class="senha"><input id="senha" name="senha" type="password" required><button type="button" id="ver">Mostrar</button></div>
<button class="entrar">Entrar</button></form>
<details><summary>Esqueci minha senha</summary>Peça à gestão da escola para redefinir.</details>
{bloco_demo}
<p class="sub" style="margin-top:16px"><a href="/">Voltar ao início</a></p></div></div>
<script>var c=document.getElementById('cpf'),s=document.getElementById('senha'),v=document.getElementById('ver');
c.oninput=function(){{c.value=c.value.replace(/\\D/g,'').slice(0,11).replace(/(\\d{{3}})(\\d)/,'$1.$2').replace(/(\\d{{3}})(\\d)/,'$1.$2').replace(/(\\d{{3}})(\\d{{1,2}})$/,'$1-$2')}};
v.onclick=function(){{var o=s.type==='password';s.type=o?'text':'password';v.textContent=o?'Ocultar':'Mostrar'}};</script>""")
