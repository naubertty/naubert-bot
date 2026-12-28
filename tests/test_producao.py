"""Testes do modo producao (sem demonstracao): primeiro acesso, senha, bimestre, login.

Rodar:  python3 -m unittest discover -s tests -v
"""
import http.client
import os
import re
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer

_TMP = tempfile.mkdtemp(prefix="po-test-")
os.environ.update({
    "NAUBERT_DB": os.path.join(_TMP, "test.db"),
    "MODO_DEMO": "0",
    "ESCOLA_NOME": "Escola Teste Municipal",
    "MUNICIPIO": "Bacabal/MA",
    "ANO_LETIVO": "2027",
    "ADMIN_CPF": "52998224725",
    "ADMIN_NOME": "Coordenacao Teste",
    "ADMIN_SENHA": "senhaInicial1",
})
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

import app  # noqa: E402
import config  # noqa: E402
import db  # noqa: E402


class ConfiguracaoProducao(unittest.TestCase):
    def test_modo_producao_e_ano(self):
        self.assertFalse(config.MODO_DEMO)
        self.assertEqual(config.ANO_LETIVO, 2027)
        self.assertEqual(config.NOME_ESCOLA, "Escola Teste Municipal")
        self.assertEqual(config.ESCOLA_SLUG, "escola-teste-municipal")

    def test_validar_rejeita_senha_curta(self):
        original = config.ADMIN_SENHA
        try:
            config.ADMIN_SENHA = "curta"
            with self.assertRaises(ValueError):
                config.validar()
        finally:
            config.ADMIN_SENHA = original


class BancoProducao(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        db.init_db()

    def test_sem_dados_de_demonstracao(self):
        conn = db.conectar()
        try:
            escolas = conn.execute("SELECT slug, nome FROM escolas").fetchall()
            self.assertEqual([e["slug"] for e in escolas], ["escola-teste-municipal"])
            self.assertIsNone(conn.execute("SELECT 1 FROM usuarios WHERE cpf='11111111111'").fetchone())
            self.assertIsNone(conn.execute("SELECT 1 FROM usuarios WHERE cpf='00000000000'").fetchone())
            admin = conn.execute("SELECT * FROM usuarios WHERE cpf=?", (config.ADMIN_CPF,)).fetchone()
            self.assertEqual(admin["papel"], "coordenador")
            self.assertEqual(admin["trocar_senha"], 1)
            ano = db.ano_ativo(conn, admin["escola_id"])
            self.assertEqual(ano["ano"], 2027)
        finally:
            conn.close()

    def test_troca_de_senha(self):
        conn = db.conectar()
        try:
            uid = conn.execute("SELECT id FROM usuarios WHERE cpf=?", (config.ADMIN_CPF,)).fetchone()["id"]
            self.assertIn("atual", db.trocar_senha(conn, uid, "errada123", "nova12345").lower())
            self.assertIn("8", db.trocar_senha(conn, uid, config.ADMIN_SENHA, "abc1"))
            self.assertIn("letras", db.trocar_senha(conn, uid, config.ADMIN_SENHA, "12345678"))
            self.assertEqual(db.trocar_senha(conn, uid, config.ADMIN_SENHA, "NovaSenha2027"), "")
            u = conn.execute("SELECT * FROM usuarios WHERE id=?", (uid,)).fetchone()
            self.assertEqual(u["trocar_senha"], 0)
            self.assertTrue(db.verificar_senha("NovaSenha2027", u["senha_hash"], u["salt"]))
            # volta a senha inicial para os testes de HTTP
            db.trocar_senha(conn, uid, "NovaSenha2027", config.ADMIN_SENHA)
            conn.execute("UPDATE usuarios SET trocar_senha=1 WHERE id=?", (uid,))
            conn.commit()
        finally:
            conn.close()

    def test_mudar_nome_nao_duplica_escola(self):
        """Trocar ESCOLA_NOME/ESCOLA_SLUG depois do deploy reaproveita a escola existente."""
        original = (config.NOME_ESCOLA, config.ESCOLA_SLUG)
        conn = db.conectar()
        try:
            config.NOME_ESCOLA, config.ESCOLA_SLUG = "Nome Novo da Escola", "nome-novo-escola"
            db._bootstrap_producao(conn)
            escolas = conn.execute("SELECT slug, nome FROM escolas").fetchall()
            self.assertEqual(len(escolas), 1)
            self.assertEqual(escolas[0]["slug"], "nome-novo-escola")
            # desfaz para os demais testes
            config.NOME_ESCOLA, config.ESCOLA_SLUG = original
            db._bootstrap_producao(conn)
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM escolas").fetchone()[0], 1)
        finally:
            config.NOME_ESCOLA, config.ESCOLA_SLUG = original
            conn.close()

    def test_bimestre_fechado_bloqueia_e_reabre(self):
        conn = db.conectar()
        try:
            eid = conn.execute("SELECT id FROM escolas WHERE slug='escola-teste-municipal'").fetchone()["id"]
            uid = conn.execute("SELECT id FROM usuarios WHERE cpf=?", (config.ADMIN_CPF,)).fetchone()["id"]
            self.assertIsNone(db.mensagem_bloqueio(conn, eid, data="2027-03-10"))
            self.assertTrue(db.fechar_bimestre(conn, eid, uid, 2027, "1º Bimestre", True))
            self.assertIn("fechado", db.mensagem_bloqueio(conn, eid, data="2027-03-10"))
            self.assertIsNone(db.mensagem_bloqueio(conn, eid, data="2027-08-10"))
            self.assertIn("fechado", db.mensagem_bloqueio(conn, eid, bimestre="1º Bimestre"))
            self.assertIn("1º Bimestre", db.aviso_bimestres(conn, eid))
            self.assertFalse(db.fechar_bimestre(conn, eid, uid, 2027, "5º Bimestre", True))
            self.assertTrue(db.fechar_bimestre(conn, eid, uid, 2027, "1º Bimestre", False))
            self.assertIsNone(db.mensagem_bloqueio(conn, eid, data="2027-03-10"))
            self.assertIsNone(db.aviso_bimestres(conn, eid))
        finally:
            conn.close()


class LimiteDeTentativas(unittest.TestCase):
    def test_bloqueia_apos_muitas_falhas(self):
        chave = "cpf:99999999999"
        app._limpar_falhas(chave)
        for _ in range(app.LIMITE_FALHAS_CPF):
            self.assertFalse(app._muitas_falhas(chave, app.LIMITE_FALHAS_CPF))
            app._registrar_falha(chave)
        self.assertTrue(app._muitas_falhas(chave, app.LIMITE_FALHAS_CPF))
        app._limpar_falhas(chave)
        self.assertFalse(app._muitas_falhas(chave, app.LIMITE_FALHAS_CPF))


class FluxoHTTP(unittest.TestCase):
    """Servidor real: demo desligada, primeiro acesso forcado e troca de senha."""

    @classmethod
    def setUpClass(cls):
        cls.servidor = ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
        cls.porta = cls.servidor.server_address[1]
        threading.Thread(target=cls.servidor.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def pedir(self, metodo, caminho, corpo=None, cookie=None):
        con = http.client.HTTPConnection("127.0.0.1", self.porta, timeout=10)
        headers = {}
        if cookie:
            headers["Cookie"] = cookie
        if corpo is not None:
            corpo = "&".join(f"{k}={v}" for k, v in corpo.items())
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        con.request(metodo, caminho, body=corpo, headers=headers)
        r = con.getresponse()
        dados = r.read().decode("utf-8", "replace")
        cabecalhos = r.getheaders()
        con.close()
        return r.status, dict(cabecalhos), dados, cabecalhos

    def test_demo_desligada(self):
        status, cab, _, _ = self.pedir("GET", "/login-demo/maria")
        self.assertEqual(status, 302)
        self.assertTrue(cab["Location"].startswith("/login"))
        _, _, corpo_login, _ = self.pedir("GET", "/login")
        self.assertNotIn("login-demo", corpo_login)
        self.assertNotIn("prof123", corpo_login)

    def test_primeiro_acesso_obriga_troca_de_senha(self):
        status, cab, _, cabs = self.pedir("POST", "/login", {
            "cpf": config.ADMIN_CPF, "senha": config.ADMIN_SENHA, "escola_slug": config.ESCOLA_SLUG})
        self.assertEqual(status, 302)
        cookie = next(v for k, v in cabs if k == "Set-Cookie" and v.startswith("sessao=")).split(";")[0]
        status, cab, _, _ = self.pedir("GET", "/dashboard", cookie=cookie)
        self.assertEqual(status, 302)
        self.assertIn("/perfil", cab["Location"])
        status, _, html, _ = self.pedir("GET", "/perfil", cookie=cookie)
        self.assertEqual(status, 200)
        self.assertIn("senha provisória", html)
        csrf = re.search(r'name="csrf" value="([^"]+)"', html).group(1)
        status, cab, _, _ = self.pedir("POST", "/perfil/senha", {
            "csrf": csrf, "senha_atual": config.ADMIN_SENHA,
            "nova_senha": "OutraSenha2027", "confirmar_senha": "OutraSenha2027"}, cookie=cookie)
        self.assertEqual(status, 302)
        status, _, _, _ = self.pedir("GET", "/dashboard", cookie=cookie)
        self.assertEqual(status, 200)
        # devolve a senha inicial para nao atrapalhar outros testes
        conn = db.conectar()
        uid = conn.execute("SELECT id FROM usuarios WHERE cpf=?", (config.ADMIN_CPF,)).fetchone()["id"]
        db.trocar_senha(conn, uid, "OutraSenha2027", config.ADMIN_SENHA)
        conn.execute("UPDATE usuarios SET trocar_senha=1 WHERE id=?", (uid,))
        conn.commit()
        conn.close()

    def test_bloqueio_por_tentativas(self):
        cpf_falso = "11122233344"
        for _ in range(app.LIMITE_FALHAS_CPF):
            self.pedir("POST", "/login", {"cpf": cpf_falso, "senha": "errada", "escola_slug": config.ESCOLA_SLUG})
        status, cab, _, _ = self.pedir("POST", "/login", {
            "cpf": cpf_falso, "senha": "errada", "escola_slug": config.ESCOLA_SLUG})
        self.assertEqual(status, 302)
        self.assertIn("Muitas", urllib_unquote(cab["Location"]))


def urllib_unquote(texto):
    import urllib.parse
    return urllib.parse.unquote_plus(texto)


if __name__ == "__main__":
    unittest.main()
