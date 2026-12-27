"""Banco de dados do clone multi-escola (Professor Online / Diario de Classe).

Arquitetura de "trabalhar simultaneamente":
  Um unico banco, duas (ou mais) escolas do mesmo municipio.
  TODA tabela de negocio tem `escola_id` e nenhuma consulta retorna dados
  de outra escola: o filtro por escola acontece no servidor/sessao,
  nunca confiando apenas no que o navegador pediu.
"""
import csv
import hashlib
import io
import os
import secrets
import sqlite3

BASE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.environ.get("NAUBERT_DB", os.path.join(BASE, "data", "app.db"))

SCHEMA = """
CREATE TABLE IF NOT EXISTS escolas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug TEXT NOT NULL UNIQUE,
    nome TEXT NOT NULL,
    municipio TEXT NOT NULL DEFAULT 'Lago Verde/MA'
);
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER REFERENCES escolas(id),
    nome TEXT NOT NULL,
    cpf TEXT NOT NULL UNIQUE,
    senha_hash TEXT NOT NULL,
    salt TEXT NOT NULL,
    papel TEXT NOT NULL DEFAULT 'professor'
);
CREATE TABLE IF NOT EXISTS turmas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL REFERENCES escolas(id),
    nome TEXT NOT NULL,
    serie TEXT NOT NULL DEFAULT '',
    turno TEXT NOT NULL DEFAULT '',
    professor_id INTEGER REFERENCES usuarios(id),
    regente INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL REFERENCES escolas(id),
    turma_id INTEGER NOT NULL REFERENCES turmas(id),
    nome TEXT NOT NULL,
    matricula TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS diario_lancamentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    aluno_id INTEGER NOT NULL,
    turma_id INTEGER NOT NULL,
    data TEXT NOT NULL,
    presente INTEGER NOT NULL DEFAULT 1,
    nota REAL,
    UNIQUE(aluno_id, data)
);
CREATE TABLE IF NOT EXISTS avaliacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    turma_id INTEGER,
    titulo TEXT NOT NULL,
    tipo TEXT NOT NULL DEFAULT 'Prova',
    data TEXT,
    pendentes_correcao INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS comunicados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    titulo TEXT NOT NULL,
    corpo TEXT NOT NULL DEFAULT '',
    autor_id INTEGER,
    criado_em TEXT NOT NULL DEFAULT (datetime('now','localtime'))
);
CREATE TABLE IF NOT EXISTS sessoes (
    token TEXT PRIMARY KEY,
    csrf TEXT NOT NULL,
    usuario_id INTEGER NOT NULL,
    escola_id INTEGER NOT NULL,
    criado_em TEXT NOT NULL DEFAULT (datetime('now','localtime'))
);
"""


def conectar():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def hash_senha(senha, salt=None):
    salt = salt or secrets.token_hex(16)
    h = hashlib.pbkdf2_hmac("sha256", senha.encode(), bytes.fromhex(salt), 120_000)
    return h.hex(), salt


def verificar_senha(senha, hash_guardado, salt):
    calculado, _ = hash_senha(senha, salt)
    return secrets.compare_digest(calculado, hash_guardado)


def _usuario(conn, nome, cpf, senha, papel, escola_id):
    h, salt = hash_senha(senha)
    cur = conn.execute(
        "INSERT INTO usuarios (nome, cpf, senha_hash, salt, papel, escola_id) VALUES (?,?,?,?,?,?)",
        (nome, cpf, h, salt, papel, escola_id),
    )
    return cur.lastrowid


def init_db():
    conn = conectar()
    conn.executescript(SCHEMA)
    if conn.execute("SELECT COUNT(*) FROM escolas").fetchone()[0]:
        conn.close()
        return
    # --- Rede municipal: as duas escolas vivem no MESMO sistema/banco ---
    ea = conn.execute(
        "INSERT INTO escolas (slug, nome) VALUES (?,?)",
        ("pedro-martins-filho", "U I PEDRO MARTINS FILHO"),
    ).lastrowid
    eb = conn.execute(
        "INSERT INTO escolas (slug, nome) VALUES (?,?)",
        ("escola-exemplo", "CENTRO EDUCACIONAL EXEMPLO"),
    ).lastrowid

    prof_a = _usuario(conn, "Professor Demonstracao A", "11111111111", "prof123", "professor", ea)
    prof_b = _usuario(conn, "Professor Demonstracao B", "22222222222", "prof123", "professor", eb)
    # Gestor da rede (municipio): escola_id nulo = enxerga qualquer escola da rede
    _usuario(conn, "Gestor da Rede (demo)", "00000000000", "admin123", "gestor", None)

    t_a = conn.execute(
        "INSERT INTO turmas (escola_id, nome, serie, turno, professor_id, regente) VALUES (?,?,?,?,?,1)",
        (ea, "1º ANO A MATUTINO", "1º Ano", "Matutino", prof_a),
    ).lastrowid
    t_b = conn.execute(
        "INSERT INTO turmas (escola_id, nome, serie, turno, professor_id, regente) VALUES (?,?,?,?,?,1)",
        (eb, "1º ANO B VESPERTINO", "1º Ano", "Vespertino", prof_b),
    ).lastrowid

    nomes_a = ["Ana Beatriz Lima", "Arthur Souza", "Beatriz Rocha", "Cauã Pereira", "Davi Santos",
               "Eloá Ferreira", "Enzo Oliveira", "Giovanna Alves", "Heitor Costa", "Isabella Dias",
               "João Pedro Martins", "Laura Gomes", "Lucas Almeida", "Maria Clara Silva",
               "Miguel Rodrigues", "Valentina Moreira"]
    nomes_b = ["Alice Carvalho", "Bernardo Teixeira", "Cecília Ramos", "Daniel Cardoso",
               "Esther Barbosa", "Felipe Freitas", "Helena Araújo", "Igor Monteiro"]
    for i, n in enumerate(nomes_a, 1):
        conn.execute("INSERT INTO alunos (escola_id, turma_id, nome, matricula) VALUES (?,?,?,?)",
                     (ea, t_a, n, f"2026A{i:03d}"))
    for i, n in enumerate(nomes_b, 1):
        conn.execute("INSERT INTO alunos (escola_id, turma_id, nome, matricula) VALUES (?,?,?,?)",
                     (eb, t_b, n, f"2026B{i:03d}"))

    conn.execute("INSERT INTO avaliacoes (escola_id, turma_id, titulo, tipo, pendentes_correcao) VALUES (?,?,?,?,?)",
                 (ea, t_a, "Prova de Matematica - Unidade I", "Prova", 5))
    conn.execute("INSERT INTO avaliacoes (escola_id, turma_id, titulo, tipo, pendentes_correcao) VALUES (?,?,?,?,?)",
                 (eb, t_b, "Trabalho de Historia", "Trabalho", 2))
    conn.execute("INSERT INTO comunicados (escola_id, titulo, corpo, autor_id) VALUES (?,?,?,?)",
                 (ea, "Bem-vindos ao ano letivo", "Comunicado da escola Pedro Martins Filho.", prof_a))
    conn.execute("INSERT INTO comunicados (escola_id, titulo, corpo, autor_id) VALUES (?,?,?,?)",
                 (eb, "Reuniao pedagogica", "Comunicado exclusivo do Centro Educacional Exemplo.", prof_b))
    conn.commit()
    conn.close()


# ------------------------- consultas (sempre com escola_id) -------------------------
def escolas(conn):
    return conn.execute(
        """SELECT e.*, (SELECT COUNT(*) FROM turmas t WHERE t.escola_id=e.id) turmas,
                  (SELECT COUNT(*) FROM alunos a WHERE a.escola_id=e.id) alunos,
                  (SELECT COUNT(*) FROM comunicados c WHERE c.escola_id=e.id) comunicados
           FROM escolas e ORDER BY e.nome"""
    ).fetchall()


def escola_por_slug(conn, slug):
    return conn.execute("SELECT * FROM escolas WHERE slug=?", (slug,)).fetchone()


def turmas_da_escola(conn, escola_id, professor_id=None):
    if professor_id:
        return conn.execute(
            "SELECT * FROM turmas WHERE escola_id=? AND professor_id=? ORDER BY nome",
            (escola_id, professor_id),
        ).fetchall()
    return conn.execute("SELECT * FROM turmas WHERE escola_id=? ORDER BY nome", (escola_id,)).fetchall()


def turma(conn, escola_id, turma_id):
    return conn.execute("SELECT * FROM turmas WHERE id=? AND escola_id=?", (turma_id, escola_id)).fetchone()


def alunos_da_turma(conn, escola_id, turma_id):
    return conn.execute(
        "SELECT * FROM alunos WHERE turma_id=? AND escola_id=? ORDER BY nome", (turma_id, escola_id)
    ).fetchall()


def comunicados(conn_, escola_id):
    return conn_.execute(
        "SELECT c.*, u.nome autor FROM comunicados c LEFT JOIN usuarios u ON u.id=c.autor_id "
        "WHERE c.escola_id=? ORDER BY c.id DESC", (escola_id,)
    ).fetchall()


def avaliacoes(conn, escola_id):
    return conn.execute("SELECT * FROM avaliacoes WHERE escola_id=? ORDER BY titulo", (escola_id,)).fetchall()


def resumo_escola(conn, escola_id, professor_id=None):
    turmas = turmas_da_escola(conn, escola_id, professor_id)
    ids = [t["id"] for t in turmas]
    alunos = 0
    if ids:
        alunos = conn.execute(
            f"SELECT COUNT(*) FROM alunos WHERE escola_id=? AND turma_id IN ({','.join('?'*len(ids))})",
            [escola_id, *ids],
        ).fetchone()[0]
    pendentes = conn.execute(
        "SELECT COALESCE(SUM(pendentes_correcao),0) FROM avaliacoes WHERE escola_id=?", (escola_id,)
    ).fetchone()[0]
    hoje = conn.execute(
        "SELECT COUNT(DISTINCT turma_id) FROM diario_lancamentos WHERE escola_id=? AND data=date('now','localtime')",
        (escola_id,),
    ).fetchone()[0]
    return {"turmas": len(turmas), "alunos": alunos, "pendentes": pendentes, "aulas_hoje": hoje or "-"}


def lancamentos(conn, escola_id, turma_id, data):
    rows = conn.execute(
        "SELECT * FROM diario_lancamentos WHERE escola_id=? AND turma_id=? AND data=?",
        (escola_id, turma_id, data),
    ).fetchall()
    return {r["aluno_id"]: r for r in rows}


def salvar_diario(conn, escola_id, turma_id, data, form):
    """form: dict com presente_<id>='on' / nota_<id>."""
    for aluno in alunos_da_turma(conn, escola_id, turma_id):
        presente = 1 if form.get(f"presente_{aluno['id']}") else 0
        nota_raw = (form.get(f"nota_{aluno['id']}") or "").replace(",", ".")
        try:
            nota = float(nota_raw) if nota_raw not in ("", None) else None
        except ValueError:
            nota = None
        conn.execute(
            """INSERT INTO diario_lancamentos (escola_id, aluno_id, turma_id, data, presente, nota)
               VALUES (?,?,?,?,?,?)
               ON CONFLICT(aluno_id, data) DO UPDATE SET presente=excluded.presente, nota=excluded.nota""",
            (escola_id, aluno["id"], turma_id, data, presente, nota),
        )
    conn.commit()


def importar_alunos_csv(conn, escola_id, texto):
    """Ponte com o sistema oficial: cole aqui o CSV exportado do EduGestao.

    Colunas aceitas (separador ; ou ,): nome;matricula;turma
    Turma que nao existir e criada dentro DESTA escola.
    """
    linhas = [l for l in texto.strip().splitlines() if l.strip()]
    if not linhas:
        return {"inseridos": 0, "ignorados": 0, "turmas_criadas": 0}
    sep = ";" if ";" in linhas[0] else ","
    leitor = csv.DictReader(io.StringIO("\n".join(linhas)), delimiter=sep)
    inseridos = ignorados = turmas_criadas = 0
    for linha in leitor:
        nome = (linha.get("nome") or "").strip()
        matricula = (linha.get("matricula") or "").strip()
        turma_nome = (linha.get("turma") or "Turma importada").strip()
        if not nome:
            ignorados += 1
            continue
        t = conn.execute("SELECT id FROM turmas WHERE escola_id=? AND nome=?", (escola_id, turma_nome)).fetchone()
        if not t:
            turma_id = conn.execute(
                "INSERT INTO turmas (escola_id, nome) VALUES (?,?)", (escola_id, turma_nome)
            ).lastrowid
            turmas_criadas += 1
        else:
            turma_id = t["id"]
        if matricula and conn.execute(
            "SELECT 1 FROM alunos WHERE escola_id=? AND matricula=?", (escola_id, matricula)
        ).fetchone():
            ignorados += 1
            continue
        conn.execute("INSERT INTO alunos (escola_id, turma_id, nome, matricula) VALUES (?,?,?,?)",
                     (escola_id, turma_id, nome, matricula))
        inseridos += 1
    conn.commit()
    return {"inseridos": inseridos, "ignorados": ignorados, "turmas_criadas": turmas_criadas}
