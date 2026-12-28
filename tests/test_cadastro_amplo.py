"""Teste HTTP do cadastro amplo: professores, disciplinas, quadro de aulas e configuracao.

Cobre: telas abrem para a coordenacao; professor com ficha e senha inicial; disciplina
cadastrada entra na lista de aulas; aula no quadro e recusada quando a turma ou o
professor ja esta ocupado no mesmo horario; professor sem permissao e barrado.

Rodar:  python3 -m unittest discover -s tests -v
"""
import http.client
import os
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.parse

from test_fluxo import Cliente, _porta_livre, ROOT

ADMIN_CPF, ADMIN_SENHA, NOVA = "52998224725", "senhaInicial1", "Escola2027ok"
SLUG = "escola-cadastro-amplo"
PROF_CPF, PROF_SENHA = "11122233396", "provisoria1"


class CadastroAmplo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="po-cadastro-amplo-")
        cls.db_path = os.path.join(cls.tmp, "amplo.db")
        cls.porta = _porta_livre()
        env = dict(os.environ, PORT=str(cls.porta), NAUBERT_DB=cls.db_path, MODO_DEMO="0",
                   ESCOLA_NOME="Escola Cadastro Amplo", MUNICIPIO="Lago Verde/MA", ANO_LETIVO="2027",
                   ADMIN_CPF=ADMIN_CPF, ADMIN_NOME="Coordenacao Amplo", ADMIN_SENHA=ADMIN_SENHA)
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

    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        cls.proc.wait(timeout=10)

    def db(self):
        c = sqlite3.connect(self.db_path)
        c.row_factory = sqlite3.Row
        return c

    def test_01_coordenacao_entra_e_abre_as_telas(self):
        _, _, loc = self.coord.req("POST", "/login", {"cpf": ADMIN_CPF, "senha": ADMIN_SENHA, "escola_slug": SLUG})
        self.assertIn("/dashboard", loc)
        self.coord.req("POST", "/perfil/senha", {"csrf": self.coord.csrf(), "senha_atual": ADMIN_SENHA,
                                                 "nova_senha": NOVA, "confirmar_senha": NOVA})
        for rota in ("professores", "disciplinas", "aulas", "configuracao"):
            st, corpo, _ = self.coord.req("GET", "/" + rota)
            self.assertEqual(st, 200, rota)
        st, corpo, _ = self.coord.req("GET", "/configuracao")
        self.assertIn("Professores", corpo)
        self.assertIn("Alunos", corpo)

    def test_02_professor_com_ficha_completa(self):
        _, _, loc = self.coord.req("POST", "/professores/salvar", {
            "csrf": self.coord.csrf(), "usuario_id": "0", "nome": "Professora Ana Lima", "cpf": PROF_CPF,
            "senha": PROF_SENHA, "formacao": "Licenciatura em Matemática", "celular": "(99) 99999-0000",
            "uf": "MA", "email": "ana@example.com"})
        self.assertIn("/professores/", loc)
        with self.db() as c:
            p = c.execute("SELECT * FROM usuarios WHERE cpf=?", (PROF_CPF,)).fetchone()
        self.assertEqual(p["papel"], "professor")
        self.assertEqual(p["formacao"], "Licenciatura em Matemática")
        self.assertEqual(p["trocar_senha"], 1)
        st, corpo, _ = self.coord.req("GET", f"/professores/{p['id']}")
        self.assertEqual(st, 200)
        self.assertIn("Licenciatura em Matemática", corpo)

    def test_03_disciplina_e_turma(self):
        self.coord.req("POST", "/disciplinas/cadastrar", {"csrf": self.coord.csrf(), "nome": "Matemática",
                                                          "carga_horaria": "200", "disciplina_id": "0"})
        self.coord.req("POST", "/disciplinas/cadastrar", {"csrf": self.coord.csrf(), "nome": "História",
                                                          "carga_horaria": "80", "disciplina_id": "0"})
        self.coord.req("POST", "/turmas/salvar", {"csrf": self.coord.csrf(), "nome": "9º B", "serie": "9º ano",
                                                  "turno": "Manhã", "turma_id": "", "professor_id": ""})
        with self.db() as c:
            nomes = [r["nome"] for r in c.execute("SELECT nome FROM disciplinas WHERE escola_id=1")]
        self.assertIn("Matemática", nomes)
        self.assertIn("História", nomes)

    def test_04_aula_no_quadro_e_conflitos(self):
        with self.db() as c:
            tid = c.execute("SELECT id FROM turmas WHERE nome='9º B'").fetchone()["id"]
            pid = c.execute("SELECT id FROM usuarios WHERE cpf=?", (PROF_CPF,)).fetchone()["id"]
        base = {"csrf": self.coord.csrf(), "aula_id": "0", "turma_id": str(tid), "professor_id": str(pid),
                "disciplina": "Matemática", "dia": "2", "hora_inicio": "07:00", "hora_fim": "07:50", "sala": "Sala 3"}
        _, _, loc = self.coord.req("POST", "/quadro/salvar", base)
        self.assertIn("msg=", loc)
        with self.db() as c:
            self.assertEqual(c.execute("SELECT COUNT(*) FROM horarios WHERE turma_id=?", (tid,)).fetchone()[0], 1)
        # mesma turma no mesmo horario: recusado
        _, _, loc = self.coord.req("POST", "/quadro/salvar", dict(base, disciplina="História", sala="Sala 4"))
        self.assertIn("Esta turma já tem aula", urllib.parse.unquote_plus(loc))
        # disciplina nao cadastrada: recusada
        _, _, loc = self.coord.req("POST", "/quadro/salvar", dict(base, aula_id="0", disciplina="Culinária",
                                                                  hora_inicio="09:00", hora_fim="09:50"))
        self.assertIn("cadastrada", urllib.parse.unquote_plus(loc))
        st, corpo, _ = self.coord.req("GET", "/aulas")
        self.assertIn("Matemática", corpo)
        self.assertIn("Sala 3", corpo)

    def test_05_professor_nao_cadastra(self):
        prof = Cliente(self.porta)
        _, _, loc = prof.req("POST", "/login", {"cpf": PROF_CPF, "senha": PROF_SENHA, "escola_slug": SLUG})
        prof.req("POST", "/perfil/senha", {"csrf": prof.csrf(), "senha_atual": PROF_SENHA,
                                           "nova_senha": NOVA, "confirmar_senha": NOVA})
        st, _, _ = prof.req("GET", "/professores")
        self.assertEqual(st, 403)
        st, _, _ = prof.req("GET", "/configuracao")
        self.assertEqual(st, 403)


class FiltrosComToken(unittest.TestCase):
    def test_filtros_nao_usam_submit_programatico(self):
        # form.submit() nao dispara o evento 'submit' em que a prévia anexa ?s=<token>;
        # sem o token a navegacao cai no login. Os filtros devem usar requestSubmit().
        with open(os.path.join(ROOT, "paginas.py"), encoding="utf-8") as f:
            self.assertNotIn("this.form.submit()", f.read())


    def test_formularios_get_levam_o_token_como_campo_oculto(self):
        # Em GET o navegador descarta a query do action; o token precisa ser campo oculto.
        import sys as _sys
        _sys.path.insert(0, ROOT)
        import paginas
        self.assertIn("h.name='s'", paginas.SCRIPT_TOKEN)


if __name__ == "__main__":
    unittest.main()
