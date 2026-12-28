"""Teste HTTP das ligacoes do cadastro: equipe, alunos, turmas e acesso.

Cobre: aluno exige matricula e data valida; situacao Transferido sai da turma;
professor com vinculo nao pode ser desativado; desativado perde a sessao e nao entra;
reativar devolve o acesso; senha provisoria obriga troca; turma com registros nao
e excluida; professor nao cadastra aluno.

Rodar:  python3 -m unittest discover -s tests -v
"""
import http.client
import os
import sqlite3
import subprocess
import sys
import tempfile
import time
import types
import unittest
import urllib.parse

from test_fluxo import Cliente, _porta_livre, ROOT  # reaproveita o cliente HTTP

ADMIN_CPF, ADMIN_SENHA = "52998224725", "senhaInicial1"
NOVA = "Escola2027ok"
P1_CPF, P1_SENHA = "11122233396", "provisoria1"
P2_CPF, P2_SENHA = "22233344455", "provisoria2"
SLUG = "escola-cadastro-municipal"


def erro_de(loc):
    return urllib.parse.unquote_plus(loc)


class CadastroEscolar(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="po-cadastro-")
        cls.db_path = os.path.join(cls.tmp, "cadastro.db")
        cls.porta = _porta_livre()
        env = dict(os.environ, PORT=str(cls.porta), NAUBERT_DB=cls.db_path, MODO_DEMO="0",
                   ESCOLA_NOME="Escola Cadastro Municipal", MUNICIPIO="Bacabal/MA", ANO_LETIVO="2027",
                   ADMIN_CPF=ADMIN_CPF, ADMIN_NOME="Coordenacao Cadastro", ADMIN_SENHA=ADMIN_SENHA)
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

    def _id_usuario(self, cpf):
        with self.db() as c:
            return c.execute("SELECT id FROM usuarios WHERE cpf=?", (cpf,)).fetchone()["id"]

    # 1. coordenacao entra, troca a senha e cadastra os professores
    def test_01_setup_equipe(self):
        _, _, loc = self.coord.req("POST", "/login", {"cpf": ADMIN_CPF, "senha": ADMIN_SENHA, "escola_slug": SLUG})
        self.assertIn("/dashboard", loc)
        self.coord.req("POST", "/perfil/senha", {"csrf": self.coord.csrf(), "senha_atual": ADMIN_SENHA,
                                                 "nova_senha": NOVA, "confirmar_senha": NOVA})
        for nome, cpf, senha in [("Professora Ana Lima", P1_CPF, P1_SENHA), ("Professor Bruno Dias", P2_CPF, P2_SENHA)]:
            st, _, _ = self.coord.req("POST", "/usuarios/criar", {"csrf": self.coord.csrf(), "nome": nome,
                                                                  "cpf": cpf, "senha": senha, "papel": "professor"})
            self.assertEqual(st, 302)
        # cadastro de turma com regente e disciplina
        self.coord.req("POST", "/turmas/salvar", {"csrf": self.coord.csrf(), "nome": "9º B", "serie": "9º ano",
                                                  "turno": "Manhã", "professor_id": str(self._id_usuario(P1_CPF)),
                                                  "turma_id": ""})
        with self.db() as c:
            self.s.tid = c.execute("SELECT id FROM turmas WHERE nome='9º B'").fetchone()["id"]
        self.coord.req("POST", "/disciplinas/salvar", {"csrf": self.coord.csrf(), "turma_id": str(self.s.tid),
                                                       "disciplina": "Matemática",
                                                       "professor_id": str(self._id_usuario(P1_CPF))})

    # 2. ficha do aluno: validações
    def test_02_ficha_do_aluno_valida_campos(self):
        base = {"csrf": self.coord.csrf(), "turma_id": str(self.s.tid), "nome": "Lucas Ramos",
                "aluno_id": "", "matricula": ""}
        _, _, loc = self.coord.req("POST", "/alunos/ficha", base)
        self.assertIn("matrícula", erro_de(loc).lower())
        _, _, loc = self.coord.req("POST", "/alunos/ficha", dict(base, matricula="2027100",
                                                                  data_nascimento="31/02/2012"))
        self.assertIn("inválida", erro_de(loc).lower())
        _, _, loc = self.coord.req("POST", "/alunos/ficha", dict(base, matricula="2027100",
                                                                  data_nascimento="10/05/2012",
                                                                  responsavel="Maria Ramos", contato="(99) 99999-0000"))
        self.assertIn("msg=", loc)
        with self.db() as c:
            a = c.execute("SELECT * FROM alunos WHERE matricula='2027100'").fetchone()
        self.assertEqual(a["data_nascimento"], "2012-05-10")
        self.assertEqual(a["responsavel"], "Maria Ramos")
        self.assertEqual(a["situacao"], "Ativo")
        self.s.aid = a["id"]

    # 3. professor com vinculo nao pode ser desativado
    def test_03_vinculo_bloqueia_desativacao(self):
        uid = self._id_usuario(P1_CPF)
        _, _, loc = self.coord.req("POST", "/usuarios/editar", {"csrf": self.coord.csrf(), "usuario_id": str(uid),
                                                                "nome": "Professora Ana Lima", "papel": "professor",
                                                                "ativo": "0"})
        self.assertIn("Retire os vínculos", erro_de(loc))
        with self.db() as c:
            self.assertEqual(c.execute("SELECT ativo FROM usuarios WHERE id=?", (uid,)).fetchone()["ativo"], 1)

    # 4. desativado perde a sessao e nao entra; reativado volta
    def test_04_desativar_bloqueia_acesso_e_reativar_devolve(self):
        prof = Cliente(self.porta)
        _, _, loc = prof.req("POST", "/login", {"cpf": P2_CPF, "senha": P2_SENHA, "escola_slug": SLUG})
        self.assertIn("/dashboard", loc)
        self.s.prof2 = prof
        uid = self._id_usuario(P2_CPF)
        self.coord.req("POST", "/usuarios/editar", {"csrf": self.coord.csrf(), "usuario_id": str(uid),
                                                    "nome": "Professor Bruno Dias", "papel": "professor", "ativo": "0"})
        st, _, loc = prof.req("GET", "/turmas")
        self.assertIn("login", loc, "sessao de usuario inativo deve ser encerrada")
        other = Cliente(self.porta)
        _, _, loc = other.req("POST", "/login", {"cpf": P2_CPF, "senha": P2_SENHA, "escola_slug": SLUG})
        self.assertNotIn("/dashboard", loc)
        self.coord.req("POST", "/usuarios/editar", {"csrf": self.coord.csrf(), "usuario_id": str(uid),
                                                    "nome": "Professor Bruno Dias", "papel": "professor", "ativo": "1"})
        _, _, loc = other.req("POST", "/login", {"cpf": P2_CPF, "senha": P2_SENHA, "escola_slug": SLUG})
        self.assertIn("/dashboard", loc)

    # 5. coordenacao nao pode desativar a propria conta
    def test_05_nao_desativa_a_propria_conta(self):
        uid = self._id_usuario(ADMIN_CPF)
        _, _, loc = self.coord.req("POST", "/usuarios/editar", {"csrf": self.coord.csrf(), "usuario_id": str(uid),
                                                                "nome": "Coordenacao Cadastro", "papel": "coordenador",
                                                                "ativo": "0"})
        self.assertIn("própria conta", erro_de(loc))

    # 6. transferido sai da turma, mas segue na lista de alunos
    def test_06_transferido_sai_da_turma(self):
        self.coord.req("POST", "/alunos/ficha", {"csrf": self.coord.csrf(), "aluno_id": str(self.s.aid),
                                                 "turma_id": str(self.s.tid), "nome": "Lucas Ramos",
                                                 "matricula": "2027100", "situacao": "Transferido"})
        _, html, _ = self.coord.req("GET", f"/turmas/{self.s.tid}")
        self.assertNotIn("Lucas Ramos", html)
        _, html, _ = self.coord.req("GET", "/alunos?situacao=Transferido")
        self.assertIn("Lucas Ramos", html)
        st, html, _ = self.coord.req("GET", f"/alunos/{self.s.aid}")
        self.assertEqual(st, 200)
        self.assertIn("Maria Ramos", html)
        st, html, _ = self.coord.req("GET", "/alunos")
        self.assertEqual(st, 200)
        self.assertIn("Novo aluno", html)

    # 7. professor ve so os proprios alunos e nao cadastra
    def test_07_professor_nao_cadastra_aluno(self):
        prof = Cliente(self.porta)
        prof.req("POST", "/login", {"cpf": P1_CPF, "senha": P1_SENHA, "escola_slug": SLUG})
        prof.req("POST", "/perfil/senha", {"csrf": prof.csrf(), "senha_atual": P1_SENHA,
                                           "nova_senha": NOVA, "confirmar_senha": NOVA})
        st, _, _ = prof.req("POST", "/alunos/ficha", {"csrf": prof.csrf(), "turma_id": str(self.s.tid),
                                                      "nome": "Intruso", "matricula": "9999"})
        self.assertEqual(st, 403)
        st, html, _ = prof.req("GET", "/alunos")
        self.assertEqual(st, 200)
        self.assertNotIn("Novo aluno", html)

    # 8. turma com registros nao e excluida; turma vazia e
    def test_08_excluir_turma_respeita_registros(self):
        _, _, loc = self.coord.req("POST", "/turmas/excluir", {"csrf": self.coord.csrf(), "turma_id": str(self.s.tid)})
        self.assertIn("não pode ser excluída", erro_de(loc))
        self.coord.req("POST", "/turmas/salvar", {"csrf": self.coord.csrf(), "nome": "Teste vazia", "serie": "",
                                                  "turno": "Tarde", "professor_id": "", "turma_id": ""})
        with self.db() as c:
            vazia = c.execute("SELECT id FROM turmas WHERE nome='Teste vazia'").fetchone()["id"]
        _, _, loc = self.coord.req("POST", "/turmas/excluir", {"csrf": self.coord.csrf(), "turma_id": str(vazia)})
        self.assertIn("Turma excluída", erro_de(loc))
        with self.db() as c:
            self.assertIsNone(c.execute("SELECT 1 FROM turmas WHERE id=?", (vazia,)).fetchone())

    # 9. senha provisoria obriga a troca no primeiro acesso
    def test_09_senha_provisoria_obriga_troca(self):
        uid = self._id_usuario(P2_CPF)
        self.coord.req("POST", "/usuarios/senha", {"csrf": self.coord.csrf(), "usuario_id": str(uid), "senha": "Provisoria9"})
        novo = Cliente(self.porta)
        _, _, loc = novo.req("POST", "/login", {"cpf": P2_CPF, "senha": "Provisoria9", "escola_slug": SLUG})
        self.assertIn("/dashboard", loc)
        _, _, loc = novo.req("GET", "/dashboard")
        self.assertIn("/perfil", loc)

    # 10. pagina de edicao mostra vinculos e a turma aparece no detalhe do professor
    def test_10_tela_de_edicao_mostra_vinculos(self):
        uid = self._id_usuario(P1_CPF)
        st, html, _ = self.coord.req("GET", f"/usuarios/{uid}")
        self.assertEqual(st, 200)
        self.assertIn("9º B (regente)", html)
        self.assertIn("9º B · Matemática", html)

    # 11. copia de seguranca e planilhas: so coordenacao; professor recebe 403
    def test_11_backup_e_exportacao(self):
        st, corpo, _ = self.coord.req("GET", "/backup")
        self.assertEqual(st, 200)
        self.assertTrue(corpo.startswith("SQLite format 3"))
        st, csv_txt, _ = self.coord.req("GET", "/exportar/alunos")
        self.assertEqual(st, 200)
        self.assertIn("Matrícula;Nome;Turma", csv_txt)
        st, html, _ = self.coord.req("GET", "/dados")
        self.assertEqual(st, 200)
        self.assertIn("Baixar cópia completa", html)
        prof = Cliente(self.porta)
        prof.req("POST", "/login", {"cpf": P1_CPF, "senha": NOVA, "escola_slug": SLUG})
        st, _, _ = prof.req("GET", "/backup")
        self.assertEqual(st, 403)
        st, _, _ = prof.req("GET", "/exportar/equipe")
        self.assertEqual(st, 403)


if __name__ == "__main__":
    unittest.main()
