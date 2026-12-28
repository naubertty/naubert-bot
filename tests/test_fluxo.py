"""Teste de ponta a ponta (HTTP, servidor real em processo separado).

Cobre o fluxo de uma escola de anos finais: cadastro de turma, alunos e disciplinas,
professor com troca de senha, aula e chamada, avaliação e notas, plano de aula
validado pela coordenação, boletim, regras de permissão e bimestre fechado.

Rodar:  python3 -m unittest discover -s tests -v
"""
import http.client
import os
import re
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time
import types
import unittest
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADMIN_CPF, ADMIN_SENHA = "52998224725", "senhaInicial1"
PROF_CPF, PROF_SENHA = "11122233396", "provisoria1"
NOVA = "Escola2027ok"


def _porta_livre():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class Cliente:
    def __init__(self, porta):
        self.porta = porta
        self.cookie = None

    def req(self, metodo, caminho, dados=None):
        c = http.client.HTTPConnection("127.0.0.1", self.porta, timeout=20)
        h = {"Cookie": self.cookie} if self.cookie else {}
        corpo = None
        if dados is not None:
            corpo = urllib.parse.urlencode(dados)
            h["Content-Type"] = "application/x-www-form-urlencoded"
        c.request(metodo, caminho, body=corpo, headers=h)
        r = c.getresponse()
        texto = r.read().decode("utf-8", "replace")
        for k, v in r.getheaders():
            if k == "Set-Cookie" and v.startswith("sessao="):
                self.cookie = v.split(";")[0]
        loc = dict(r.getheaders()).get("Location", "")
        c.close()
        return r.status, texto, loc

    def csrf(self):
        _, html, _ = self.req("GET", "/perfil")
        return re.search(r'name="csrf" value="([^"]+)"', html).group(1)


class FluxoEscolar(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="po-fluxo-")
        cls.db_path = os.path.join(cls.tmp, "fluxo.db")
        cls.porta = _porta_livre()
        env = dict(os.environ, PORT=str(cls.porta), NAUBERT_DB=cls.db_path, MODO_DEMO="0",
                   ESCOLA_NOME="Escola Fluxo Municipal", MUNICIPIO="Bacabal/MA", ANO_LETIVO="2027",
                   ADMIN_CPF=ADMIN_CPF, ADMIN_NOME="Coordenacao Fluxo", ADMIN_SENHA=ADMIN_SENHA)
        cls.proc = subprocess.Popen([sys.executable, "app.py"], cwd=ROOT, env=env,
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(60):
            try:
                c = http.client.HTTPConnection("127.0.0.1", cls.porta, timeout=2)
                c.request("GET", "/api/status")
                if c.getresponse().status == 200:
                    break
            except OSError:
                time.sleep(0.25)
        cls.coord = Cliente(cls.porta)
        cls.s = types.SimpleNamespace()

    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        cls.proc.wait(timeout=10)

    def db(self):
        c = sqlite3.connect(self.db_path)
        c.row_factory = sqlite3.Row
        return c

    # ---------- 1. primeiro acesso e cadastro da coordenação ----------
    def test_01_coordenacao_troca_senha_e_cria_professor(self):
        st, _, loc = self.coord.req("POST", "/login", {"cpf": ADMIN_CPF, "senha": ADMIN_SENHA,
                                                       "escola_slug": "escola-fluxo-municipal"})
        self.assertIn("/dashboard", loc)
        st, _, loc = self.coord.req("GET", "/dashboard")
        self.assertIn("/perfil", loc, "primeiro acesso deve exigir troca de senha")
        st, _, loc = self.coord.req("POST", "/perfil/senha", {
            "csrf": self.coord.csrf(), "senha_atual": ADMIN_SENHA,
            "nova_senha": NOVA, "confirmar_senha": NOVA})
        self.assertIn("/dashboard", loc)
        st, html, _ = self.coord.req("POST", "/usuarios/criar", {
            "csrf": self.coord.csrf(), "nome": "Professora Ana Lima", "cpf": PROF_CPF,
            "senha": PROF_SENHA, "papel": "professor"})
        self.assertEqual(st, 302)
        with self.db() as c:
            self.assertIsNotNone(c.execute("SELECT 1 FROM usuarios WHERE cpf=?", (PROF_CPF,)).fetchone())

    # ---------- 2. turmas, alunos e disciplinas ----------
    def test_02_turma_alunos_e_disciplinas(self):
        with self.db() as c:
            prof_id = c.execute("SELECT id FROM usuarios WHERE cpf=?", (PROF_CPF,)).fetchone()["id"]
        st, _, loc = self.coord.req("POST", "/turmas/salvar", {
            "csrf": self.coord.csrf(), "nome": "8º A", "serie": "8º ano", "turno": "Manhã",
            "professor_id": str(prof_id), "turma_id": ""})
        self.assertIn("msg=", loc)
        with self.db() as c:
            tid = c.execute("SELECT id FROM turmas WHERE nome='8º A'").fetchone()["id"]
        self.s.tid = tid
        # duplicada no mesmo ano é recusada
        _, _, loc = self.coord.req("POST", "/turmas/salvar", {
            "csrf": self.coord.csrf(), "nome": "8º a", "serie": "", "turno": "Tarde",
            "professor_id": "", "turma_id": ""})
        self.assertIn("Já existe", urllib.parse.unquote_plus(loc))
        for nome, mat in [("Beatriz Souza", "2027001"), ("Carlos Mendes", "2027002"), ("Daniel Rocha", "2027003")]:
            self.coord.req("POST", "/alunos/salvar", {"csrf": self.coord.csrf(), "turma_id": str(tid),
                                                      "nome": nome, "matricula": mat, "aluno_id": ""})
        # matricula repetida e recusada
        _, _, loc = self.coord.req("POST", "/alunos/salvar", {"csrf": self.coord.csrf(), "turma_id": str(tid),
                                                              "nome": "Outro", "matricula": "2027001", "aluno_id": ""})
        self.assertIn("já está cadastrada", urllib.parse.unquote_plus(loc))
        with self.db() as c:
            self.assertEqual(c.execute("SELECT COUNT(*) FROM alunos WHERE turma_id=?", (tid,)).fetchone()[0], 3)
        # disciplina vinculada ao professor
        self.coord.req("POST", "/disciplinas/salvar", {"csrf": self.coord.csrf(), "turma_id": str(tid),
                                                       "disciplina": "Matemática", "professor_id": str(prof_id)})
        with self.db() as c:
            vinc = c.execute("SELECT professor_id FROM turma_disciplinas WHERE turma_id=? AND disciplina='Matemática'",
                             (tid,)).fetchone()
            self.assertEqual(vinc["professor_id"], prof_id)

    def test_03_editar_aluno_na_lista(self):
        with self.db() as c:
            aid = c.execute("SELECT id FROM alunos WHERE matricula='2027003'").fetchone()["id"]
        self.coord.req("POST", "/alunos/salvar", {"csrf": self.coord.csrf(), "turma_id": str(self.s.tid),
                                                  "nome": "Daniel Rocha Neto", "matricula": "2027003", "aluno_id": str(aid)})
        with self.db() as c:
            self.assertEqual(c.execute("SELECT nome FROM alunos WHERE id=?", (aid,)).fetchone()["nome"], "Daniel Rocha Neto")
        self.s.aluno_excluir = aid

    # ---------- 3. professor ----------
    def test_04_professor_troca_senha_e_ve_sua_turma(self):
        self.s.prof = Cliente(self.porta)
        st, _, loc = self.s.prof.req("POST", "/login", {"cpf": PROF_CPF, "senha": PROF_SENHA,
                                                      "escola_slug": "escola-fluxo-municipal"})
        self.assertIn("/dashboard", loc)
        _, _, loc = self.s.prof.req("GET", "/dashboard")
        self.assertIn("/perfil", loc)
        self.s.prof.req("POST", "/perfil/senha", {"csrf": self.s.prof.csrf(), "senha_atual": PROF_SENHA,
                                                "nova_senha": NOVA, "confirmar_senha": NOVA})
        st, html, _ = self.s.prof.req("GET", f"/turmas/{self.s.tid}")
        self.assertEqual(st, 200)
        self.assertIn("Beatriz Souza", html)
        st, _, _ = self.s.prof.req("GET", f"/diario?turma_id={self.s.tid}")
        self.assertEqual(st, 200)

    def test_05_professor_nao_edita_turma_alheia(self):
        self.coord.req("POST", "/turmas/salvar", {"csrf": self.coord.csrf(), "nome": "6º B", "serie": "6º ano",
                                                  "turno": "Manhã", "professor_id": "", "turma_id": ""})
        with self.db() as c:
            outra = c.execute("SELECT id FROM turmas WHERE nome='6º B'").fetchone()["id"]
        st, _, _ = self.s.prof.req("GET", f"/turmas/{outra}")
        self.assertEqual(st, 403)
        st, _, _ = self.s.prof.req("POST", "/alunos/salvar", {"csrf": self.s.prof.csrf(), "turma_id": str(outra),
                                                            "nome": "Intruso", "matricula": "", "aluno_id": ""})
        self.assertEqual(st, 403)

    def test_06_aula_chamada_edicao_e_exclusao(self):
        data = "2027-03-10"
        self.s.prof.req("POST", "/diario/aula", {"csrf": self.s.prof.csrf(), "turma_id": str(self.s.tid), "data": data,
                                               "disciplina": "Matemática", "quantidade": "2",
                                               "conteudo": "Equações do 1º grau", "observacoes": ""})
        with self.db() as c:
            aula = c.execute("SELECT id, conteudo FROM aulas WHERE turma_id=? AND data=?", (self.s.tid, data)).fetchone()
        self.assertEqual(aula["conteudo"], "Equações do 1º grau")
        self.s.aula_id = aula["id"]
        self.s.prof.req("POST", "/aulas/salvar", {"csrf": self.s.prof.csrf(), "aula_id": str(self.s.aula_id),
                                                "conteudo": "Equações e inequações", "observacoes": "revisão"})
        with self.db() as c:
            self.assertEqual(c.execute("SELECT conteudo FROM aulas WHERE id=?", (self.s.aula_id,)).fetchone()["conteudo"],
                             "Equações e inequações")
        # chamada: Daniel falta
        with self.db() as c:
            ids = [r["id"] for r in c.execute("SELECT id FROM alunos WHERE turma_id=? ORDER BY nome", (self.s.tid,))]
        dados = {"csrf": self.s.prof.csrf(), "turma_id": str(self.s.tid), "data": data}
        for i in ids:
            dados[f"presente_{i}"] = "1"
        dados.pop(f"presente_{ids[-1]}")
        self.s.prof.req("POST", "/diario/salvar", dados)
        with self.db() as c:
            falta = c.execute("SELECT presente FROM diario_lancamentos WHERE aluno_id=? AND data=?",
                              (ids[-1], data)).fetchone()
            self.assertEqual(falta["presente"], 0)
        self.s.ids_alunos = ids

    def test_07_avaliacao_notas_e_plano(self):
        self.s.prof.req("POST", "/notas/criar", {"csrf": self.s.prof.csrf(), "turma_id": str(self.s.tid),
                                               "titulo": "Prova de álgebra", "tipo": "Prova",
                                               "disciplina": "Matemática", "bimestre": "1º Bimestre",
                                               "data": "2027-03-20", "descricao": ""})
        with self.db() as c:
            av = c.execute("SELECT id FROM avaliacoes WHERE titulo='Prova de álgebra'").fetchone()["id"]
        notas = {"csrf": self.s.prof.csrf(), "avaliacao_id": str(av)}
        for i, n in zip(self.s.ids_alunos, ["9", "4", "7,5"]):
            notas[f"nota_{i}"] = n
        self.s.prof.req("POST", "/notas/salvar", notas)
        with self.db() as c:
            vals = sorted(r["nota"] for r in c.execute("SELECT nota FROM notas WHERE avaliacao_id=?", (av,)))
        self.assertEqual(vals, [4.0, 7.5, 9.0])
        plano = {"csrf": self.s.prof.csrf(), "turma_id": str(self.s.tid), "plano_id": "", "status": "Pendente",
                 "disciplina": "Matemática", "tipo_periodo": "Bimestral", "periodo": "1º Bimestre",
                 "competencias": "2,4"}
        for campo in ["unidade_tematica", "objeto_conhecimento", "metodologia", "recursos",
                      "atividade_avaliativa", "referencia"]:
            plano[campo] = "preenchido"
        plano["objeto_conhecimento"] = "Equações do 2º grau"
        self.s.prof.req("POST", "/planejamento/salvar", plano)
        with self.db() as c:
            pl = c.execute("SELECT id, status, competencias, nivel_ensino FROM planos_aula WHERE turma_id=? AND disciplina='Matemática' AND objeto_conhecimento='Equações do 2º grau'",
                           (self.s.tid,)).fetchone()
        self.assertEqual(pl["status"], "Pendente")
        self.s.plano_id = pl["id"]

    def test_08_coordenacao_valida_plano_e_boletim(self):
        self.coord.req("POST", "/planejamento/parecer", {"csrf": self.coord.csrf(), "plano_id": str(self.s.plano_id),
                                                         "status": "Validado", "parecer": "Plano alinhado à BNCC."})
        with self.db() as c:
            self.assertEqual(c.execute("SELECT status FROM planos_aula WHERE id=?", (self.s.plano_id,)).fetchone()["status"],
                             "Validado")
        st, html, _ = self.coord.req("GET", f"/boletim?turma_id={self.s.tid}")
        self.assertEqual(st, 200)
        self.assertIn("Beatriz Souza", html)
        self.assertIn("Daniel Rocha Neto", html)

    def test_09_excluir_aluno_com_notas_e_bloqueado(self):
        _, _, loc = self.coord.req("POST", "/alunos/excluir", {"csrf": self.coord.csrf(), "turma_id": str(self.s.tid),
                                                               "aluno_id": str(self.s.ids_alunos[0])})
        self.assertIn("Transfira-o de turma", urllib.parse.unquote_plus(loc))
        with self.db() as c:
            self.assertIsNotNone(c.execute("SELECT 1 FROM alunos WHERE id=?", (self.s.ids_alunos[0],)).fetchone())

    def test_10_excluir_aluno_sem_registros_funciona(self):
        self.coord.req("POST", "/alunos/salvar", {"csrf": self.coord.csrf(), "turma_id": str(self.s.tid),
                                                  "nome": "Aluno de teste", "matricula": "2027999", "aluno_id": ""})
        with self.db() as c:
            novo = c.execute("SELECT id FROM alunos WHERE nome='Aluno de teste'").fetchone()["id"]
        self.coord.req("POST", "/alunos/excluir", {"csrf": self.coord.csrf(), "turma_id": str(self.s.tid),
                                                   "aluno_id": str(novo)})
        with self.db() as c:
            self.assertIsNone(c.execute("SELECT 1 FROM alunos WHERE id=?", (novo,)).fetchone())

    def test_11_bimestre_fechado_bloqueia_edicao_de_aula(self):
        self.coord.req("POST", "/bimestres/alterar", {"csrf": self.coord.csrf(), "ano": "2027",
                                                      "bimestre": "1º Bimestre", "acao": "fechar"})
        st, _, loc = self.s.prof.req("POST", "/aulas/salvar", {"csrf": self.s.prof.csrf(), "aula_id": str(self.s.aula_id),
                                                             "conteudo": "Tentativa após fechamento", "observacoes": ""})
        self.assertIn("fechado", urllib.parse.unquote_plus(loc).lower())
        with self.db() as c:
            self.assertEqual(c.execute("SELECT conteudo FROM aulas WHERE id=?", (self.s.aula_id,)).fetchone()["conteudo"],
                             "Equações e inequações")
        self.coord.req("POST", "/bimestres/alterar", {"csrf": self.coord.csrf(), "ano": "2027",
                                                      "bimestre": "1º Bimestre", "acao": "reabrir"})

    def test_12_excluir_aula(self):
        self.s.prof.req("POST", "/aulas/excluir", {"csrf": self.s.prof.csrf(), "aula_id": str(self.s.aula_id)})
        with self.db() as c:
            self.assertIsNone(c.execute("SELECT 1 FROM aulas WHERE id=?", (self.s.aula_id,)).fetchone())
        with self.db() as c:
            self.assertGreaterEqual(c.execute("SELECT COUNT(*) FROM auditoria WHERE acao='aula excluída'").fetchone()[0], 1)


if __name__ == "__main__":
    unittest.main()
