"""Professor Online (clone multi-escola) — servidor em Python puro (sem dependencias).

Como as escolas trabalham simultaneamente num sistema so:
  1. Cada escola e uma linha em `escolas` (slug proprio).
  2. A escola da sessao e resolvida no servidor, nesta ordem:
     caminho /e/<slug>/...  >  subdominio <slug>.dominio  >  escola do login.
  3. Toda consulta filtra por esse escola_id (ver db.py).
Logo: cada escola da rede (ex.: escola-a.seusite.com, escola-b.seusite.com) pode
apontar para ESTE servidor; e a mesma maquina/base atende as duas ao mesmo tempo.

Rodar:  python3 app.py        (PORTA via variavel PORT, padrao 8000)
"""
import json
import mimetypes
import os
import re
import secrets
import threading
import time
import urllib.parse
from datetime import date, datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import config
import cadastro_paginas
import leitor_alunos
import db
import paginas
import portal

# Protecao contra forca bruta de senha (em memoria: zera ao reiniciar o servidor).
_LOCK_FALHAS = threading.Lock()
_FALHAS = {}
LIMITE_FALHAS_CPF = 5
LIMITE_FALHAS_IP = 30
JANELA_FALHAS = 15 * 60


def _muitas_falhas(chave, limite):
    agora = time.time()
    with _LOCK_FALHAS:
        recentes = [t for t in _FALHAS.get(chave, []) if agora - t < JANELA_FALHAS]
        _FALHAS[chave] = recentes
        return len(recentes) >= limite


def _registrar_falha(chave):
    with _LOCK_FALHAS:
        _FALHAS.setdefault(chave, []).append(time.time())


def _limpar_falhas(chave):
    with _LOCK_FALHAS:
        _FALHAS.pop(chave, None)



def slug_do_host(host, conn):
    rotulo = (host or "").split(":")[0].split(".")[0]
    if rotulo and rotulo not in ("localhost",):
        return db.escola_por_slug(conn, rotulo)
    return None


def pasta_anexos(escola_id):
    """Anexos de planos ficam ao lado do banco (pasta data/, fora do Git)."""
    return os.path.join(os.path.dirname(db.DB_PATH), "anexos", str(escola_id))


CADASTRO_ROTAS = {"professores/salvar", "disciplinas/cadastrar", "disciplinas/excluir", "quadro/salvar", "quadro/excluir",
                  "turmas/salvar", "turmas/excluir", "alunos/ficha", "alunos/salvar", "alunos/excluir", "disciplinas/salvar",
                  "disciplinas/remover", "aulas/salvar", "aulas/excluir",
                  "horarios/salvar", "horarios/excluir"}


def _post_cadastro(h, conn, sessao, eid, prefixo, rota, form):
    """Cadastros e correcoes: turmas, alunos, disciplinas por turma e aulas registradas."""
    gestor = sessao["papel"] in ("coordenador", "gestor")
    uid = sessao["uid"]

    def volta(caminho, msg):
        sep = "&" if "?" in caminho else "?"
        return h._redirect(f"{prefixo}{caminho}{sep}msg=" + urllib.parse.quote(msg))

    if rota == "professores/salvar":
        if not gestor:
            return h._enviar("Apenas a coordenação cadastra professores.", status=403)
        uid_f = int(form.get("usuario_id") or 0)
        uid_p, erro = db.salvar_professor(conn, eid, form)
        if erro:
            return volta(f"/professores/{uid_f}" if uid_f else "/professores", erro)
        db.auditar(conn, eid, uid, "professor salvo", f"professor {uid_p}: {form.get('nome', '')}")
        return volta(f"/professores/{uid_p}", "Ficha do professor salva.")

    if rota == "disciplinas/cadastrar":
        if not gestor:
            return h._enviar("Apenas a coordenação cadastra disciplinas.", status=403)
        did, erro = db.salvar_disciplina(conn, eid, form)
        if erro:
            return volta("/disciplinas", erro)
        db.auditar(conn, eid, uid, "disciplina salva", f"disciplina {did}: {form.get('nome', '')}")
        return volta("/disciplinas", "Disciplina salva.")

    if rota == "disciplinas/excluir":
        if not gestor:
            return h._enviar("Apenas a coordenação exclui disciplinas.", status=403)
        ok_d, msg_d = db.excluir_disciplina(conn, eid, int(form.get("disciplina_id") or 0))
        if ok_d:
            db.auditar(conn, eid, uid, "disciplina excluída", f"disciplina {form.get('disciplina_id')}")
        return volta("/disciplinas", msg_d)

    if rota == "quadro/salvar":
        if not gestor:
            return h._enviar("Apenas a coordenação monta o quadro de aulas.", status=403)
        aid_q, erro = db.salvar_aula(conn, eid, form)
        if erro:
            return volta("/aulas", erro)
        db.auditar(conn, eid, uid, "aula do quadro salva", f"aula {aid_q} da turma {form.get('turma_id')}")
        return volta("/aulas", "Aula salva no quadro.")

    if rota == "quadro/excluir":
        if not gestor:
            return h._enviar("Apenas a coordenação exclui aulas do quadro.", status=403)
        ok_q, msg_q = db.excluir_aula_quadro(conn, eid, int(form.get("aula_id") or 0))
        if ok_q:
            db.auditar(conn, eid, uid, "aula do quadro excluída", f"aula {form.get('aula_id')}")
        return volta("/aulas", msg_q)

    if rota == "alunos/ficha":
        if not gestor:
            return h._enviar("Apenas a coordenação cadastra ou altera alunos.", status=403)
        aluno_form = int(form.get("aluno_id") or 0)
        aid, erro = db.salvar_aluno(conn, eid, form)
        if erro:
            destino = f"/alunos/{aluno_form}" if aluno_form else "/alunos"
            return h._redirect(f"{prefixo}{destino}?erro=" + urllib.parse.quote(erro))
        db.auditar(conn, eid, uid, "aluno salvo", f"aluno {aid}: {form.get('nome', '')}")
        return h._redirect(f"{prefixo}/alunos/{aid}?msg=" + urllib.parse.quote("Ficha salva."))

    if rota == "turmas/excluir":
        if not gestor:
            return h._enviar("Apenas a coordenação exclui turmas.", status=403)
        tid_x = int(form.get("turma_id") or 0)
        ok_t, msg_t = db.excluir_turma(conn, eid, tid_x)
        if ok_t:
            db.auditar(conn, eid, uid, "turma excluída", f"turma {tid_x}")
            return volta("/turmas", msg_t)
        return volta(f"/turmas/{tid_x}", msg_t)

    if rota == "turmas/salvar":
        if not gestor:
            return h._enviar("Apenas a coordenação cadastra turmas.", status=403)
        tid, erro = db.salvar_turma(conn, eid, form)
        if erro:
            return volta("/turmas" if not form.get("turma_id") else f"/turmas/{form.get('turma_id')}", erro)
        db.auditar(conn, eid, uid, "turma salva", f"turma {tid}: {form.get('nome', '')}")
        return volta(f"/turmas/{tid}", "Turma salva.")

    if rota in ("horarios/salvar", "horarios/excluir"):
        turma_id = int(form.get("turma_id") or 0)
        if not db.turma(conn, eid, turma_id):
            return volta("/turmas", "Turma não encontrada nesta escola.")
        if not gestor:
            return volta(f"/turmas/{turma_id}", "Apenas a coordenação monta o horário das turmas.")
        if rota == "horarios/salvar":
            ok, msg = db.salvar_horario(conn, eid, form)
        else:
            ok, msg = db.excluir_horario(conn, eid, turma_id, int(form.get("dia") or 0), int(form.get("aula") or 0))
        if ok:
            db.auditar(conn, eid, uid, "horário alterado", f"turma {turma_id}: {rota.split('/')[1]}")
        return volta(f"/turmas/{turma_id}", msg)

    if rota in ("alunos/salvar", "alunos/excluir", "disciplinas/salvar", "disciplinas/remover"):
        turma_id = int(form.get("turma_id") or 0)
        if not db.turma(conn, eid, turma_id):
            return volta("/turmas", "Turma não encontrada nesta escola.")
        if rota.startswith("disciplinas") and not gestor:
            return volta(f"/turmas/{turma_id}", "Apenas a coordenação vincula disciplinas e professores.")
        if not gestor and not db.professor_pode_turma(conn, eid, turma_id, uid):
            return h._enviar("Esta turma não é sua.", status=403)
        if rota == "alunos/salvar":
            aid, erro = db.salvar_aluno(conn, eid, form)
            if not erro:
                db.auditar(conn, eid, uid, "aluno salvo", f"aluno {aid} na turma {turma_id}")
            return volta(f"/turmas/{turma_id}", erro or "Aluno salvo.")
        if rota == "alunos/excluir":
            ok, msg = db.excluir_aluno(conn, eid, int(form.get("aluno_id") or 0))
            if ok:
                db.auditar(conn, eid, uid, "aluno excluído", f"aluno {form.get('aluno_id')} da turma {turma_id}")
            return volta(f"/turmas/{turma_id}", msg)
        if rota == "disciplinas/salvar":
            ok, msg = db.vincular_disciplina(conn, eid, turma_id, form.get("disciplina", ""), form.get("professor_id"))
            if ok:
                db.auditar(conn, eid, uid, "disciplina vinculada", f"turma {turma_id}: {form.get('disciplina')}")
            return volta(f"/turmas/{turma_id}", msg)
        db.remover_disciplina(conn, eid, turma_id, form.get("disciplina", ""))
        db.auditar(conn, eid, uid, "disciplina removida", f"turma {turma_id}: {form.get('disciplina')}")
        return volta(f"/turmas/{turma_id}", "Disciplina removida da turma.")

    # aulas/salvar e aulas/excluir
    aula = db.aula_por_id(conn, eid, int(form.get("aula_id") or 0))
    if not aula:
        return volta("/diario", "Aula não encontrada nesta escola.")
    if not db.pode_mexer_aula(conn, eid, aula, uid, sessao["papel"]):
        return h._enviar("Você só altera as aulas que registrou.", status=403)
    bloqueio = db.mensagem_bloqueio(conn, eid, data=aula["data"])
    if bloqueio:
        return volta(f"/diario?turma_id={aula['turma_id']}", bloqueio)
    base = f"/diario?turma_id={aula['turma_id']}&data={aula['data']}"
    if rota == "aulas/salvar":
        db.atualizar_aula(conn, eid, aula["id"], form.get("conteudo", ""), form.get("observacoes", ""))
        db.auditar(conn, eid, uid, "aula editada", f"aula {aula['id']} em {aula['data']}")
        return volta(base, "Conteúdo da aula atualizado.")
    db.excluir_aula(conn, eid, aula["id"])
    db.auditar(conn, eid, uid, "aula excluída", f"aula {aula['id']} em {aula['data']}: {aula['disciplina']}")
    return volta(base, "Aula excluída do registro.")


class Handler(BaseHTTPRequestHandler):
    # ---------- utilidades ----------
    def _cookies(self):
        out = {}
        for par in (self.headers.get("Cookie") or "").split(";"):
            if "=" in par:
                k, v = par.strip().split("=", 1)
                out[k] = v
        return out

    def _sessao(self, conn, token_url=None):
        # Sem cookie (bloqueado em iframe cross-site), o token pode vir na URL (?s=...)
        tok = token_url or self._cookies().get("sessao")
        if not tok:
            return None
        row = conn.execute(
            """SELECT s.csrf, s.escola_id, u.id uid, u.nome, u.cpf, u.papel, u.escola_id dono, u.trocar_senha
               FROM sessoes s JOIN usuarios u ON u.id=s.usuario_id WHERE s.token=? AND u.ativo=1""", (tok,)
        ).fetchone()
        return row

    ARQUIVOS_PUBLICOS = {"logo-escola.png": "image/png"}

    def _arquivo_estatico(self, nome):
        """Imagens publicas do sistema (logo da escola). So arquivos da lista."""
        tipo = self.ARQUIVOS_PUBLICOS.get(nome)
        caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", nome)
        if not tipo or not os.path.isfile(caminho):
            return self._enviar("Arquivo não encontrado.", status=404)
        with open(caminho, "rb") as f:
            dados = f.read()
        return self._enviar(dados, tipo=tipo, extra={"Cache-Control": "public, max-age=86400"})

    def _enviar(self, corpo, tipo="text/html; charset=utf-8", status=200, extra=None):
        dados = corpo.encode() if isinstance(corpo, str) else corpo
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(dados)))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(dados)

    def _redirect(self, para, cookies=None):
        # Preserva ?s=<token> nos redirects (exceto destino de login/logout),
        # pra sessao sobreviver mesmo se o navegador bloquear o cookie no iframe.
        tok = getattr(self, "_token_url", None)
        if tok and para.startswith("/") and "s=" not in para and "/login" not in para.split("?")[0]:
            para = para + ("&" if "?" in para else "?") + "s=" + tok
        extra = {"Location": para}
        corpo = ""
        if cookies:
            extra["Set-Cookie"] = "; ".join(cookies)
            # varios Set-Cookie precisam de headers separados:
            self.send_response(302)
            self.send_header("Location", para)
            for c in cookies:
                self.send_header("Set-Cookie", c)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        self._enviar(corpo, status=302, extra=extra)

    def _form(self):
        tam = int(self.headers.get("Content-Length") or 0)
        bruto = self.rfile.read(tam) if tam else b""
        self._uploads = {}
        ctype = self.headers.get("Content-Type") or ""
        if ctype.startswith("multipart/form-data"):
            return self._ler_multipart(ctype, bruto)
        qs = urllib.parse.parse_qs(bruto.decode(errors="replace"), keep_blank_values=True)
        return {k: ",".join(v) for k, v in qs.items()}

    def _ler_multipart(self, ctype, bruto):
        """Campos de texto (repetidos viram 'a,b') e arquivos em self._uploads[nome] = (nome_arquivo, bytes)."""
        from email.parser import BytesParser
        from email.policy import default as _policy_padrao
        cabecalho = b"Content-Type: " + ctype.encode() + b"\r\n\r\n"
        msg = BytesParser(policy=_policy_padrao).parsebytes(cabecalho + bruto)
        campos = {}
        for parte in msg.iter_parts():
            nome = parte.get_param("name", header="content-disposition")
            if not nome:
                continue
            arquivo = parte.get_filename()
            dados = parte.get_payload(decode=True) or b""
            if arquivo is not None:
                if dados:
                    self._uploads[nome] = (arquivo, dados)
                continue
            campos.setdefault(nome, []).append(dados.decode("utf-8", "replace"))
        return {k: ",".join(v) for k, v in campos.items()}

    def _atributos_cookie(self):
        """Cookie de sessao compativel com o preview em iframe HTTPS.

        No preview (https://<porta>-<sandbox>.e2b.app) a pagina roda dentro de
        um iframe cross-site: navegador bloqueia cookie SameSite=Lax nesse
        contexto e o login parecia nao responder ao clique. La usamos
        SameSite=None; Secure. Em localhost/HTTP mantemos Lax.
        """
        host = (self.headers.get("Host") or "").lower()
        proto = (self.headers.get("X-Forwarded-Proto") or "").lower()
        if host.endswith(".e2b.app") or ".e2b.app:" in host:
            return "Path=/; HttpOnly; SameSite=None; Secure"
        if proto == "https":
            # Producao atras de HTTPS (proxy): cookie seguro, sem token na URL.
            return "Path=/; HttpOnly; SameSite=Lax; Secure"
        return "Path=/; HttpOnly; SameSite=Lax"

    def _entrar(self, conn, cpf, senha, slug, prefixo):
        """Valida CPF/senha/escola, cria a sessao e redireciona pro dashboard."""
        cpf = re.sub(r"\D", "", cpf or "")
        escola = db.escola_por_slug(conn, slug or "")
        u = conn.execute("SELECT * FROM usuarios WHERE cpf=?", (cpf,)).fetchone()
        if escola and u and u["ativo"] and db.verificar_senha(senha or "", u["senha_hash"], u["salt"]):
            if u["escola_id"] is None or u["escola_id"] == escola["id"]:
                token = secrets.token_urlsafe(32)
                csrf = secrets.token_urlsafe(16)
                conn.execute("INSERT INTO sessoes (token, csrf, usuario_id, escola_id) VALUES (?,?,?,?)",
                             (token, csrf, u["id"], escola["id"]))
                conn.commit()
                attrs = self._atributos_cookie()
                destino = (prefixo + "/dashboard") if prefixo else "/dashboard"
                host = (self.headers.get("Host") or "").lower()
                em_iframe = ((self.headers.get("Sec-Fetch-Site") or "").lower() == "cross-site"
                             or host.endswith(".e2b.app") or ".e2b.app:" in host)
                if em_iframe and (host.endswith(".e2b.app") or ".e2b.app:" in host):
                    # Token na URL somente no preview (iframe cross-site sem cookie).
                    destino += "?s=" + token
                self._redirect(destino, [
                    f"sessao={token}; {attrs}",
                    f"escola={escola['slug']}; {attrs}"])
                return True
        return None

    def _ctx(self, conn, sessao, escola, prefixo):
        usuario = {"id": sessao["uid"], "nome": sessao["nome"], "cpf": sessao["cpf"], "papel": sessao["papel"]}
        return {"prefixo": prefixo, "escola": escola, "usuario": usuario, "csrf": sessao["csrf"]}

    def _professor_id(self, sessao):
        return sessao["uid"] if sessao["papel"] == "professor" else None

    # ---------- roteamento ----------
    def do_GET(self):
        conn = db.conectar()
        try:
            parsed = urllib.parse.urlparse(self.path)
            query = {k: v[0] for k, v in urllib.parse.parse_qs(parsed.query).items()}
            self._token_url = query.get("s")
            partes = [p for p in parsed.path.split("/") if p]
            prefixo = ""
            slug_caminho = None
            if len(partes) >= 2 and partes[0] == "e" and db.escola_por_slug(conn, partes[1]):
                slug_caminho = partes[1]
                prefixo = f"/e/{slug_caminho}"
                partes = partes[2:]
            rota = "/".join(partes) or "dashboard"

            if rota.startswith("assets/"):
                return self._arquivo_estatico(rota[len("assets/"):])

            if rota.startswith("api/"):
                return self._api(conn, rota, query)

            sessao = self._sessao(conn, query.get("s"))

            if rota == "login/aluno":
                return self._enviar(portal.pagina_login_aluno(query.get("erro", ""), query.get("aviso", "")))

            if rota == "login":
                slug_padrao = slug_caminho or (slug_do_host(self.headers.get("Host"), conn) or {}).get("slug", "") if slug_do_host(self.headers.get("Host"), conn) else (slug_caminho or "")
                return self._enviar(portal.pagina_login(db.escolas(conn), slug_padrao, query.get("erro", ""), query.get("aviso", "")))

            if config.MODO_DEMO and rota.startswith("login-demo/"):
                # Login ficticio DIRETO (1 clique, sem formulario): perfis demo conhecidos.
                perfis_demo = {
                    "maria": ("11111111111", "prof123", "escola-paroquial-padre-pio"),
                    "carlos": ("22222222222", "prof123", "escola-exemplo"),
                    "ana": ("00000000000", "admin123", "escola-paroquial-padre-pio"),
                    "fernanda": ("33333333333", "coord123", "escola-paroquial-padre-pio"),
                    "ricardo": ("44444444444", "coord123", "escola-exemplo"),
                }
                perfil = perfis_demo.get(rota.split("/", 1)[1])
                if perfil:
                    resultado = self._entrar(conn, perfil[0], perfil[1], perfil[2], prefixo)
                    if resultado is not None:
                        return resultado
                return self._redirect((prefixo + "/login") if prefixo else "/login")

            if not sessao and not partes and not prefixo:
                # Raiz do site (sem escola no caminho): pagina publica da escola.
                return self._enviar(portal.pagina_inicio())

            if not sessao:
                destino = (prefixo + "/login") if prefixo else "/login"
                slug_host = slug_do_host(self.headers.get("Host"), conn)
                if slug_host and not prefixo:
                    destino = f"/e/{slug_host['slug']}/login"
                return self._redirect(destino)

            # Escola da sessao manda (nunca o que o navegador pediu).
            escola = conn.execute("SELECT * FROM escolas WHERE id=?", (sessao["escola_id"],)).fetchone()
            ctx = self._ctx(conn, sessao, escola, prefixo)
            eid, pid = escola["id"], self._professor_id(sessao)
            hoje = date.today().isoformat()
            cfg_ano = db.ano_ativo(conn, eid)
            ctx["ano"] = cfg_ano["ano"] if cfg_ano else config.ANO_LETIVO
            ctx["aviso"] = db.aviso_bimestres(conn, eid)
            ctx["trocar_senha"] = bool(sessao["trocar_senha"])
            if sessao["trocar_senha"] and rota not in ("perfil", "sair"):
                return self._redirect(f"{prefixo}/perfil?erro=" + urllib.parse.quote(
                    "Troque sua senha provisória para continuar."))

            if rota == "sair":
                tok_sair = query.get("s") or self._cookies().get("sessao", "")
                conn.execute("DELETE FROM sessoes WHERE token=?", (tok_sair,))
                conn.commit()
                return self._redirect("/login", [f"sessao=; {self._atributos_cookie()}; Max-Age=0"])

            if rota == "dashboard":
                resumo = db.resumo_escola(conn, eid, pid)
                turmas = db.turmas_da_escola(conn, eid, pid)
                total_escola = len(db.turmas_da_escola(conn, eid))
                stats = db.estatisticas_dashboard(conn, eid, pid)
                return self._enviar(paginas.pagina_dashboard(ctx, resumo, turmas, total_escola, stats))

            if rota == "preencher":
                turmas = db.turmas_da_escola(conn, eid, pid)
                itens = []
                for t in turmas:
                    alunos_t = db.alunos_da_turma(conn, eid, t["id"])
                    planos_t = db.listar_planos(conn, eid, pid, turma_id=t["id"])
                    avs_t = [a for a in db.avaliacoes_detalhadas(conn, eid, pid) if a["turma_id"] == t["id"]]
                    aulas_t = db.listar_aulas(conn, eid, pid, turma_id=t["id"], limite=200)
                    bol_t = db.boletim_turma(conn, eid, t["id"])
                    itens.append({
                        "turma": t, "alunos": len(alunos_t),
                        "planos_total": len(planos_t),
                        "planos_validados": sum(1 for pl in planos_t if pl["status"] == "Validado"),
                        "planos_pendentes": sum(1 for pl in planos_t if pl["status"] == "Pendente"),
                        "planos_devolvidos": sum(1 for pl in planos_t if pl["status"] == "Devolvido"),
                        "aulas_registradas": len(aulas_t),
                        "avaliacoes": len(avs_t),
                        "notas_pendentes": sum(a["pendentes_correcao"] for a in avs_t),
                        "media": (sum(b["media"] for b in bol_t if b["media"] is not None) / max(1, sum(1 for b in bol_t if b["media"] is not None))) if any(b["media"] is not None for b in bol_t) else None,
                    })
                planos_coord = db.listar_planos(conn, eid, None if sessao["papel"] in ("coordenador", "gestor") else pid)
                return self._enviar(paginas.pagina_preencher(ctx, itens, planos_coord))

            if rota == "turmas":
                turmas = db.turmas_da_escola(conn, eid, pid)
                cont = {t["id"]: len(db.alunos_da_turma(conn, eid, t["id"])) for t in turmas}
                gestor = sessao["papel"] in ("coordenador", "gestor")
                horarios = {t["id"]: db.horario_da_turma(conn, eid, t["id"]) for t in turmas}
                return self._enviar(paginas.pagina_turmas(ctx, turmas, cont,
                                    professores=db.professores_da_escola(conn, eid) if gestor else None,
                                    pode_criar=gestor, msg=query.get("msg", ""), horarios=horarios))

            m = re.fullmatch(r"turmas/(\d+)", rota)
            if m:
                t = db.turma(conn, eid, int(m.group(1)))
                if not t:
                    return self._enviar("Turma nao encontrada nesta escola.", status=404)
                gestor = sessao["papel"] in ("coordenador", "gestor")
                pode_turma = gestor or db.professor_pode_turma(conn, eid, t["id"], sessao["uid"])
                if not pode_turma:
                    return self._enviar("Esta turma não é sua.", status=403)
                return self._enviar(paginas.pagina_turma_detalhe(
                    ctx, t, db.alunos_da_turma(conn, eid, t["id"]),
                    disciplinas=db.disciplinas_da_turma(conn, eid, t["id"]),
                    professores=db.professores_da_escola(conn, eid),
                    pode_gerir=gestor, pode_alunos=pode_turma, msg=query.get("msg", ""),
                    grade=db.horario_da_turma(conn, eid, t["id"])))

            if rota == "diario":
                turmas = db.turmas_da_escola(conn, eid, pid)
                data = query.get("data", hoje)
                tsel = None
                if query.get("turma_id"):
                    tsel = db.turma(conn, eid, int(query["turma_id"]))
                elif turmas:
                    tsel = turmas[0]
                alunos = db.alunos_da_turma(conn, eid, tsel["id"]) if tsel else []
                lanc = db.lancamentos(conn, eid, tsel["id"], data) if tsel else {}
                faltas_acum, resumo_faltas = {}, []
                disciplinas, disc_sel, meta_info, aulas, lanc_turma = [], "", None, [], {}
                if tsel:
                    bol = db.boletim_turma(conn, eid, tsel["id"])
                    faltas_acum = {b["aluno"]["id"]: b["faltas"] for b in bol}
                    resumo_faltas = sorted(bol, key=lambda b: b["faltas"], reverse=True)[:5]
                    disciplinas = db.disciplinas_do_diario(conn, eid, tsel["id"]) or list(db.DISCIPLINAS)
                    disc_sel = query.get("disciplina", "") if query.get("disciplina") in disciplinas else ""
                    cfg_diario = db.ano_ativo(conn, eid)
                    meta_info = paginas.meta_diario(db.slots_horario(conn, eid, tsel["id"]), cfg_diario,
                                                    db.calendario_eventos(conn, eid, cfg_diario)[3])
                    aulas = db.aulas_do_turma(conn, eid, tsel["id"])
                    lanc_turma = db.lancamentos_turma(conn, eid, tsel["id"])
                ano_diario = meta_info["ano"] if meta_info else config.ANO_LETIVO
                bim_fechados = [b for b, v in db.bimestres_status(conn, eid, ano_diario).items() if v]
                try:
                    pag = int(query.get("pag", "1"))
                except ValueError:
                    pag = 1
                return self._enviar(paginas.pagina_diario(
                    ctx, turmas, tsel, disciplinas, disc_sel, meta_info, aulas, alunos, lanc, lanc_turma,
                    data, pag=pag, msg=query.get("msg", ""), faltas_acum=faltas_acum, resumo=resumo_faltas,
                    bim_fechados=bim_fechados))

            if rota == "comunicados":
                lista_com = db.comunicados(conn, eid)
                busca = (query.get("q") or "").strip().lower()
                if busca:
                    lista_com = [c for c in lista_com if busca in (c["titulo"] or "").lower() or busca in (c["corpo"] or "").lower()]
                return self._enviar(paginas.pagina_comunicados(ctx, lista_com, query.get("msg", ""), busca, query.get("aba", "recebidos")))

            if rota == "avaliacoes":
                qs = urllib.parse.urlencode(query)
                return self._redirect(f"{prefixo}/notas" + (f"?{qs}" if qs else ""))

            if rota in ("notas", "notas/imprimir"):
                cfg_n = db.ano_ativo(conn, eid)
                ano_n = cfg_n["ano"] if cfg_n else config.ANO_LETIVO
                turmas = db.turmas_da_escola(conn, eid, pid)
                turma_sel = db.turma(conn, eid, int(query["turma_id"])) if (query.get("turma_id") or "").isdigit() else None
                if turma_sel and pid and not db.professor_pode_turma(conn, eid, turma_sel["id"], pid):
                    turma_sel = None
                disc_q = query.get("disciplina", "")
                if rota == "notas/imprimir":
                    if not turma_sel:
                        return self._enviar("Turma não encontrada nesta escola.", status=404)
                    linhas_p = db.resultado_final(conn, eid, turma_sel["id"], disc_q)
                    return self._enviar(paginas.pagina_resultado_impressao(turma_sel, disc_q, linhas_p, ano_n))
                fechados = {b for b, v in db.bimestres_status(conn, eid, ano_n).items() if v}
                disciplinas = db.disciplinas_do_diario(conn, eid, turma_sel["id"]) if turma_sel else []
                disciplinas = disciplinas or list(db.DISCIPLINAS)
                disc_sel = disc_q if disc_q in disciplinas else disciplinas[0]
                bim_sel = query.get("bimestre") or db.BIMESTRES[0]
                if bim_sel not in db.BIMESTRES + ["Resultado Final"]:
                    bim_sel = db.BIMESTRES[0]
                alunos = db.alunos_da_turma(conn, eid, turma_sel["id"]) if turma_sel else []
                avs = [a for a in db.avaliacoes_detalhadas(conn, eid, pid)
                       if turma_sel and a["turma_id"] == turma_sel["id"] and a["disciplina"] == disc_sel
                       and (bim_sel == "Resultado Final" or a["bimestre"] == bim_sel)] if turma_sel else []
                notas_por_av = {a["id"]: db.notas_da_avaliacao(conn, eid, a["id"]) for a in avs}
                final = db.resultado_final(conn, eid, turma_sel["id"], disc_sel) if (turma_sel and bim_sel == "Resultado Final") else None
                return self._enviar(paginas.pagina_notas(ctx, turmas, turma_sel, disciplinas, disc_sel, bim_sel,
                                                         db.BIMESTRES, fechados, alunos, avs, notas_por_av,
                                                         final, query.get("msg", "")))

            if rota == "boletim":
                turmas = db.turmas_da_escola(conn, eid, pid)
                tsel = db.turma(conn, eid, int(query["turma_id"])) if query.get("turma_id") else (turmas[0] if turmas else None)
                linhas = db.boletim_turma(conn, eid, tsel["id"]) if tsel else []
                return self._enviar(paginas.pagina_boletim(ctx, turmas, tsel, linhas))

            m = re.fullmatch(r"boletim/aluno/(\d+)", rota)
            if m:
                detalhe = db.aluno_detalhe(conn, eid, int(m.group(1)))
                if not detalhe or (pid and detalhe["turma"] and detalhe["turma"]["professor_id"] != pid):
                    return self._enviar("Aluno nao encontrado nesta escola.", status=404)
                return self._enviar(paginas.pagina_aluno_boletim(ctx, detalhe))

            if rota == "calendario":
                ano_c, ini_c, fim_c, evs_c = db.calendario_eventos(conn, eid, db.ano_ativo(conn, eid))
                pode_cal = sessao["papel"] in ("coordenador", "gestor")
                return self._enviar(paginas.pagina_calendario(ctx, ano_c, ini_c, fim_c, evs_c,
                                                              pode_editar=pode_cal, msg=query.get("msg", "")))

            if rota == "planejamento":
                turmas = db.turmas_da_escola(conn, eid, pid)
                ano_q = query.get("ano", "")
                ano_arg = None if not ano_q else (0 if ano_q == "todos" else int(ano_q) if ano_q.isdigit() else None)
                ano_ref = int(ano_q) if ano_q.isdigit() else None
                if ano_ref is None:
                    cfg_p = db.ano_ativo(conn, eid)
                    ano_ref = cfg_p["ano"] if cfg_p else config.ANO_LETIVO
                disc_q = query.get("disciplina", "")
                turma_q = query.get("turma_id", "")
                status_q = query.get("status", "")
                planos = db.listar_planos(conn, eid, pid, turma_id=int(turma_q) if turma_q.isdigit() else None,
                                          status=status_q or None, ano=ano_arg, disciplina=disc_q or None)
                stats = db.listar_planos(conn, eid, pid, ano=ano_arg)
                fechados = [b for b, v in db.bimestres_status(conn, eid, ano_ref).items() if v]
                return self._enviar(paginas.pagina_planejamento(
                    ctx, turmas, planos, db.DISCIPLINAS, db.STATUS_PLANO, query.get("msg", ""), turma_q, status_q,
                    stats=stats, anos=db.anos_da_escola(conn, eid), ano_sel=ano_q, disc_sel=disc_q,
                    fechados=fechados))

            m_anexo = re.fullmatch(r"planejamento/anexo/(\d+)", rota)
            if m_anexo:
                plano = db.plano_por_id(conn, eid, int(m_anexo.group(1)))
                if not plano or not plano["arquivo_caminho"]:
                    return self._enviar("Arquivo não encontrado nesta escola.", status=404)
                if pid and not db.professor_pode_turma(conn, eid, plano["turma_id"], pid):
                    return self._enviar("Plano de outra turma/professor.", status=403)
                caminho = os.path.join(pasta_anexos(eid), os.path.basename(plano["arquivo_caminho"]))
                if not os.path.isfile(caminho):
                    return self._enviar("Arquivo não encontrado.", status=404)
                with open(caminho, "rb") as fh:
                    dados = fh.read()
                tipo_arq = mimetypes.guess_type(plano["arquivo_nome"])[0] or "application/octet-stream"
                nome_dl = plano["arquivo_nome"].replace('"', "")
                return self._enviar(dados, tipo=tipo_arq, extra={
                    "Content-Disposition": f'attachment; filename="{nome_dl}"'})

            m = re.fullmatch(r"planejamento/(\d+)", rota)
            if m:
                plano = db.plano_por_id(conn, eid, int(m.group(1)))
                if not plano:
                    return self._enviar("Plano nao encontrado nesta escola.", status=404)
                if pid:
                    turma_plano = db.turma(conn, eid, plano["turma_id"])
                    if not turma_plano or turma_plano["professor_id"] != pid:
                        return self._enviar("Plano nao encontrado nesta escola.", status=404)
                turmas = db.turmas_da_escola(conn, eid, pid)
                return self._enviar(paginas.pagina_plano_detalhe(ctx, plano, turmas, db.DISCIPLINAS, db.STATUS_PLANO, query.get("msg", "")))

            if rota == "batepapo":
                return self._enviar(paginas.pagina_batepapo(ctx))

            if rota == "tutorial":
                return self._enviar(paginas.pagina_tutorial(ctx))

            if rota == "escolas":
                return self._enviar(paginas.pagina_escolas(ctx, db.escolas(conn)))

            if rota == "importar":
                return self._enviar(paginas.pagina_importar(ctx))

            if rota in ("professores", "disciplinas", "aulas", "configuracao") or re.fullmatch(r"professores/\d+", rota):
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão fazem o cadastro.", status=403)
                msg_c, erro_c = query.get("msg", ""), query.get("erro", "")
                if rota == "professores":
                    busca_p = query.get("busca", "")
                    return self._enviar(cadastro_paginas.pagina_professores(
                        ctx, db.listar_professores(conn, eid, busca_p), busca_p, msg_c, erro_c))
                m_p = re.fullmatch(r"professores/(\d+)", rota)
                if m_p:
                    u_p = db.usuario_da_escola(conn, eid, int(m_p.group(1)))
                    if not u_p or u_p["papel"] != "professor":
                        return self._enviar("Professor não encontrado nesta escola.", status=404)
                    return self._enviar(cadastro_paginas.pagina_professor_ficha(ctx, u_p, msg_c, erro_c))
                if rota == "disciplinas":
                    busca_d = query.get("busca", "")
                    return self._enviar(cadastro_paginas.pagina_disciplinas(
                        ctx, db.listar_disciplinas(conn, eid, busca_d), busca_d, msg_c, erro_c))
                if rota == "aulas":
                    tid_f = int(query.get("turma_id") or 0) or None
                    pid_f = int(query.get("professor_id") or 0) or None
                    return self._enviar(cadastro_paginas.pagina_aulas(
                        ctx, db.listar_aulas_quadro(conn, eid, turma_id=tid_f, professor_id=pid_f),
                        db.listar_turmas_gestao(conn, eid), db.listar_professores(conn, eid, status="Ativo"),
                        db.disciplinas_validas(conn, eid), {"turma_id": tid_f or "", "professor_id": pid_f or ""},
                        msg_c, erro_c))
                return self._enviar(cadastro_paginas.pagina_configuracao(ctx, db.checklist_configuracao(conn, eid)))

            if rota == "ano-letivo":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão configuram o ano letivo.", status=403)
                return self._enviar(paginas.pagina_ano_letivo(ctx, db.listar_anos(conn, eid), query.get("msg", ""),
                                                              db.bimestres_status(conn, eid, ctx["ano"])))

            if rota == "usuarios":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão gerenciam usuários.", status=403)
                lista_u = db.listar_usuarios(conn, eid)
                vinc_u = {x["id"]: db.vinculos_usuario(conn, eid, x["id"]) for x in lista_u if x["escola_id"] == eid}
                return self._enviar(paginas.pagina_usuarios(ctx, lista_u, query.get("msg", ""), query.get("erro", ""), vinc_u))

            m = re.fullmatch(r"usuarios/(\d+)", rota)
            if m:
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão gerenciam usuários.", status=403)
                u_ed = db.usuario_da_escola(conn, eid, int(m.group(1)))
                if not u_ed:
                    return self._enviar("Usuário não encontrado nesta escola.", status=404)
                return self._enviar(paginas.pagina_usuario_editar(
                    ctx, u_ed, db.vinculos_usuario(conn, eid, u_ed["id"]), query.get("msg", ""), query.get("erro", "")))

            if rota == "dados":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão acessam dados e backup.", status=403)
                return self._enviar(paginas.pagina_dados(ctx, db.listar_copias(), query.get("msg", "")))

            if rota == "backup":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão geram cópias.", status=403)
                import tempfile
                nome_copia = f"backup-{ctx['escola']['slug']}-{datetime.now().strftime('%Y-%m-%d-%H%M%S')}.db"
                caminho_tmp = os.path.join(tempfile.mkdtemp(prefix="po-backup-"), nome_copia)
                db.gerar_copia(caminho_tmp)
                with open(caminho_tmp, "rb") as f:
                    dados_copia = f.read()
                db.auditar(conn, eid, sessao["uid"], "cópia de segurança baixada", nome_copia)
                return self._enviar(dados_copia, tipo="application/octet-stream",
                                    extra={"Content-Disposition": f'attachment; filename="{nome_copia}"'})

            m = re.fullmatch(r"exportar/(alunos|turmas|equipe)", rota)
            if m:
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão exportam planilhas.", status=403)
                texto_csv = db.exportar_csv(conn, eid, m.group(1))
                db.auditar(conn, eid, sessao["uid"], "exportação CSV", m.group(1))
                nome_csv = f"{m.group(1)}-{ctx['escola']['slug']}.csv"
                return self._enviar(texto_csv.encode("utf-8"), tipo="text/csv; charset=utf-8",
                                    extra={"Content-Disposition": f'attachment; filename="{nome_csv}"'})

            if rota == "alunos":
                gestor_a = sessao["papel"] in ("coordenador", "gestor")
                turmas_al = db.turmas_da_escola(conn, eid, None if gestor_a else pid)
                filtros = {"turma_id": query.get("turma_id", ""), "situacao": query.get("situacao", ""),
                           "q": query.get("q", "").strip()}
                turma_f = int(filtros["turma_id"]) if filtros["turma_id"].isdigit() else None
                alunos_l = db.listar_alunos(conn, eid,
                                            turma_ids=None if gestor_a else [t["id"] for t in turmas_al],
                                            turma_id=turma_f, situacao=filtros["situacao"] or None,
                                            busca=filtros["q"] or None)
                return self._enviar(paginas.pagina_alunos(ctx, alunos_l, turmas_al, filtros, pode_cadastrar=gestor_a,
                                                          msg=query.get("msg", ""), erro=query.get("erro", "")))

            m = re.fullmatch(r"alunos/(\d+)", rota)
            if m:
                gestor_a = sessao["papel"] in ("coordenador", "gestor")
                al = db.aluno_ficha(conn, eid, int(m.group(1)))
                if not al:
                    return self._enviar("Aluno não encontrado nesta escola.", status=404)
                if not gestor_a and not db.professor_pode_turma(conn, eid, al["turma_id"], sessao["uid"]):
                    return self._enviar("Este aluno não é de uma turma sua.", status=403)
                return self._enviar(paginas.pagina_aluno_ficha(
                    ctx, al, db.turmas_da_escola(conn, eid), pode_editar=gestor_a,
                    msg=query.get("msg", ""), erro=query.get("erro", "")))

            if rota == "auditoria":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão veem a auditoria.", status=403)
                return self._enviar(paginas.pagina_auditoria(ctx, db.listar_auditoria(conn, eid)))

            if rota == "perfil":
                return self._enviar(paginas.pagina_perfil(ctx, query.get("msg", ""), query.get("erro", "")))

            return self._enviar("Pagina nao encontrada.", status=404)
        finally:
            conn.close()

    def _api(self, conn, rota, query):
        sessao = self._sessao(conn, query.get("s"))
        if rota == "api/status":
            return self._enviar(json.dumps({"ok": True, "escolas": [
                {"slug": x["slug"], "nome": x["nome"], "municipio": x["municipio"],
                 "turmas": x["turmas"], "alunos": x["alunos"]} for x in db.escolas(conn)]}, ensure_ascii=False), "application/json")
        if not sessao:
            return self._enviar(json.dumps({"erro": "nao autenticado"}), "application/json", status=401)
        eid = sessao["escola_id"]
        if rota == "api/turmas":
            pid = self._professor_id(sessao)
            lista = [{"id": t["id"], "nome": t["nome"], "serie": t["serie"], "turno": t["turno"],
                      "alunos": len(db.alunos_da_turma(conn, eid, t["id"]))}
                     for t in db.turmas_da_escola(conn, eid, pid)]
            return self._enviar(json.dumps({"escola_id": eid, "turmas": lista}, ensure_ascii=False), "application/json")
        if rota == "api/boletim":
            turmas = db.turmas_da_escola(conn, eid, self._professor_id(sessao))
            tsel = None
            if query.get("turma_id"):
                tsel = db.turma(conn, eid, int(query["turma_id"]))
            elif turmas:
                tsel = turmas[0]
            linhas = db.boletim_turma(conn, eid, tsel["id"]) if tsel else []
            dados = [{"aluno": b["aluno"]["nome"], "matricula": b["aluno"]["matricula"], "faltas": b["faltas"],
                      "justificadas": b["justificadas"], "frequencia_pct": b["frequencia"], "media": b["media"],
                      "por_disciplina": b["por_disciplina"], "situacao": b["situacao"]} for b in linhas]
            return self._enviar(json.dumps({"escola_id": eid, "turma": tsel["nome"] if tsel else None, "boletim": dados}, ensure_ascii=False), "application/json")
        return self._enviar(json.dumps({"erro": "rota nao encontrada"}), "application/json", status=404)

    def do_POST(self):
        conn = db.conectar()
        try:
            parsed = urllib.parse.urlparse(self.path)
            partes = [p for p in parsed.path.split("/") if p]
            prefixo = ""
            if len(partes) >= 2 and partes[0] == "e" and db.escola_por_slug(conn, partes[1]):
                prefixo = f"/e/{partes[1]}"
                partes = partes[2:]
            rota = "/".join(partes)
            form = self._form()
            query = {k: v[0] for k, v in urllib.parse.parse_qs(parsed.query).items()}
            self._token_url = query.get("s") or form.get("s")

            if rota == "login":
                erro = "CPF, senha ou escola invalidos."
                cpf_form = re.sub(r"\D", "", form.get("cpf", ""))
                ip = self.client_address[0]
                destino_login = (prefixo + "/login") if prefixo else "/login"
                if _muitas_falhas("cpf:" + cpf_form, LIMITE_FALHAS_CPF) or _muitas_falhas("ip:" + ip, LIMITE_FALHAS_IP):
                    return self._redirect(destino_login + "?erro=" + urllib.parse.quote(
                        "Muitas tentativas. Aguarde 15 minutos e tente de novo."))
                resultado = self._entrar(conn, form.get("cpf", ""), form.get("senha", ""), form.get("escola_slug", ""), prefixo)
                if resultado is not None:
                    _limpar_falhas("cpf:" + cpf_form)
                    return resultado
                _registrar_falha("cpf:" + cpf_form)
                _registrar_falha("ip:" + ip)
                return self._redirect(destino_login + "?erro=" + urllib.parse.quote(erro))

            if rota == "login/aluno":
                # Acesso do aluno (matricula + nascimento) ainda nao esta liberado nesta versao.
                return self._redirect((prefixo + "/login/aluno" if prefixo else "/login/aluno") + "?erro=" + urllib.parse.quote(
                    "O acesso do aluno ainda não está liberado nesta versão. Procure a secretaria da escola para acompanhar notas e frequência."))

            if rota == "login/recuperar":
                cpf_rec = re.sub(r"\D", "", form.get("cpf", ""))
                usuario_rec = conn.execute("SELECT * FROM usuarios WHERE cpf=?", (cpf_rec,)).fetchone() if len(cpf_rec) == 11 else None
                if usuario_rec and usuario_rec["escola_id"]:
                    db.auditar(conn, usuario_rec["escola_id"], usuario_rec["id"], "pedido de recuperação de senha",
                               "solicitado pela tela de entrada")
                destino_rec = (prefixo + "/login" if prefixo else "/login")
                return self._redirect(destino_rec + "?aviso=" + urllib.parse.quote(
                    "Pedido registrado. A coordenação da escola vai redefinir o seu acesso."))

            sessao = self._sessao(conn, self._token_url)
            if not sessao:
                return self._redirect("/login")
            if not secrets.compare_digest(form.get("csrf", ""), sessao["csrf"]):
                return self._enviar("Token invalido. Volte e tente de novo.", status=400)
            eid = sessao["escola_id"]
            if sessao["trocar_senha"] and rota != "perfil/senha":
                return self._redirect(f"{prefixo}/perfil?erro=" + urllib.parse.quote(
                    "Troque sua senha provisória para continuar."))
            # Bimestre fechado pela gestao: gravacoes desse periodo ficam bloqueadas.
            bloqueio = None
            if rota in ("diario/aula", "diario/salvar"):
                bloqueio = db.mensagem_bloqueio(conn, eid, data=form.get("data") or date.today().isoformat())
            elif rota == "planejamento/salvar":
                bloqueio = db.mensagem_bloqueio(conn, eid, bimestre=form.get("periodo") or None)
            elif rota == "planejamento/parecer":
                pl_b = db.plano_por_id(conn, eid, int(form.get("plano_id") or 0))
                bloqueio = db.mensagem_bloqueio(conn, eid, data=pl_b["data_aula"]) if pl_b else None
            elif rota == "notas/criar":
                bloqueio = db.mensagem_bloqueio(conn, eid, bimestre=form.get("bimestre"))
            elif rota == "notas/salvar":
                av_b = db.avaliacao_por_id(conn, eid, int(form.get("avaliacao_id") or 0))
                bloqueio = db.mensagem_bloqueio(conn, eid, bimestre=av_b["bimestre"]) if av_b else None
            elif rota in ("notas/salvar_grade", "notas/criar"):
                bloqueio = db.mensagem_bloqueio(conn, eid, bimestre=form.get("bimestre") or None)
            if bloqueio:
                return self._redirect(f"{prefixo}/{rota.split('/')[0]}?msg=" + urllib.parse.quote(bloqueio))

            if rota == "diario/aula":
                if sessao["papel"] == "professor":
                    trow_aula = db.turma(conn, eid, int(form.get("turma_id") or 0))
                    if not trow_aula or not db.professor_pode_turma(conn, eid, trow_aula["id"], sessao["uid"]):
                        return self._redirect(f"{prefixo}/diario?msg=" + urllib.parse.quote("Turma inválida para este professor."))
                aula_id = db.registrar_aula(conn, eid, sessao["uid"], form)
                if aula_id:
                    db.auditar(conn, eid, sessao["uid"], "aula registrada",
                               f"{form.get('disciplina','')} {form.get('data','')}: {(form.get('conteudo','') or '')[:80]}")
                turma_id = int(form.get("turma_id") or 0)
                data_aula = form.get("data") or date.today().isoformat()
                msg = "Aula registrada (conteúdo ministrado salvo)." if aula_id else "Turma inválida para registrar a aula."
                disc_v = urllib.parse.quote(form.get("disciplina", "") or "")
                return self._redirect(f"{prefixo}/diario?turma_id={turma_id}&data={data_aula}&disciplina={disc_v}&msg=" + urllib.parse.quote(msg))

            if rota == "diario/salvar":
                turma_id = int(form.get("turma_id") or 0)
                data = form.get("data") or date.today().isoformat()
                trow_diario = db.turma(conn, eid, turma_id)
                if trow_diario and (sessao["papel"] != "professor" or db.professor_pode_turma(conn, eid, trow_diario["id"], sessao["uid"])):
                    db.salvar_diario(conn, eid, turma_id, data, form)
                    db.auditar(conn, eid, sessao["uid"], "chamada salva", f"turma {turma_id} em {data}")
                return self._redirect(f"{prefixo}/diario?turma_id={turma_id}&data={data}&msg=" + urllib.parse.quote("Diário salvo nesta escola."))

            if rota in CADASTRO_ROTAS:
                return _post_cadastro(self, conn, sessao, eid, prefixo, rota, form)

            if rota == "comunicados":
                conn.execute("INSERT INTO comunicados (escola_id, titulo, corpo, autor_id) VALUES (?,?,?,?)",
                             (eid, form.get("titulo", ""), form.get("corpo", ""), sessao["uid"]))
                conn.commit()
                return self._redirect(f"{prefixo}/comunicados?msg=" + urllib.parse.quote("Comunicado publicado."))

            if rota in ("notas/salvar_grade", "notas/salvar_rf"):
                tid_n = int(form.get("turma_id") or 0)
                if not db.turma(conn, eid, tid_n) or (sessao["papel"] == "professor" and not db.professor_pode_turma(conn, eid, tid_n, sessao["uid"])):
                    return self._redirect(f"{prefixo}/notas?msg=" + urllib.parse.quote("Turma inválida para este professor."))
                disc_n = form.get("disciplina", "")
                if rota == "notas/salvar_grade":
                    bim_n = form.get("bimestre", "")
                    res = db.salvar_grade_notas(conn, eid, tid_n, bim_n, form)
                    db.auditar(conn, eid, sessao["uid"], "notas lançadas", f"turma {tid_n} {disc_n} {bim_n}: {res['salvas']} nota(s)")
                    msg = f"Notas salvas: {res['salvas']} lançada(s)" + (f", {res['apagadas']} apagada(s)" if res["apagadas"] else "") + (f", {res['ignoradas']} ignorada(s) (fora de 0–10)." if res["ignoradas"] else ".")
                else:
                    bim_n = "Resultado Final"
                    res = db.salvar_recuperacao_final(conn, eid, tid_n, disc_n, form)
                    db.auditar(conn, eid, sessao["uid"], "recuperação final", f"turma {tid_n} {disc_n}: {res['salvas']} nota(s)")
                    msg = f"Recuperação final salva: {res['salvas']} aluno(s)" + (f", {res['ignoradas']} ignorada(s) (fora de 0–10)." if res["ignoradas"] else ".")
                qs_n = urllib.parse.urlencode({"turma_id": tid_n, "disciplina": disc_n, "bimestre": bim_n, "msg": msg})
                return self._redirect(f"{prefixo}/notas?{qs_n}")

            if rota == "notas/criar":
                novo_id = db.criar_avaliacao(conn, eid, form)
                if novo_id:
                    db.auditar(conn, eid, sessao["uid"], "avaliação criada", form.get("titulo", ""))
                    qs_c = urllib.parse.urlencode({"turma_id": form.get("turma_id", ""), "disciplina": form.get("disciplina", ""),
                                                   "bimestre": form.get("bimestre", ""),
                                                   "msg": "Avaliação criada. Lance as notas abaixo."})
                    return self._redirect(f"{prefixo}/notas?{qs_c}")
                return self._redirect(f"{prefixo}/notas?msg=" + urllib.parse.quote("Escolha uma turma válida da sua escola."))

            if rota == "notas/salvar":
                avaliacao_id = int(form.get("avaliacao_id") or 0)
                res = db.salvar_notas(conn, eid, avaliacao_id, form)
                db.auditar(conn, eid, sessao["uid"], "notas lançadas", f"avaliação {avaliacao_id}: {res['salvas']} nota(s)")
                msg = f"Notas salvas: {res['salvas']} lançada(s)" + (f", {res['ignoradas']} ignorada(s) (fora de 0–10)." if res["ignoradas"] else ".")
                return self._redirect(f"{prefixo}/notas?avaliacao_id={avaliacao_id}&msg=" + urllib.parse.quote(msg))

            if rota == "planejamento/salvar":
                if sessao["papel"] == "coordenador":
                    return self._enviar("A coordenação corrige planos com parecer; quem cria e edita é o professor.", status=403)
                plano_existente = db.plano_por_id(conn, eid, int(form.get("plano_id") or 0)) if form.get("plano_id") else None
                cfg_ano = db.ano_ativo(conn, eid)
                if cfg_ano:
                    trow_form = db.turma(conn, eid, int(form.get("turma_id") or 0))
                    if trow_form and trow_form["ano"] != cfg_ano["ano"]:
                        return self._redirect(f"{prefixo}/planejamento?msg=" + urllib.parse.quote(
                            "Turma de ano arquivado: planos de anos anteriores são só para consulta."))
                if sessao["papel"] == "professor":
                    turma_plano = db.turma(conn, eid, int(form.get("turma_id") or 0))
                    if not turma_plano or not db.professor_pode_turma(conn, eid, turma_plano["id"], sessao["uid"]):
                        return self._redirect(f"{prefixo}/planejamento?msg=" + urllib.parse.quote("Turma inválida para este professor."))
                    if plano_existente:
                        turma_atual = db.turma(conn, eid, plano_existente["turma_id"])
                        if not turma_atual or not db.professor_pode_turma(conn, eid, turma_atual["id"], sessao["uid"]):
                            return self._enviar("Plano de outra turma/professor.", status=403)
                if (plano_existente and sessao["papel"] == "professor"
                        and plano_existente["status"] in ("Pendente", "Validado")):
                    return self._redirect(f"{prefixo}/planejamento/{plano_existente['id']}?msg=" + urllib.parse.quote(
                        "Plano enviado para a coordenação: o professor só volta a editar se ele for devolvido."))
                if sessao["papel"] == "professor":
                    status_pedido = form.get("status") or "Rascunho"
                    permitidos = {"Rascunho", "Pendente"}
                    if plano_existente and plano_existente["status"] == "Devolvido":
                        permitidos.add("Devolvido")
                    if status_pedido not in permitidos:
                        destino_status = f"{prefixo}/planejamento/{plano_existente['id']}" if plano_existente else f"{prefixo}/planejamento"
                        return self._redirect(destino_status + "?msg=" + urllib.parse.quote(
                            "Professor salva como Rascunho ou envia como Pendente; Validado/Devolvido é decisão da coordenação."))
                upload = self._uploads.get("arquivo")
                if upload:
                    ext_up = os.path.splitext(upload[0])[1].lower()
                    if ext_up not in paginas.EXTENSOES_ANEXO:
                        return self._redirect(f"{prefixo}/planejamento?msg=" + urllib.parse.quote(
                            "Arquivo não aceito: envie PDF, Word, ODT, PNG ou JPG."))
                    if len(upload[1]) > 5 * 1024 * 1024:
                        return self._redirect(f"{prefixo}/planejamento?msg=" + urllib.parse.quote(
                            "Arquivo muito grande: o limite é 5 MB."))
                plano_id = db.salvar_plano(conn, eid, sessao["uid"], form)
                if plano_id and upload:
                    nome_disco = secrets.token_hex(12) + os.path.splitext(upload[0])[1].lower()
                    pasta = pasta_anexos(eid)
                    os.makedirs(pasta, exist_ok=True)
                    with open(os.path.join(pasta, nome_disco), "wb") as fh:
                        fh.write(upload[1])
                    antigo = db.salvar_anexo(conn, eid, plano_id, os.path.basename(upload[0])[:120], nome_disco)
                    if antigo:
                        try:
                            os.remove(os.path.join(pasta, os.path.basename(antigo)))
                        except OSError:
                            pass
                if plano_id:
                    db.auditar(conn, eid, sessao["uid"], "plano salvo",
                               f"plano {plano_id} ({form.get('disciplina','')}) como {form.get('status','Rascunho')}")
                    return self._redirect(f"{prefixo}/planejamento/{plano_id}?msg=" + urllib.parse.quote("Plano de aula salvo."))
                return self._redirect(f"{prefixo}/planejamento?msg=" + urllib.parse.quote("Escolha uma turma válida da sua escola."))

            if rota == "planejamento/parecer":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas a coordenação pode validar ou devolver planos.", status=403)
                plano_id = int(form.get("plano_id") or 0)
                ok_parecer = db.registrar_parecer(conn, eid, plano_id, form.get("status") or "Pendente",
                                                  form.get("parecer", ""), sessao["uid"])
                if ok_parecer:
                    db.auditar(conn, eid, sessao["uid"], "parecer da coordenação",
                               f"plano {plano_id} -> {form.get('status')}")
                msg = "Parecer registrado: plano atualizado pela coordenação." if ok_parecer else "Plano não encontrado nesta escola."
                return self._redirect(f"{prefixo}/planejamento/{plano_id}?msg=" + urllib.parse.quote(msg))

            if rota == "planejamento/excluir":
                plano_existente = db.plano_por_id(conn, eid, int(form.get("plano_id") or 0))
                if sessao["papel"] == "professor" and plano_existente:
                    turma_atual = db.turma(conn, eid, plano_existente["turma_id"])
                    if not turma_atual or not db.professor_pode_turma(conn, eid, turma_atual["id"], sessao["uid"]):
                        return self._enviar("Plano de outra turma/professor.", status=403)
                if sessao["papel"] == "coordenador":
                    return self._enviar("A coordenação corrige planos com parecer; não exclui o plano do professor.", status=403)
                if (plano_existente and sessao["papel"] == "professor"
                        and plano_existente["status"] in ("Pendente", "Validado")):
                    return self._redirect(f"{prefixo}/planejamento/{plano_existente['id']}?msg=" + urllib.parse.quote(
                        "Plano enviado para a coordenação não pode ser excluído pelo professor."))
                db.excluir_plano(conn, eid, int(form.get("plano_id") or 0))
                return self._redirect(f"{prefixo}/planejamento?msg=" + urllib.parse.quote("Plano excluído."))

            if rota == "calendario/evento/salvar":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão cadastram eventos do calendário.", status=403)
                cfg_ev = db.ano_ativo(conn, eid)
                ano_ev = cfg_ev["ano"] if cfg_ev else config.ANO_LETIVO
                novo_ev = db.salvar_evento_calendario(conn, eid, ano_ev, form)
                if novo_ev:
                    db.auditar(conn, eid, sessao["uid"], "evento de calendário", f"{form.get('tipo')} {form.get('data_ini')}")
                    return self._redirect(f"{prefixo}/calendario?msg=" + urllib.parse.quote("Evento salvo no calendário."))
                return self._redirect(f"{prefixo}/calendario?msg=" + urllib.parse.quote("Confira tipo, datas e título do evento."))

            if rota == "calendario/evento/excluir":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão excluem eventos.", status=403)
                ok_ev = db.excluir_evento_calendario(conn, eid, int(form.get("id") or 0))
                if ok_ev:
                    db.auditar(conn, eid, sessao["uid"], "evento de calendário excluído", f"id {form.get('id')}")
                return self._redirect(f"{prefixo}/calendario?msg=" + urllib.parse.quote("Evento excluído." if ok_ev else "Evento não encontrado."))

            if rota == "ano-letivo/salvar":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão configuram o ano letivo.", status=403)
                ano_id = db.salvar_ano(conn, eid, form)
                if ano_id:
                    db.auditar(conn, eid, sessao["uid"], "ano letivo salvo",
                               f"{form.get('ano')} ({form.get('inicio')} a {form.get('fim')})")
                    return self._redirect(f"{prefixo}/ano-letivo?msg=" + urllib.parse.quote("Ano letivo salvo. Se for um ano novo, ative-o para virar o ano corrente."))
                return self._redirect(f"{prefixo}/ano-letivo?msg=" + urllib.parse.quote("Confira ano, início e fim."))

            if rota == "ano-letivo/ativar":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão configuram o ano letivo.", status=403)
                ok = db.ativar_ano(conn, eid, int(form.get("ano_id") or 0))
                if ok:
                    db.auditar(conn, eid, sessao["uid"], "ano letivo ativado", f"ano_id {form.get('ano_id')}")
                return self._redirect(f"{prefixo}/ano-letivo?msg=" + urllib.parse.quote("Ano letivo ativado: ele passa a ser o ano corrente da escola." if ok else "Ano não encontrado."))

            if rota == "perfil/senha":
                nova, confirmacao = form.get("nova_senha", ""), form.get("confirmar_senha", "")
                if nova != confirmacao:
                    return self._redirect(f"{prefixo}/perfil?erro=" + urllib.parse.quote(
                        "A confirmação não confere com a nova senha."))
                erro_senha = db.trocar_senha(conn, sessao["uid"], form.get("senha_atual", ""), nova)
                if erro_senha:
                    return self._redirect(f"{prefixo}/perfil?erro=" + urllib.parse.quote(erro_senha))
                db.auditar(conn, eid, sessao["uid"], "senha alterada", "troca pelo proprio usuario")
                return self._redirect(f"{prefixo}/dashboard?msg=" + urllib.parse.quote("Senha alterada com sucesso."))

            if rota == "bimestres/alterar":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão fecham ou reabrem bimestres.", status=403)
                fechar = form.get("acao") == "fechar"
                ok_b = db.fechar_bimestre(conn, eid, sessao["uid"], form.get("ano"), form.get("bimestre", ""), fechar)
                if ok_b:
                    db.auditar(conn, eid, sessao["uid"], "bimestre fechado" if fechar else "bimestre reaberto",
                               f"{form.get('bimestre')} de {form.get('ano')}")
                msg_b = ("Bimestre fechado: registros do período ficam somente leitura." if fechar
                         else "Bimestre reaberto: registros do período liberados para edição.") if ok_b else "Bimestre inválido."
                return self._redirect(f"{prefixo}/ano-letivo?msg=" + urllib.parse.quote(msg_b))

            if rota in ("usuarios/editar", "usuarios/senha"):
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão gerenciam usuários.", status=403)
                alvo = int(form.get("usuario_id") or 0)
                if rota == "usuarios/editar":
                    ok_u, msg_u = db.atualizar_usuario(conn, eid, sessao["uid"], sessao["papel"], alvo, form)
                    acao_u = "usuário editado"
                else:
                    ok_u, msg_u = db.redefinir_senha_usuario(conn, eid, alvo, form.get("senha", ""))
                    acao_u = "senha provisória definida"
                if ok_u:
                    db.auditar(conn, eid, sessao["uid"], acao_u, f"usuário {alvo}")
                    return self._redirect(f"{prefixo}/usuarios/{alvo}?msg=" + urllib.parse.quote(msg_u))
                return self._redirect(f"{prefixo}/usuarios/{alvo}?erro=" + urllib.parse.quote(msg_u))

            if rota == "usuarios/criar":
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas coordenação/gestão gerenciam usuários.", status=403)
                papel_novo = form.get("papel") or "professor"
                if papel_novo == "gestor" and sessao["papel"] != "gestor":
                    return self._redirect(f"{prefixo}/usuarios?erro=" + urllib.parse.quote("Só a gestão da rede cria outro gestor."))
                uid, erro = db.criar_usuario(conn, eid, form.get("nome", ""), form.get("cpf", ""), form.get("senha", ""), papel_novo)
                if uid:
                    db.auditar(conn, eid, sessao["uid"], "usuário criado", f"{form.get('nome','')} ({papel_novo})")
                    return self._redirect(f"{prefixo}/usuarios?msg=" + urllib.parse.quote("Usuário criado. Ele já entra com CPF + senha definidos."))
                return self._redirect(f"{prefixo}/usuarios?erro=" + urllib.parse.quote(erro or "Não foi possível criar."))

            if rota == "importar":
                res = db.importar_alunos_csv(conn, eid, form.get("csv", ""))
                db.auditar(conn, eid, sessao["uid"], "importação CSV",
                           f"{res['inseridos']} aluno(s), {res['turmas_criadas']} turma(s) criada(s)")
                # Mostra o resultado na propria pagina: regrava via query simples nao comporta dict,
                # entao renderiza direto.
                escola = conn.execute("SELECT * FROM escolas WHERE id=?", (eid,)).fetchone()
                ctx = self._ctx(conn, sessao, escola, prefixo)
                return self._enviar(paginas.pagina_importar(ctx, res))

            if rota in ("alunos/importar", "alunos/importar/confirmar"):
                if sessao["papel"] not in ("coordenador", "gestor"):
                    return self._enviar("Apenas a coordenação importa alunos.", status=403)
                escola = conn.execute("SELECT * FROM escolas WHERE id=?", (eid,)).fetchone()
                ctx = self._ctx(conn, sessao, escola, prefixo)
                if rota == "alunos/importar":
                    turma_i = db.turma(conn, eid, int(form.get("turma_id") or 0))
                    if not turma_i:
                        return self._redirect(f"{prefixo}/alunos?erro=" + urllib.parse.quote("Escolha uma turma válida."))
                    arquivo = self._uploads.get("arquivo")
                    if not arquivo:
                        return self._redirect(f"{prefixo}/alunos?erro=" + urllib.parse.quote("Envie o arquivo da lista."))
                    if len(arquivo[1]) > 5 * 1024 * 1024:
                        return self._redirect(f"{prefixo}/alunos?erro=" + urllib.parse.quote("Arquivo maior que 5 MB."))
                    try:
                        registros, nao_lidas = leitor_alunos.ler_arquivo(arquivo[0], arquivo[1])
                    except leitor_alunos.ErroArquivo as erro_arq:
                        return self._redirect(f"{prefixo}/alunos?erro=" + urllib.parse.quote(str(erro_arq)))
                    existentes = {r["matricula"] for r in conn.execute(
                        "SELECT matricula FROM alunos WHERE escola_id=?", (eid,))}
                    dados = json.dumps({"turma_id": turma_i["id"], "registros": registros}, ensure_ascii=False)
                    return self._enviar(paginas.pagina_previa_importacao(
                        ctx, turma_i, registros, nao_lidas, existentes, dados))
                try:
                    pacote = json.loads(form.get("dados", "") or "{}")
                except ValueError:
                    return self._redirect(f"{prefixo}/alunos?erro=" + urllib.parse.quote("Lista inválida. Envie o arquivo de novo."))
                turma_c = db.turma(conn, eid, int(pacote.get("turma_id") or 0))
                if not turma_c:
                    return self._redirect(f"{prefixo}/alunos?erro=" + urllib.parse.quote("Turma não encontrada nesta escola."))
                gravados, puladas = 0, []
                for r in (pacote.get("registros") or [])[:leitor_alunos.LIMITE_LINHAS]:
                    campos = {"nome": str(r.get("nome", "")), "matricula": str(r.get("matricula", "")),
                              "turma_id": str(turma_c["id"]), "responsavel": str(r.get("responsavel", "")),
                              "contato": str(r.get("contato", ""))}
                    if r.get("data_nascimento"):
                        campos["data_nascimento"] = str(r["data_nascimento"])
                    aluno_id, erro_a = db.salvar_aluno(conn, eid, campos)
                    if erro_a:
                        puladas.append(f"{campos['matricula']}: {erro_a}")
                    else:
                        gravados += 1
                db.auditar(conn, eid, sessao["uid"], "importação de alunos por arquivo",
                           f"turma {turma_c['nome']}: {gravados} aluno(s), {len(puladas)} não cadastrado(s)")
                msg_i = f"{gravados} aluno(s) cadastrados na turma {turma_c['nome']}."
                if puladas:
                    msg_i += f" Não cadastrados: {len(puladas)} (matrícula já existente ou dado inválido)."
                return self._redirect(f"{prefixo}/alunos?turma_id={turma_c['id']}&msg=" + urllib.parse.quote(msg_i))

            return self._enviar("Rota nao encontrada.", status=404)
        finally:
            conn.close()

    def log_message(self, fmt, *args):
        pass  # silencioso


def iniciar():
    """Sobe o servidor. Usado pelo app.py direto e pelo lancador do executavel."""
    for aviso in config.validar():
        print("Aviso de configuracao:", aviso)
    db.init_db()
    try:
        print("Copia de seguranca de hoje:", db.backup_automatico())
    except OSError as erro:
        print("Aviso: nao foi possivel gerar a copia automatica:", erro)
    porta = int(os.environ.get("PORT", "8000"))
    print(f"Professor Online em http://0.0.0.0:{porta} · {config.NOME_ESCOLA} · ano {config.ANO_LETIVO}"
          f" · {'DEMONSTRACAO' if config.MODO_DEMO else 'producao'}")
    ThreadingHTTPServer(("0.0.0.0", porta), Handler).serve_forever()


if __name__ == "__main__":
    iniciar()
