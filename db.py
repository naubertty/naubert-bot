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
import re
import os
import secrets
import sqlite3
from datetime import date, datetime, timedelta

import config
import calendario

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
    regente INTEGER NOT NULL DEFAULT 0,
    ano INTEGER NOT NULL DEFAULT 2026
);
CREATE TABLE IF NOT EXISTS anos_letivos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL REFERENCES escolas(id),
    ano INTEGER NOT NULL,
    inicio TEXT NOT NULL DEFAULT '',
    fim TEXT NOT NULL DEFAULT '',
    ativo INTEGER NOT NULL DEFAULT 0,
    UNIQUE(escola_id, ano)
);
CREATE TABLE IF NOT EXISTS auditoria (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    usuario_id INTEGER,
    acao TEXT NOT NULL DEFAULT '',
    detalhe TEXT NOT NULL DEFAULT '',
    criado_em TEXT NOT NULL DEFAULT (datetime('now','localtime'))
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
    justificada INTEGER NOT NULL DEFAULT 0,
    nota REAL,
    UNIQUE(aluno_id, data)
);
CREATE TABLE IF NOT EXISTS avaliacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    turma_id INTEGER,
    titulo TEXT NOT NULL,
    tipo TEXT NOT NULL DEFAULT 'Prova',
    disciplina TEXT NOT NULL DEFAULT 'Matemática',
    bimestre TEXT NOT NULL DEFAULT '1º Bimestre',
    descricao TEXT NOT NULL DEFAULT '',
    data TEXT,
    pendentes_correcao INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS recuperacao_final (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    turma_id INTEGER NOT NULL,
    disciplina TEXT NOT NULL,
    aluno_id INTEGER NOT NULL,
    nota REAL NOT NULL,
    UNIQUE(turma_id, disciplina, aluno_id)
);
CREATE TABLE IF NOT EXISTS calendario_eventos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    ano INTEGER NOT NULL,
    tipo TEXT NOT NULL,
    titulo TEXT NOT NULL,
    data_ini TEXT NOT NULL,
    data_fim TEXT NOT NULL,
    dia_letivo INTEGER
);
CREATE TABLE IF NOT EXISTS notas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    avaliacao_id INTEGER NOT NULL REFERENCES avaliacoes(id),
    aluno_id INTEGER NOT NULL,
    turma_id INTEGER NOT NULL,
    nota REAL NOT NULL,
    UNIQUE(avaliacao_id, aluno_id)
);
CREATE TABLE IF NOT EXISTS planos_aula (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    turma_id INTEGER NOT NULL,
    professor_id INTEGER,
    disciplina TEXT NOT NULL DEFAULT '',
    duracao TEXT NOT NULL DEFAULT '2 aulas de 50 min',
    data_aula TEXT NOT NULL DEFAULT '',
    unidade_tematica TEXT NOT NULL DEFAULT '',
    objeto_conhecimento TEXT NOT NULL DEFAULT '',
    habilidade_bncc TEXT NOT NULL DEFAULT '',
    objetivo TEXT NOT NULL DEFAULT '',
    conteudo TEXT NOT NULL DEFAULT '',
    metodologia TEXT NOT NULL DEFAULT '',
    recursos TEXT NOT NULL DEFAULT '',
    atividade_avaliativa TEXT NOT NULL DEFAULT '',
    adaptacoes TEXT NOT NULL DEFAULT '',
    referencia TEXT NOT NULL DEFAULT '',
    parecer TEXT NOT NULL DEFAULT '',
    parecer_por INTEGER,
    status TEXT NOT NULL DEFAULT 'Rascunho',
    criado_em TEXT NOT NULL DEFAULT (datetime('now','localtime')),
    atualizado_em TEXT NOT NULL DEFAULT (datetime('now','localtime'))
);
CREATE TABLE IF NOT EXISTS aulas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    turma_id INTEGER NOT NULL,
    professor_id INTEGER,
    disciplina TEXT NOT NULL DEFAULT '',
    data TEXT NOT NULL,
    quantidade INTEGER NOT NULL DEFAULT 1,
    conteudo TEXT NOT NULL DEFAULT '',
    observacoes TEXT NOT NULL DEFAULT '',
    criado_em TEXT NOT NULL DEFAULT (datetime('now','localtime'))
);
CREATE TABLE IF NOT EXISTS comunicados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    titulo TEXT NOT NULL,
    corpo TEXT NOT NULL DEFAULT '',
    autor_id INTEGER,
    criado_em TEXT NOT NULL DEFAULT (datetime('now','localtime'))
);
CREATE TABLE IF NOT EXISTS bimestres_fechados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL,
    ano INTEGER NOT NULL,
    bimestre TEXT NOT NULL,
    fechado_por INTEGER,
    fechado_em TEXT NOT NULL DEFAULT (datetime('now','localtime')),
    UNIQUE(escola_id, ano, bimestre)
);
CREATE TABLE IF NOT EXISTS turma_disciplinas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL REFERENCES escolas(id),
    turma_id INTEGER NOT NULL REFERENCES turmas(id),
    disciplina TEXT NOT NULL,
    professor_id INTEGER REFERENCES usuarios(id),
    UNIQUE(turma_id, disciplina)
);
CREATE TABLE IF NOT EXISTS horarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL REFERENCES escolas(id),
    turma_id INTEGER NOT NULL REFERENCES turmas(id),
    dia INTEGER NOT NULL,
    aula INTEGER NOT NULL,
    hora TEXT NOT NULL DEFAULT '',
    disciplina TEXT NOT NULL,
    professor_id INTEGER REFERENCES usuarios(id),
    UNIQUE(turma_id, dia, aula)
);
CREATE TABLE IF NOT EXISTS disciplinas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    escola_id INTEGER NOT NULL REFERENCES escolas(id),
    nome TEXT NOT NULL,
    carga_horaria INTEGER NOT NULL DEFAULT 0,
    ativa INTEGER NOT NULL DEFAULT 1,
    UNIQUE(escola_id, nome)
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


DISCIPLINAS = ["Língua Portuguesa", "Matemática", "Ciências", "História", "Geografia",
               "Arte", "Educação Física", "Inglês", "Ensino Religioso"]
BIMESTRES = ["1º Bimestre", "2º Bimestre", "3º Bimestre", "4º Bimestre"]
STATUS_PLANO = ["Rascunho", "Pendente", "Validado", "Devolvido"]

ESCOLA_PRINCIPAL_SLUG = "escola-paroquial-padre-pio"
ESCOLA_PRINCIPAL_NOME = "ESCOLA PAROQUIAL PADRE PIO"
ESCOLA_PRINCIPAL_SLUG_ANTIGO = "pedro-martins-filho"
ESCOLA_PRINCIPAL_NOME_ANTIGO = "U I PEDRO MARTINS FILHO"
# Regra escolar FICTÍCIA/de demonstração (ajustável à norma da rede):
MEDIA_APROVACAO = float(config.MEDIA_MINIMA)
MEDIA_RECUPERACAO_MIN = 4.0
FREQUENCIA_MINIMA = 75.0

NOMES_FICTICIOS = {
    "11111111111": "Maria José da Silva",
    "22222222222": "Carlos Eduardo Pereira",
    "00000000000": "Ana Paula Ribeiro",
}

# Coordenacao pedagogica ficticia (uma por escola): valida/devolve planos de aula.
COORDENADORES_DEMO = [
    ("escola-paroquial-padre-pio", "Fernanda Costa", "33333333333", "coord123"),
    ("escola-exemplo", "Ricardo Almeida", "44444444444", "coord123"),
]


def _migrar(conn):
    """Adiciona colunas/tabelas novas a bancos criados nas versoes anteriores."""
    conn.executescript(SCHEMA)
    extras = {
        "diario_lancamentos": [("justificada", "INTEGER NOT NULL DEFAULT 0")],
        "avaliacoes": [("disciplina", "TEXT NOT NULL DEFAULT 'Matemática'"),
                       ("bimestre", "TEXT NOT NULL DEFAULT '1º Bimestre'"),
                       ("peso", "REAL NOT NULL DEFAULT 1"),
                       ("descricao", "TEXT NOT NULL DEFAULT ''")],
        "planos_aula": [("parecer", "TEXT NOT NULL DEFAULT ''"),
                        ("parecer_por", "INTEGER"),
                        ("tipo_periodo", "TEXT NOT NULL DEFAULT 'Bimestral'"),
                        ("periodo", "TEXT NOT NULL DEFAULT ''"),
                        ("nivel_ensino", "TEXT NOT NULL DEFAULT ''"),
                        ("competencias", "TEXT NOT NULL DEFAULT ''"),
                        ("arquivo_nome", "TEXT NOT NULL DEFAULT ''"),
                        ("arquivo_caminho", "TEXT NOT NULL DEFAULT ''")],
        "usuarios": [("trocar_senha", "INTEGER NOT NULL DEFAULT 0"), ("ativo", "INTEGER NOT NULL DEFAULT 1"),
                     ("rg", "TEXT NOT NULL DEFAULT ''"), ("email", "TEXT NOT NULL DEFAULT ''"),
                     ("telefone", "TEXT NOT NULL DEFAULT ''"), ("celular", "TEXT NOT NULL DEFAULT ''"),
                     ("data_admissao", "TEXT NOT NULL DEFAULT ''"), ("formacao", "TEXT NOT NULL DEFAULT ''"),
                     ("especializacao", "TEXT NOT NULL DEFAULT ''"), ("cep", "TEXT NOT NULL DEFAULT ''"),
                     ("logradouro", "TEXT NOT NULL DEFAULT ''"), ("numero", "TEXT NOT NULL DEFAULT ''"),
                     ("complemento", "TEXT NOT NULL DEFAULT ''"), ("bairro", "TEXT NOT NULL DEFAULT ''"),
                     ("cidade", "TEXT NOT NULL DEFAULT ''"), ("uf", "TEXT NOT NULL DEFAULT ''"),
                     ("observacoes", "TEXT NOT NULL DEFAULT ''"), ("foto", "TEXT NOT NULL DEFAULT ''")],
        "turmas": [("ano", "INTEGER NOT NULL DEFAULT 2026"), ("vagas", "INTEGER NOT NULL DEFAULT 40"),
                   ("status", "TEXT NOT NULL DEFAULT 'Ativa'"), ("observacoes", "TEXT NOT NULL DEFAULT ''")],
        "horarios": [("sala", "TEXT NOT NULL DEFAULT ''"), ("hora_fim", "TEXT NOT NULL DEFAULT ''")],
        "alunos": [("data_nascimento", "TEXT NOT NULL DEFAULT ''"), ("responsavel", "TEXT NOT NULL DEFAULT ''"),
                   ("contato", "TEXT NOT NULL DEFAULT ''"), ("situacao", "TEXT NOT NULL DEFAULT 'Ativo'")],
    }
    for tabela, colunas in extras.items():
        atuais = {r[1] for r in conn.execute(f"PRAGMA table_info({tabela})")}
        for nome, definicao in colunas:
            if nome not in atuais:
                conn.execute(f"ALTER TABLE {tabela} ADD COLUMN {nome} {definicao}")
    # Status do planejamento no padrao da referencia (Validado/Pendente/Devolvido).
    conn.execute("UPDATE planos_aula SET status='Validado' WHERE status='Aprovado'")
    conn.execute("UPDATE planos_aula SET status='Pendente' WHERE status IN ('Em revisão','Em revisao')")


def _atualizar_escola_principal(conn):
    """Renomeia a escola principal em bancos demo ja criados (id preservado)."""
    row = conn.execute(
        "SELECT id FROM escolas WHERE slug=? OR nome=? ORDER BY id LIMIT 1",
        (ESCOLA_PRINCIPAL_SLUG_ANTIGO, ESCOLA_PRINCIPAL_NOME_ANTIGO),
    ).fetchone()
    if not row:
        return
    conflito = conn.execute(
        "SELECT id FROM escolas WHERE slug=? AND id<>?", (ESCOLA_PRINCIPAL_SLUG, row["id"])
    ).fetchone()
    if conflito:
        conn.execute("UPDATE escolas SET nome=? WHERE id=?", (ESCOLA_PRINCIPAL_NOME, row["id"]))
    else:
        conn.execute("UPDATE escolas SET slug=?, nome=? WHERE id=?",
                     (ESCOLA_PRINCIPAL_SLUG, ESCOLA_PRINCIPAL_NOME, row["id"]))
    conn.execute(
        "UPDATE comunicados SET corpo=replace(corpo, 'Pedro Martins Filho', 'Escola Paroquial Padre Pio') "
        "WHERE escola_id=?", (row["id"],))
    conn.commit()


def _nomes_ficticios(conn):
    for cpf, nome in NOMES_FICTICIOS.items():
        conn.execute("UPDATE usuarios SET nome=? WHERE cpf=?", (nome, cpf))


def _bimestre_atual():
    return BIMESTRES[(date.today().month - 1) // 3]


def _dias_letivos_passados(qtd):
    dias, d = [], date.today()
    while len(dias) < qtd:
        if d.weekday() < 5:
            dias.append(d.isoformat())
        d -= timedelta(days=1)
    return sorted(dias)


def _garantir_coordenadores(conn):
    for slug, nome, cpf, senha in COORDENADORES_DEMO:
        esc = conn.execute("SELECT id FROM escolas WHERE slug=?", (slug,)).fetchone()
        if esc and not conn.execute("SELECT id FROM usuarios WHERE cpf=?", (cpf,)).fetchone():
            _usuario(conn, nome, cpf, senha, "coordenador", esc["id"])
    conn.commit()


# ------------------------- ano letivo / usuarios / auditoria -------------------------
PAPEIS = ["professor", "coordenador", "gestor"]
SITUACOES_ALUNO = ["Ativo", "Transferido", "Desistente"]
ANO_PADRAO_INICIO = {2026: ("2026-02-09", "2026-12-18"), 2027: ("2027-02-03", "2027-12-17")}


def garantir_anos(conn):
    """Cada escola tem anos letivos configuraveis; o ano de config.ANO_LETIVO nasce ativo."""
    if config.MODO_DEMO:
        anos = ANO_PADRAO_INICIO
    else:
        anos = {config.ANO_LETIVO: (config.ANO_INICIO, config.ANO_FIM)}
    for esc in conn.execute("SELECT id FROM escolas").fetchall():
        for ano, (ini, fim) in anos.items():
            conn.execute(
                "INSERT OR IGNORE INTO anos_letivos (escola_id, ano, inicio, fim, ativo) VALUES (?,?,?,?,?)",
                (esc["id"], ano, ini, fim, 1 if ano == config.ANO_LETIVO else 0))
        if not conn.execute("SELECT id FROM anos_letivos WHERE escola_id=? AND ativo=1", (esc["id"],)).fetchone():
            conn.execute("UPDATE anos_letivos SET ativo=1 WHERE escola_id=? AND ano=?", (esc["id"], config.ANO_LETIVO))
    conn.commit()


def ano_ativo(conn, escola_id):
    row = conn.execute("SELECT * FROM anos_letivos WHERE escola_id=? AND ativo=1", (escola_id,)).fetchone()
    if row:
        return row
    return conn.execute("SELECT * FROM anos_letivos WHERE escola_id=? ORDER BY ano DESC LIMIT 1", (escola_id,)).fetchone()


def listar_anos(conn, escola_id):
    return conn.execute(
        """SELECT a.*, (SELECT COUNT(*) FROM turmas t WHERE t.escola_id=a.escola_id AND t.ano=a.ano) turmas
           FROM anos_letivos a WHERE a.escola_id=? ORDER BY a.ano""", (escola_id,)).fetchall()


def ativar_ano(conn, escola_id, ano_id):
    row = conn.execute("SELECT * FROM anos_letivos WHERE id=? AND escola_id=?", (ano_id, escola_id)).fetchone()
    if not row:
        return False
    conn.execute("UPDATE anos_letivos SET ativo=0 WHERE escola_id=?", (escola_id,))
    conn.execute("UPDATE anos_letivos SET ativo=1 WHERE id=?", (ano_id,))
    conn.commit()
    return True


def salvar_ano(conn, escola_id, form):
    try:
        ano = int(form.get("ano") or 0)
    except ValueError:
        return None
    inicio, fim = (form.get("inicio") or "").strip(), (form.get("fim") or "").strip()
    if ano < 2020 or ano > 2100 or not inicio or not fim:
        return None
    existente = conn.execute("SELECT * FROM anos_letivos WHERE escola_id=? AND ano=?", (escola_id, ano)).fetchone()
    if existente:
        conn.execute("UPDATE anos_letivos SET inicio=?, fim=? WHERE id=?", (inicio, fim, existente["id"]))
        conn.commit()
        return existente["id"]
    cur = conn.execute("INSERT INTO anos_letivos (escola_id, ano, inicio, fim, ativo) VALUES (?,?,?,?,0)",
                       (escola_id, ano, inicio, fim))
    conn.commit()
    if form.get("clonar"):
        virada_ano(conn, escola_id, ano)
    return cur.lastrowid


def virada_ano(conn, escola_id, ano_destino):
    """Copia turmas+alunos do ano mais recente com turmas para o ano destino (promocao)."""
    if conn.execute("SELECT COUNT(*) FROM turmas WHERE escola_id=? AND ano=?", (escola_id, ano_destino)).fetchone()[0]:
        return 0
    origem = conn.execute(
        "SELECT ano FROM turmas WHERE escola_id=? AND ano<>? GROUP BY ano ORDER BY ano DESC LIMIT 1",
        (escola_id, ano_destino)).fetchone()
    if not origem:
        return 0
    clonadas = 0
    for t in conn.execute("SELECT * FROM turmas WHERE escola_id=? AND ano=? ORDER BY id", (escola_id, origem["ano"])).fetchall():
        nova = conn.execute(
            "INSERT INTO turmas (escola_id, nome, serie, turno, professor_id, regente, ano) VALUES (?,?,?,?,?,?,?)",
            (escola_id, t["nome"], t["serie"], t["turno"], t["professor_id"], t["regente"], ano_destino)).lastrowid
        for a in conn.execute("SELECT * FROM alunos WHERE turma_id=? AND escola_id=?", (t["id"], escola_id)).fetchall():
            conn.execute("INSERT INTO alunos (escola_id, turma_id, nome, matricula) VALUES (?,?,?,?)",
                         (escola_id, nova, a["nome"], a["matricula"]))
        clonadas += 1
    conn.commit()
    return clonadas


def criar_usuario(conn, escola_id, nome, cpf, senha, papel):
    cpf = "".join(c for c in (cpf or "") if c.isdigit())
    nome = (nome or "").strip()
    if len(nome) < 3:
        return None, "Informe o nome completo."
    if len(cpf) != 11:
        return None, "CPF deve ter 11 digitos."
    if papel not in PAPEIS:
        return None, "Papel invalido."
    if len(senha or "") < 8:
        return None, "Senha com pelo menos 8 caracteres."
    if conn.execute("SELECT id FROM usuarios WHERE cpf=?", (cpf,)).fetchone():
        return None, "Ja existe usuario com este CPF."
    uid = _usuario(conn, nome, cpf, senha, papel, escola_id, trocar=1)
    conn.commit()
    return uid, ""


def listar_usuarios(conn, escola_id):
    return conn.execute(
        """SELECT u.*, e.nome escola_nome FROM usuarios u LEFT JOIN escolas e ON e.id=u.escola_id
           WHERE u.escola_id=? OR u.escola_id IS NULL ORDER BY CASE WHEN u.escola_id IS NULL THEN 1 ELSE 0 END, u.nome""",
        (escola_id,)).fetchall()


def auditar(conn, escola_id, usuario_id, acao, detalhe=""):
    try:
        conn.execute("INSERT INTO auditoria (escola_id, usuario_id, acao, detalhe) VALUES (?,?,?,?)",
                     (escola_id, usuario_id, acao, (detalhe or "")[:300]))
        conn.commit()
    except Exception:
        pass  # auditoria nunca pode travar o lancamento


def listar_auditoria(conn, escola_id, limite=100):
    return conn.execute(
        """SELECT a.*, u.nome usuario_nome, u.papel FROM auditoria a
           LEFT JOIN usuarios u ON u.id=a.usuario_id WHERE a.escola_id=?
           ORDER BY a.id DESC LIMIT ?""", (escola_id, limite)).fetchall()


def _seed_extras(conn):
    """Dados ficticios de demonstracao, criados uma vez (tabelas vazias).

    So roda sobre o banco demo: planos BNCC de exemplo, notas ficticias,
    frequencias dos ultimos dias letivos e avaliacoes futuras.
    """
    _nomes_ficticios(conn)
    _garantir_coordenadores(conn)
    garantir_anos(conn)
    # Virada de ano (demo): turmas/alunos promovidos para o ano ativo, sem notas/faltas.
    for esc in conn.execute("SELECT id FROM escolas").fetchall():
        cfg = ano_ativo(conn, esc["id"])
        if cfg:
            virada_ano(conn, esc["id"], cfg["ano"])
    hoje = date.today()
    # --- aulas (conteudo ministrado) ficticias recentes, 3 por turma ---
    if conn.execute("SELECT COUNT(*) FROM aulas").fetchone()[0] == 0:
        conteudos = [
            ("Matemática", "Contagem e registro de quantidades até 30, com agrupamentos de 5 e 10."),
            ("Língua Portuguesa", "Leitura compartilhada e escrita de palavras do cotidiano da turma."),
            ("Ciências", "Observação de seres vivos no pátio e registro com desenho e legenda."),
        ]
        for t in conn.execute("SELECT * FROM turmas WHERE ano=2026 ORDER BY id").fetchall():
            for i, dia in enumerate(_dias_letivos_passados(3)):
                disc, cont = conteudos[i % len(conteudos)]
                conn.execute(
                    "INSERT INTO aulas (escola_id, turma_id, professor_id, disciplina, data, quantidade, conteudo) VALUES (?,?,?,?,?,?,?)",
                    (t["escola_id"], t["id"], t["professor_id"], disc, dia, 2, cont))
    # --- avaliacoes futuras (garante ao menos 3 por escola) ---
    futuras = [
        ("Prova de Língua Portuguesa - Leitura", "Prova", "Língua Portuguesa", 7),
        ("Atividade de Ciências - Seres vivos", "Trabalho", "Ciências", 10),
        ("Prova de Matemática - Números", "Prova", "Matemática", 14),
    ]
    for esc in conn.execute("SELECT id FROM escolas").fetchall():
        if conn.execute("SELECT COUNT(*) FROM avaliacoes WHERE escola_id=?", (esc["id"],)).fetchone()[0] < 3:
            cfg = ano_ativo(conn, esc["id"])
            t = conn.execute("SELECT id FROM turmas WHERE escola_id=? AND ano=? ORDER BY id LIMIT 1",
                             (esc["id"], cfg["ano"] if cfg else 2026)).fetchone()
            if t:
                for titulo, tipo, disc, dias in futuras:
                    conn.execute(
                        "INSERT INTO avaliacoes (escola_id, turma_id, titulo, tipo, disciplina, bimestre, data, pendentes_correcao) VALUES (?,?,?,?,?,?,?,0)",
                        (esc["id"], t["id"], titulo, tipo, disc, _bimestre_atual(), (hoje + timedelta(days=dias)).isoformat()))
    # --- planos de aula BNCC de exemplo (1 por turma, 3 exemplos na 1a turma) ---
    if conn.execute("SELECT COUNT(*) FROM planos_aula").fetchone()[0] == 0:
        exemplos = [
            ("Matemática", "Números", "Contagem de coleções de objetos até 30 unidades",
             "EF01MA02 — Contar de maneira exata ou aproximada, utilizando diferentes estratégias.",
             "Contar coleções até 30 usando estratégias próprias (agrupamento, correspondência e registro).",
             "Contagem e registro de quantidades até 30.",
             "Início: coleções de tampinhas misturadas. Desenvolvimento: contagem em duplas com agrupamentos de 5 e 10. Fechamento: registro no caderno e conferência coletiva.",
             "Tampinhas, palitos, cartões numerados e caderno.",
             "Ficha individual de contagem: contou corretamente e usou estratégia de agrupamento?", "Valores redondos e apoio visual para quem precisar.", -2, "Validado"),
            ("Língua Portuguesa", "Práticas de leitura", "Leitura de palavras e frases em textos conhecidos",
             "EF01LP02 — Escrever, espontaneamente ou ditando, palavras e frases de forma alfabética.",
             "Ler e escrever palavras relacionadas ao nome e a objetos da sala.",
             "Escrita do próprio nome e de palavras do cotidiano.",
             "Início: leitura coletiva do alfabeto móvel. Desenvolvimento: formação de palavras em duplas. Fechamento: escrita no caderno.",
             "Alfabeto móvel, fichas de palavras e caderno.",
             "Observação da escrita e correção coletiva.", "Letras móveis ampliadas e leitura compartilhada.", 1, "Pendente"),
            ("Ciências", "Vida e evolução", "Características dos seres vivos",
             "EF01CI04 — Comparar características físicas entre os colegas, reconhecendo a diversidade.",
             "Identificar características comuns e diferentes entre seres vivos.",
             "Seres vivos e não vivos do ambiente escolar.",
             "Início: passeio pelo pátio. Desenvolvimento: classificação com desenhos. Fechamento: roda de conversa.",
             "Pranchetas, lápis de cor e lupas.",
             "Desenho com legenda e participação na roda.", "Imagens grandes e mediação em duplas.", 3, "Rascunho"),
        ]
        for t in conn.execute("SELECT * FROM turmas WHERE ano=2026 ORDER BY id").fetchall():
            for i, ex in enumerate(exemplos):
                disc, unid, obj, hab, objetivo, conteudo, metodo, rec, aval, adapt, desloc, status = ex
                if i > 0 and t["serie"] and "1º" not in t["serie"]:
                    continue
                conn.execute(
                    """INSERT INTO planos_aula (escola_id, turma_id, professor_id, disciplina, data_aula, unidade_tematica,
                       objeto_conhecimento, habilidade_bncc, objetivo, conteudo, metodologia, recursos, atividade_avaliativa, adaptacoes, status)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (t["escola_id"], t["id"], t["professor_id"], disc, (hoje + timedelta(days=desloc)).isoformat(),
                     unid, obj, hab, objetivo, conteudo, metodo, rec, aval, adapt, status))
    # --- planos de exemplo do ano ativo (2027): fila realista p/ coordenacao corrigir ---
    for esc in conn.execute("SELECT id FROM escolas").fetchall():
        cfg = ano_ativo(conn, esc["id"])
        if not cfg:
            continue
        ini = date.fromisoformat(cfg["inicio"]) if cfg["inicio"] else date(cfg["ano"], 2, 3)
        for t in conn.execute("SELECT * FROM turmas WHERE escola_id=? AND ano=? ORDER BY id", (esc["id"], cfg["ano"])).fetchall():
            if conn.execute("SELECT COUNT(*) FROM planos_aula WHERE turma_id=?", (t["id"],)).fetchone()[0]:
                continue
            for disc, obj, hab, status, desloc in [
                    ("Matemática", "Contagem de coleções de objetos até 30 unidades",
                     "EF01MA02 — Contar de maneira exata ou aproximada, utilizando diferentes estratégias.", "Pendente", 6),
                    ("Língua Portuguesa", "Escrita do próprio nome e de palavras do cotidiano",
                     "EF01LP02 — Escrever, espontaneamente ou ditando, palavras e frases de forma alfabética.", "Rascunho", 13)]:
                conn.execute(
                    """INSERT INTO planos_aula (escola_id, turma_id, professor_id, disciplina, data_aula, unidade_tematica,
                       objeto_conhecimento, habilidade_bncc, objetivo, conteudo, metodologia, recursos, atividade_avaliativa, adaptacoes, status)
                       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (esc["id"], t["id"], t["professor_id"], disc, (ini + timedelta(days=desloc)).isoformat(),
                     "Números" if disc == "Matemática" else "Práticas de linguagem", obj, hab,
                     "Desenvolver a habilidade com atividades práticas e registro no caderno.",
                     obj, "Início com roda de conversa; desenvolvimento em duplas; fechamento com registro coletivo.",
                     "Quadro, caderno e material concreto.", "Observação e ficha de acompanhamento.", "Apoio visual e mediação em duplas.", status))
    # --- frequencia ficticia dos ultimos dias letivos (ano arquivado) ---
    if conn.execute("SELECT COUNT(*) FROM diario_lancamentos").fetchone()[0] == 0:
        for aluno in conn.execute(
                "SELECT a.* FROM alunos a JOIN turmas t ON t.id=a.turma_id WHERE t.ano=2026").fetchall():
            for dia in _dias_letivos_passados(10):
                h = int(hashlib.md5(f"{aluno['id']}-{dia}".encode()).hexdigest(), 16)
                faltou = (h % 10 == 0)
                conn.execute(
                    "INSERT OR IGNORE INTO diario_lancamentos (escola_id, aluno_id, turma_id, data, presente, justificada) VALUES (?,?,?,?,?,?)",
                    (aluno["escola_id"], aluno["id"], aluno["turma_id"], dia, 0 if faltou else 1, 1 if faltou and h % 3 == 0 else 0))
    # --- notas ficticias nas avaliacoes ja lancadas ---
    if conn.execute("SELECT COUNT(*) FROM notas").fetchone()[0] == 0:
        for av in conn.execute("SELECT * FROM avaliacoes WHERE turma_id IS NOT NULL").fetchall():
            alunos = conn.execute("SELECT * FROM alunos WHERE turma_id=? AND escola_id=? ORDER BY id",
                                  (av["turma_id"], av["escola_id"])).fetchall()
            inseridas = 0
            for idx, aluno in enumerate(alunos):
                if (idx + av["id"]) % 7 == 6:
                    continue  # alguns alunos sem nota (aparece como pendente/alerta)
                h = int(hashlib.md5(f"nota-{av['id']}-{aluno['id']}".encode()).hexdigest(), 16)
                nota = round(4.0 + (h % 61) / 10.0, 1)
                conn.execute("INSERT OR IGNORE INTO notas (escola_id, avaliacao_id, aluno_id, turma_id, nota) VALUES (?,?,?,?,?)",
                             (av["escola_id"], av["id"], aluno["id"], av["turma_id"], nota))
                inseridas += 1
            conn.execute("UPDATE avaliacoes SET pendentes_correcao=? WHERE id=?",
                         (len(alunos) - inseridas, av["id"]))
    conn.commit()


def _usuario(conn, nome, cpf, senha, papel, escola_id, trocar=0):
    h, salt = hash_senha(senha)
    cur = conn.execute(
        "INSERT INTO usuarios (nome, cpf, senha_hash, salt, papel, escola_id, trocar_senha) VALUES (?,?,?,?,?,?,?)",
        (nome, cpf, h, salt, papel, escola_id, trocar),
    )
    return cur.lastrowid


def init_db():
    conn = conectar()
    _migrar(conn)
    if not config.MODO_DEMO:
        _bootstrap_producao(conn)
        conn.close()
        return
    if conn.execute("SELECT COUNT(*) FROM escolas").fetchone()[0]:
        _atualizar_escola_principal(conn)
        _seed_extras(conn)  # banco demo existente: aplica migracao + dados ficticios novos
        conn.close()
        return
    # --- Rede municipal: as duas escolas vivem no MESMO sistema/banco ---
    ea = conn.execute(
        "INSERT INTO escolas (slug, nome) VALUES (?,?)",
        (ESCOLA_PRINCIPAL_SLUG, ESCOLA_PRINCIPAL_NOME),
    ).lastrowid
    eb = conn.execute(
        "INSERT INTO escolas (slug, nome) VALUES (?,?)",
        ("escola-exemplo", "CENTRO EDUCACIONAL EXEMPLO"),
    ).lastrowid

    prof_a = _usuario(conn, NOMES_FICTICIOS["11111111111"], "11111111111", "prof123", "professor", ea)
    prof_b = _usuario(conn, NOMES_FICTICIOS["22222222222"], "22222222222", "prof123", "professor", eb)
    # Gestor da rede (municipio): escola_id nulo = enxerga qualquer escola da rede
    _usuario(conn, NOMES_FICTICIOS["00000000000"], "00000000000", "admin123", "gestor", None)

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

    conn.execute("INSERT INTO avaliacoes (escola_id, turma_id, titulo, tipo, disciplina, bimestre, data, pendentes_correcao) VALUES (?,?,?,?,?,?,?,?)",
                 (ea, t_a, "Prova de Matematica - Unidade I", "Prova", "Matemática", _bimestre_atual(),
                  (date.today() - timedelta(days=3)).isoformat(), 5))
    conn.execute("INSERT INTO avaliacoes (escola_id, turma_id, titulo, tipo, disciplina, bimestre, data, pendentes_correcao) VALUES (?,?,?,?,?,?,?,?)",
                 (eb, t_b, "Trabalho de Historia", "Trabalho", "História", _bimestre_atual(),
                  (date.today() - timedelta(days=2)).isoformat(), 2))
    conn.execute("INSERT INTO comunicados (escola_id, titulo, corpo, autor_id) VALUES (?,?,?,?)",
                 (ea, "Bem-vindos ao ano letivo", "Comunicado da Escola Paroquial Padre Pio.", prof_a))
    conn.execute("INSERT INTO comunicados (escola_id, titulo, corpo, autor_id) VALUES (?,?,?,?)",
                 (eb, "Reuniao pedagogica", "Comunicado exclusivo do Centro Educacional Exemplo.", prof_b))
    conn.commit()
    _seed_extras(conn)  # planos, frequencias e notas ficticias de demonstracao
    conn.close()


# ------------------------- producao: escola real, bimestres, senhas -------------------------
def _bootstrap_producao(conn):
    """Modo real: cria a escola e o primeiro acesso a partir do ambiente (nada de demo)."""
    for aviso in config.validar():
        print("Aviso de configuracao:", aviso)
    esc = conn.execute("SELECT id FROM escolas WHERE slug=?", (config.ESCOLA_SLUG,)).fetchone()
    if esc:
        eid = esc["id"]
        conn.execute("UPDATE escolas SET nome=?, municipio=? WHERE id=?", (config.NOME_ESCOLA, config.MUNICIPIO, eid))
    else:
        unicas = conn.execute("SELECT id FROM escolas").fetchall()
        if len(unicas) == 1:
            # Mudou o nome ou o slug da escola depois do primeiro deploy: reaproveita a
            # unica escola existente (dados e acessos preservados) em vez de criar outra.
            eid = unicas[0]["id"]
            conn.execute("UPDATE escolas SET slug=?, nome=?, municipio=? WHERE id=?",
                         (config.ESCOLA_SLUG, config.NOME_ESCOLA, config.MUNICIPIO, eid))
        else:
            eid = conn.execute("INSERT INTO escolas (slug, nome, municipio) VALUES (?,?,?)",
                               (config.ESCOLA_SLUG, config.NOME_ESCOLA, config.MUNICIPIO)).lastrowid
    garantir_anos(conn)
    if config.ADMIN_CPF and not conn.execute("SELECT 1 FROM usuarios WHERE cpf=?", (config.ADMIN_CPF,)).fetchone():
        _usuario(conn, config.ADMIN_NOME, config.ADMIN_CPF, config.ADMIN_SENHA, "coordenador", eid, trocar=1)
    conn.commit()


def trocar_senha(conn, usuario_id, atual, nova):
    """Troca a senha do proprio usuario. Devolve '' se deu certo, ou a mensagem de erro."""
    u = conn.execute("SELECT * FROM usuarios WHERE id=?", (usuario_id,)).fetchone()
    if not u:
        return "Usuário não encontrado."
    if not verificar_senha(atual or "", u["senha_hash"], u["salt"]):
        return "Senha atual incorreta."
    nova = nova or ""
    if len(nova) < 8:
        return "A nova senha precisa ter pelo menos 8 caracteres."
    if not (any(c.isdigit() for c in nova) and any(c.isalpha() for c in nova)):
        return "Use letras e números na nova senha."
    if nova == u["cpf"] or nova == atual:
        return "A nova senha precisa ser diferente da atual e não pode ser o CPF."
    h, salt = hash_senha(nova)
    conn.execute("UPDATE usuarios SET senha_hash=?, salt=?, trocar_senha=0 WHERE id=?", (h, salt, usuario_id))
    conn.commit()
    return ""


def bimestre_de_data(data_str):
    """(ano, bimestre) de uma data AAAA-MM-DD, ou None."""
    try:
        d = date.fromisoformat(str(data_str or "")[:10])
    except ValueError:
        return None
    return d.year, BIMESTRES[(d.month - 1) // 3]


def bimestre_fechado(conn, escola_id, ano, bimestre):
    return conn.execute(
        "SELECT 1 FROM bimestres_fechados WHERE escola_id=? AND ano=? AND bimestre=?",
        (escola_id, ano, bimestre)).fetchone() is not None


def bimestres_status(conn, escola_id, ano):
    fechados = {r["bimestre"]: r for r in conn.execute(
        "SELECT * FROM bimestres_fechados WHERE escola_id=? AND ano=?", (escola_id, ano)).fetchall()}
    return {b: fechados.get(b) for b in BIMESTRES}


def fechar_bimestre(conn, escola_id, usuario_id, ano, bimestre, fechar=True):
    try:
        ano = int(ano)
    except (TypeError, ValueError):
        return False
    if bimestre not in BIMESTRES:
        return False
    if fechar:
        conn.execute(
            "INSERT OR IGNORE INTO bimestres_fechados (escola_id, ano, bimestre, fechado_por) VALUES (?,?,?,?)",
            (escola_id, ano, bimestre, usuario_id))
    else:
        conn.execute("DELETE FROM bimestres_fechados WHERE escola_id=? AND ano=? AND bimestre=?",
                     (escola_id, ano, bimestre))
    conn.commit()
    return True


def mensagem_bloqueio(conn, escola_id, data=None, bimestre=None):
    """Mensagem se o registro cai em bimestre fechado (data ou bimestre do ano ativo); senao None."""
    cfg = ano_ativo(conn, escola_id)
    ano = cfg["ano"] if cfg else config.ANO_LETIVO
    alvo = bimestre_de_data(data) if data else None
    if alvo and bimestre_fechado(conn, escola_id, alvo[0], alvo[1]):
        return (f"{alvo[1]} fechado pela gestão: os registros deste período ficam somente leitura. "
                "Procure a coordenação para reabrir.")
    if bimestre and bimestre_fechado(conn, escola_id, ano, bimestre):
        return (f"{bimestre} fechado pela gestão: os registros deste período ficam somente leitura. "
                "Procure a coordenação para reabrir.")
    return None


def aviso_bimestres(conn, escola_id):
    """Texto de aviso para o cabecalho das telas quando ha bimestres fechados no ano ativo."""
    cfg = ano_ativo(conn, escola_id)
    if not cfg:
        return None
    fechados = [b for b, info in bimestres_status(conn, escola_id, cfg["ano"]).items() if info]
    if not fechados:
        return None
    return ("Bimestre(s) fechado(s) pela gestão: " + ", ".join(fechados) +
            ". Os registros desses períodos ficam somente leitura.")


# ------------------------- consultas (sempre com escola_id) -------------------------
def escolas(conn):
    return conn.execute(
        """SELECT e.*, (SELECT COUNT(*) FROM turmas t WHERE t.escola_id=e.id
                          AND t.ano=COALESCE((SELECT ano FROM anos_letivos al WHERE al.escola_id=e.id AND al.ativo=1), ?)) turmas,
                  (SELECT COUNT(*) FROM alunos a JOIN turmas t2 ON t2.id=a.turma_id WHERE a.escola_id=e.id AND a.situacao='Ativo'
                          AND t2.ano=COALESCE((SELECT ano FROM anos_letivos al2 WHERE al2.escola_id=e.id AND al2.ativo=1), ?)) alunos,
                  (SELECT COUNT(*) FROM comunicados c WHERE c.escola_id=e.id) comunicados
           FROM escolas e ORDER BY CASE WHEN e.slug=? THEN 0 ELSE 1 END, e.nome"""
    , (config.ANO_LETIVO, config.ANO_LETIVO, config.ESCOLA_SLUG)).fetchall()


def escola_por_slug(conn, slug):
    return conn.execute("SELECT * FROM escolas WHERE slug=?", (slug,)).fetchone()


def turmas_da_escola(conn, escola_id, professor_id=None, ano=None):
    """Turmas do ANO ATIVO da escola (anos arquivados ficam fora da rotina)."""
    if ano is None:
        cfg = ano_ativo(conn, escola_id)
        ano = cfg["ano"] if cfg else None
    sql = "SELECT * FROM turmas WHERE escola_id=?"
    params = [escola_id]
    if ano is not None:
        sql += " AND ano=?"
        params.append(ano)
    if professor_id:
        sql += " AND (professor_id=? OR id IN (SELECT turma_id FROM turma_disciplinas WHERE professor_id=?))"
        params += [professor_id, professor_id]
    return conn.execute(sql + " ORDER BY nome", params).fetchall()


def turma(conn, escola_id, turma_id):
    return conn.execute("SELECT * FROM turmas WHERE id=? AND escola_id=?", (turma_id, escola_id)).fetchone()


def alunos_da_turma(conn, escola_id, turma_id):
    """Alunos ativos da turma (transferidos e desistentes saem das listas de rotina)."""
    return conn.execute(
        "SELECT * FROM alunos WHERE turma_id=? AND escola_id=? AND situacao='Ativo' ORDER BY nome", (turma_id, escola_id)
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
    alunos = pendentes = aulas_hoje = aulas_registradas = avaliacoes_total = 0
    if ids:
        marcas = ",".join("?" * len(ids))
        alunos = conn.execute(
            f"SELECT COUNT(*) FROM alunos WHERE escola_id=? AND situacao='Ativo' AND turma_id IN ({marcas})",
            [escola_id, *ids],
        ).fetchone()[0]
        pendentes = conn.execute(
            f"""SELECT COALESCE(SUM(a.pendentes_correcao),0) FROM avaliacoes a
                JOIN turmas t ON t.id=a.turma_id
                WHERE a.escola_id=? AND a.turma_id IN ({marcas})""",
            [escola_id, *ids],
        ).fetchone()[0]
        avaliacoes_total = conn.execute(
            f"SELECT COUNT(*) FROM avaliacoes WHERE escola_id=? AND turma_id IN ({marcas})",
            [escola_id, *ids],
        ).fetchone()[0]
        aulas_hoje = conn.execute(
            f"""SELECT COUNT(DISTINCT turma_id) FROM diario_lancamentos
                WHERE escola_id=? AND data=date('now','localtime') AND turma_id IN ({marcas})""",
            [escola_id, *ids],
        ).fetchone()[0]
        aulas_registradas = conn.execute(
            f"""SELECT COUNT(*) FROM (SELECT DISTINCT turma_id, data FROM diario_lancamentos
                WHERE escola_id=? AND turma_id IN ({marcas}))""",
            [escola_id, *ids],
        ).fetchone()[0]
    return {"turmas": len(turmas), "alunos": alunos, "pendentes": pendentes,
            "aulas_hoje": aulas_hoje, "aulas_registradas": aulas_registradas,
            "avaliacoes_total": avaliacoes_total}


def lancamentos(conn, escola_id, turma_id, data):
    rows = conn.execute(
        "SELECT * FROM diario_lancamentos WHERE escola_id=? AND turma_id=? AND data=?",
        (escola_id, turma_id, data),
    ).fetchall()
    return {r["aluno_id"]: r for r in rows}


def salvar_diario(conn, escola_id, turma_id, data, form):
    """form: presente_<id> / justificada_<id> / nota_<id> (nota rapida do dia).

    Falta justificada continua contando como falta no percentual (75% e sobre
    o total de dias/aulas); a marca so registra o motivo para acompanhamento.
    """
    for aluno in alunos_da_turma(conn, escola_id, turma_id):
        presente = 1 if form.get(f"presente_{aluno['id']}") else 0
        justificada = 1 if (not presente and form.get(f"justificada_{aluno['id']}")) else 0
        nota_raw = (form.get(f"nota_{aluno['id']}") or "").replace(",", ".")
        try:
            nota = float(nota_raw) if nota_raw not in ("", None) else None
        except ValueError:
            nota = None
        conn.execute(
            """INSERT INTO diario_lancamentos (escola_id, aluno_id, turma_id, data, presente, justificada, nota)
               VALUES (?,?,?,?,?,?,?)
               ON CONFLICT(aluno_id, data) DO UPDATE SET presente=excluded.presente, justificada=excluded.justificada, nota=excluded.nota""",
            (escola_id, aluno["id"], turma_id, data, presente, justificada, nota),
        )
    conn.commit()


# ------------------------- notas, boletim e faltas -------------------------
def situacao(media, frequencia_pct):
    if frequencia_pct is not None and frequencia_pct < FREQUENCIA_MINIMA:
        return "Risco por faltas"
    if media is None:
        return "Sem notas"
    if media >= MEDIA_APROVACAO:
        return "Aprovado"
    if media >= MEDIA_RECUPERACAO_MIN:
        return "Recuperação"
    return "Abaixo da média"


def avaliacao_por_id(conn, escola_id, avaliacao_id):
    return conn.execute("SELECT * FROM avaliacoes WHERE id=? AND escola_id=?",
                        (avaliacao_id, escola_id)).fetchone()


def avaliacoes_detalhadas(conn, escola_id, professor_id=None):
    sql = """SELECT a.*, t.nome turma_nome,
             (SELECT COUNT(*) FROM notas n WHERE n.avaliacao_id=a.id) lancadas,
             (SELECT COUNT(*) FROM alunos al WHERE al.turma_id=a.turma_id AND al.escola_id=a.escola_id AND al.situacao='Ativo') total_alunos,
             (SELECT AVG(nota) FROM notas n WHERE n.avaliacao_id=a.id) media
             FROM avaliacoes a LEFT JOIN turmas t ON t.id=a.turma_id
             WHERE a.escola_id=?"""
    params = [escola_id]
    cfg = ano_ativo(conn, escola_id)
    if cfg:
        sql += " AND (t.ano=? OR a.turma_id IS NULL)"
        params.append(cfg["ano"])
    if professor_id:
        sql += " AND (t.professor_id=? OR t.id IN (SELECT turma_id FROM turma_disciplinas WHERE professor_id=?))"
        params += [professor_id, professor_id]
    sql += " ORDER BY COALESCE(a.data,'9999') DESC, a.id DESC"
    return conn.execute(sql, params).fetchall()


def criar_avaliacao(conn, escola_id, form):
    turma_row = turma(conn, escola_id, int(form.get("turma_id") or 0))
    if not turma_row:
        return None
    total = len(alunos_da_turma(conn, escola_id, turma_row["id"]))
    try:
        peso = min(10.0, max(0.1, float((form.get("peso") or "1").replace(",", "."))))
    except ValueError:
        peso = 1.0
    cur = conn.execute(
        """INSERT INTO avaliacoes (escola_id, turma_id, titulo, tipo, disciplina, bimestre, descricao, data, pendentes_correcao, peso)
           VALUES (?,?,?,?,?,?,?,?,?,?)""",
        (escola_id, turma_row["id"], form.get("titulo", "").strip() or "Avaliação sem título",
         form.get("tipo") or "Prova", form.get("disciplina") or "Matemática",
         form.get("bimestre") or _bimestre_atual(), form.get("descricao", ""),
         form.get("data") or None, total, peso))
    conn.commit()
    return cur.lastrowid


def notas_da_avaliacao(conn, escola_id, avaliacao_id):
    rows = conn.execute("SELECT * FROM notas WHERE escola_id=? AND avaliacao_id=?",
                        (escola_id, avaliacao_id)).fetchall()
    return {r["aluno_id"]: r["nota"] for r in rows}


def salvar_notas(conn, escola_id, avaliacao_id, form):
    av = avaliacao_por_id(conn, escola_id, avaliacao_id)
    if not av or not av["turma_id"]:
        return {"salvas": 0, "ignoradas": 0}
    salvas = ignoradas = 0
    for aluno in alunos_da_turma(conn, escola_id, av["turma_id"]):
        bruto = (form.get(f"nota_{aluno['id']}") or "").replace(",", ".").strip()
        if bruto == "":
            continue
        try:
            nota = float(bruto)
        except ValueError:
            ignoradas += 1
            continue
        if nota < 0 or nota > 10:
            ignoradas += 1
            continue
        conn.execute(
            """INSERT INTO notas (escola_id, avaliacao_id, aluno_id, turma_id, nota) VALUES (?,?,?,?,?)
               ON CONFLICT(avaliacao_id, aluno_id) DO UPDATE SET nota=excluded.nota""",
            (escola_id, avaliacao_id, aluno["id"], av["turma_id"], nota))
        salvas += 1
    total = len(alunos_da_turma(conn, escola_id, av["turma_id"]))
    lancadas = conn.execute("SELECT COUNT(*) FROM notas WHERE avaliacao_id=?", (avaliacao_id,)).fetchone()[0]
    conn.execute("UPDATE avaliacoes SET pendentes_correcao=? WHERE id=?", (total - lancadas, avaliacao_id))
    conn.commit()
    return {"salvas": salvas, "ignoradas": ignoradas}


def _resumo_aluno(conn, aluno):
    lanc = conn.execute("SELECT * FROM diario_lancamentos WHERE aluno_id=? AND escola_id=?",
                        (aluno["id"], aluno["escola_id"])).fetchall()
    registros = len(lanc)
    faltas = sum(1 for l in lanc if not l["presente"])
    justif = sum(1 for l in lanc if not l["presente"] and l["justificada"])
    freq = ((registros - faltas) / registros * 100) if registros else None
    notas = conn.execute(
        """SELECT n.nota, a.disciplina FROM notas n JOIN avaliacoes a ON a.id=n.avaliacao_id
           WHERE n.aluno_id=? AND n.escola_id=?""", (aluno["id"], aluno["escola_id"])).fetchall()
    media = (sum(n["nota"] for n in notas) / len(notas)) if notas else None
    por_disc = {}
    for n in notas:
        por_disc.setdefault(n["disciplina"] or "Geral", []).append(n["nota"])
    por_disc = {d: round(sum(v) / len(v), 1) for d, v in por_disc.items()}
    return {"aluno": aluno, "registros": registros, "faltas": faltas, "justificadas": justif,
            "frequencia": freq, "media": media, "por_disciplina": por_disc, "num_notas": len(notas),
            "situacao": situacao(media, freq)}


def boletim_turma(conn, escola_id, turma_id):
    return [_resumo_aluno(conn, a) for a in alunos_da_turma(conn, escola_id, turma_id)]


def aluno_detalhe(conn, escola_id, aluno_id):
    aluno = conn.execute("SELECT * FROM alunos WHERE id=? AND escola_id=?", (aluno_id, escola_id)).fetchone()
    if not aluno:
        return None
    notas = conn.execute(
        """SELECT n.nota, a.titulo, a.tipo, a.disciplina, a.bimestre, a.data FROM notas n
           JOIN avaliacoes a ON a.id=n.avaliacao_id WHERE n.aluno_id=? AND n.escola_id=?
           ORDER BY COALESCE(a.data,''), a.id""", (aluno_id, escola_id)).fetchall()
    faltas = conn.execute(
        "SELECT data, justificada FROM diario_lancamentos WHERE aluno_id=? AND presente=0 ORDER BY data DESC",
        (aluno_id,)).fetchall()
    return {"resumo": _resumo_aluno(conn, aluno), "notas": notas, "faltas": faltas,
            "turma": turma(conn, escola_id, aluno["turma_id"])}


def _contar(valores):
    mapa = {}
    for v in valores:
        mapa[v] = mapa.get(v, 0) + 1
    return mapa


def _aulas_por_dia(conn, escola_id, dias):
    """Registros de frequencia por dia, dos ultimos `dias` dias (inclui hoje)."""
    hoje = date.today()
    ini = (hoje - timedelta(days=dias - 1)).isoformat()
    rows = conn.execute("SELECT data, COUNT(*) FROM diario_lancamentos WHERE escola_id=? AND data BETWEEN ? AND ? "
                        "GROUP BY data", (escola_id, ini, hoje.isoformat())).fetchall()
    mapa = {r[0]: r[1] for r in rows}
    return [((hoje - timedelta(days=dias - 1 - i)).isoformat(),
             mapa.get((hoje - timedelta(days=dias - 1 - i)).isoformat(), 0)) for i in range(dias)]


def estatisticas_dashboard(conn, escola_id, professor_id=None):
    turmas = turmas_da_escola(conn, escola_id, professor_id)
    hoje = date.today().isoformat()
    semana_fim = (date.today() + timedelta(days=7)).isoformat()
    por_turma, boletins = [], []
    for t in turmas:
        bol = boletim_turma(conn, escola_id, t["id"])
        boletins += bol
        medias = [b["media"] for b in bol if b["media"] is not None]
        freqs = [b["frequencia"] for b in bol if b["frequencia"] is not None]
        planos = conn.execute(
            "SELECT COUNT(*) FROM planos_aula WHERE escola_id=? AND turma_id=? AND data_aula BETWEEN ? AND ?",
            (escola_id, t["id"], hoje, semana_fim)).fetchone()[0]
        por_turma.append({"turma": t, "alunos": len(bol),
                          "media": round(sum(medias) / len(medias), 1) if medias else None,
                          "frequencia": round(sum(freqs) / len(freqs), 1) if freqs else None,
                          "faltas": sum(b["faltas"] for b in bol), "planos_semana": planos})
    medias = [b["media"] for b in boletins if b["media"] is not None]
    freqs = [b["frequencia"] for b in boletins if b["frequencia"] is not None]
    return {
        "media_geral": round(sum(medias) / len(medias), 1) if medias else None,
        "frequencia_geral": round(sum(freqs) / len(freqs), 1) if freqs else None,
        "faltas_hoje": conn.execute(
            "SELECT COUNT(*) FROM diario_lancamentos WHERE escola_id=? AND data=? AND presente=0",
            (escola_id, hoje)).fetchone()[0],
        "sem_notas": sum(1 for b in boletins if b["num_notas"] == 0),
        "em_risco": sum(1 for b in boletins if b["situacao"] == "Risco por faltas"),
        "abaixo_media": sum(1 for b in boletins if b["media"] is not None and b["media"] < MEDIA_APROVACAO),
        "planos_rascunho": conn.execute(
            "SELECT COUNT(*) FROM planos_aula WHERE escola_id=? AND status='Rascunho'", (escola_id,)).fetchone()[0],
        "por_turma": por_turma,
        "situacoes": _contar([b["situacao"] for b in boletins]),
        "aulas_7dias": _aulas_por_dia(conn, escola_id, 7),
        "planos_contagem": {st: conn.execute(
            "SELECT COUNT(*) FROM planos_aula p JOIN turmas t ON t.id=p.turma_id WHERE p.escola_id=? AND p.status=?"
            + (" AND t.ano=?" if ano_ativo(conn, escola_id) else ""),
            (escola_id, st) + ((ano_ativo(conn, escola_id)["ano"],) if ano_ativo(conn, escola_id) else ())).fetchone()[0]
            for st in STATUS_PLANO},
        "planos_kanban": {st: listar_planos(conn, escola_id, professor_id, status=st, limite=3) for st in STATUS_PLANO},
        "top_faltas": sorted(boletins, key=lambda b: b["faltas"], reverse=True)[:5],
        "proximas_avaliacoes": [a for a in avaliacoes_detalhadas(conn, escola_id, professor_id)
                                if a["data"] and a["data"] >= hoje][:5],
        "planos_proximos": listar_planos(conn, escola_id, professor_id, desde=hoje, limite=5),
        "comunicados_recentes": comunicados(conn, escola_id)[:3],
    }


# ------------------------- planos de aula (BNCC) -------------------------
CAMPOS_PLANO = ["disciplina", "tipo_periodo", "periodo", "nivel_ensino", "unidade_tematica",
                "objeto_conhecimento", "competencias", "metodologia", "recursos",
                "atividade_avaliativa", "referencia", "status"]
NIVEL_ENSINO_PADRAO = "Anos Finais (6º ao 9º)"


def listar_planos(conn, escola_id, professor_id=None, turma_id=None, status=None, desde=None, limite=None,
                  ano=None, disciplina=None):
    """ano=None: ano ativo; ano=0: todos os anos; ano=AAAA: esse ano."""
    sql = """SELECT p.*, t.nome turma_nome, u.nome professor_nome FROM planos_aula p
             JOIN turmas t ON t.id=p.turma_id LEFT JOIN usuarios u ON u.id=p.professor_id
             WHERE p.escola_id=?"""
    params = [escola_id]
    if ano is None:
        cfg = ano_ativo(conn, escola_id)
        if cfg:
            sql += " AND t.ano=?"
            params.append(cfg["ano"])
    elif ano:
        sql += " AND t.ano=?"
        params.append(int(ano))
    if disciplina:
        sql += " AND p.disciplina=?"
        params.append(disciplina)
    if professor_id:
        sql += " AND (t.professor_id=? OR t.id IN (SELECT turma_id FROM turma_disciplinas WHERE professor_id=?))"
        params += [professor_id, professor_id]
    if turma_id:
        sql += " AND p.turma_id=?"
        params.append(turma_id)
    if status:
        sql += " AND p.status=?"
        params.append(status)
    if desde:
        sql += " AND p.data_aula>=?"
        params.append(desde)
    sql += " ORDER BY p.data_aula DESC, p.id DESC"
    if limite:
        sql += " LIMIT ?"
        params.append(limite)
    return conn.execute(sql, params).fetchall()


def plano_por_id(conn, escola_id, plano_id):
    return conn.execute(
        """SELECT p.*, t.nome turma_nome FROM planos_aula p JOIN turmas t ON t.id=p.turma_id
           WHERE p.id=? AND p.escola_id=?""", (plano_id, escola_id)).fetchone()


def salvar_plano(conn, escola_id, usuario_id, form):
    turma_row = turma(conn, escola_id, int(form.get("turma_id") or 0))
    if not turma_row:
        return None
    form = dict(form)
    form["nivel_ensino"] = NIVEL_ENSINO_PADRAO
    valores = [form.get(c, "") for c in CAMPOS_PLANO]
    plano_id = form.get("plano_id") or ""
    if plano_id and plano_por_id(conn, escola_id, int(plano_id)):
        sets = ", ".join(f"{c}=?" for c in CAMPOS_PLANO)
        conn.execute(f"UPDATE planos_aula SET turma_id=?, {sets}, atualizado_em=datetime('now','localtime') WHERE id=? AND escola_id=?",
                     [turma_row["id"], *valores, int(plano_id), escola_id])
        conn.commit()
        return int(plano_id)
    cur = conn.execute(
        f"""INSERT INTO planos_aula (escola_id, turma_id, professor_id, {', '.join(CAMPOS_PLANO)})
            VALUES ({', '.join('?' * (3 + len(CAMPOS_PLANO)))})""",
        [escola_id, turma_row["id"], usuario_id, *valores])
    conn.commit()
    return cur.lastrowid


def excluir_plano(conn, escola_id, plano_id):
    conn.execute("DELETE FROM planos_aula WHERE id=? AND escola_id=?", (plano_id, escola_id))
    conn.commit()


def registrar_parecer(conn, escola_id, plano_id, status, parecer, usuario_id):
    """Coordenacao corrige o plano: valida ou devolve com devolutiva escrita."""
    if status not in STATUS_PLANO:
        return False
    plano = plano_por_id(conn, escola_id, plano_id)
    if not plano:
        return False
    conn.execute(
        "UPDATE planos_aula SET status=?, parecer=?, parecer_por=?, atualizado_em=datetime('now','localtime') WHERE id=? AND escola_id=?",
        (status, (parecer or "").strip(), usuario_id, plano_id, escola_id))
    conn.commit()
    return True


# ------------------------- aulas (conteudo ministrado) -------------------------
def registrar_aula(conn, escola_id, professor_id, form):
    turma_row = turma(conn, escola_id, int(form.get("turma_id") or 0))
    if not turma_row:
        return None
    try:
        qtd = max(1, min(10, int(form.get("quantidade") or 1)))
    except ValueError:
        qtd = 1
    cur = conn.execute(
        """INSERT INTO aulas (escola_id, turma_id, professor_id, disciplina, data, quantidade, conteudo, observacoes)
           VALUES (?,?,?,?,?,?,?,?)""",
        (escola_id, turma_row["id"], professor_id, form.get("disciplina") or "Matemática",
         form.get("data") or date.today().isoformat(), qtd,
         (form.get("conteudo") or "").strip(), (form.get("observacoes") or "").strip()))
    conn.commit()
    return cur.lastrowid


def listar_aulas(conn, escola_id, professor_id=None, turma_id=None, limite=30):
    sql = """SELECT a.*, t.nome turma_nome, u.nome professor_nome FROM aulas a
             JOIN turmas t ON t.id=a.turma_id LEFT JOIN usuarios u ON u.id=a.professor_id
             WHERE a.escola_id=?"""
    params = [escola_id]
    cfg = ano_ativo(conn, escola_id)
    if cfg:
        sql += " AND t.ano=?"
        params.append(cfg["ano"])
    if professor_id:
        sql += " AND (t.professor_id=? OR t.id IN (SELECT turma_id FROM turma_disciplinas WHERE professor_id=?))"
        params += [professor_id, professor_id]
    if turma_id:
        sql += " AND a.turma_id=?"
        params.append(turma_id)
    sql += " ORDER BY a.data DESC, a.id DESC LIMIT ?"
    params.append(limite)
    return conn.execute(sql, params).fetchall()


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
    cfg = ano_ativo(conn, escola_id)
    ano_import = cfg["ano"] if cfg else config.ANO_LETIVO
    inseridos = ignorados = turmas_criadas = 0
    for linha in leitor:
        nome = (linha.get("nome") or "").strip()
        matricula = (linha.get("matricula") or "").strip()
        turma_nome = (linha.get("turma") or "Turma importada").strip()
        if not nome:
            ignorados += 1
            continue
        t = conn.execute("SELECT id FROM turmas WHERE escola_id=? AND nome=? AND ano=?",
                         (escola_id, turma_nome, ano_import)).fetchone()
        if not t:
            turma_id = conn.execute(
                "INSERT INTO turmas (escola_id, nome, ano) VALUES (?,?,?)", (escola_id, turma_nome, ano_import)
            ).lastrowid
            turmas_criadas += 1
        else:
            turma_id = t["id"]
        if matricula and conn.execute(
            "SELECT 1 FROM alunos WHERE escola_id=? AND turma_id=? AND matricula=?", (escola_id, turma_id, matricula)
        ).fetchone():
            ignorados += 1
            continue
        conn.execute("INSERT INTO alunos (escola_id, turma_id, nome, matricula) VALUES (?,?,?,?)",
                     (escola_id, turma_id, nome, matricula))
        inseridos += 1
    conn.commit()
    return {"inseridos": inseridos, "ignorados": ignorados, "turmas_criadas": turmas_criadas}


# ------------------------- cadastros: turmas, alunos, disciplinas, aulas -------------------------
def _texto(valor, limite=120):
    return (valor or "").strip()[:limite]


def professores_da_escola(conn, escola_id):
    return conn.execute("SELECT id, nome FROM usuarios WHERE escola_id=? AND papel='professor' AND ativo=1 ORDER BY nome",
                        (escola_id,)).fetchall()


def professor_pode_turma(conn, escola_id, turma_id, usuario_id):
    """Regente da turma ou professor de alguma disciplina dela."""
    return conn.execute(
        """SELECT 1 FROM turmas t WHERE t.id=? AND t.escola_id=? AND
           (t.professor_id=? OR t.id IN (SELECT turma_id FROM turma_disciplinas WHERE professor_id=?))""",
        (turma_id, escola_id, usuario_id, usuario_id)).fetchone() is not None


def salvar_turma(conn, escola_id, form):
    """Cria ou edita turma do ano ativo. Retorna (turma_id, erro)."""
    nome = _texto(form.get("nome"))
    if not nome:
        return None, "Informe o nome da turma (ex.: 6º A)."
    cfg = ano_ativo(conn, escola_id)
    ano = cfg["ano"] if cfg else config.ANO_LETIVO
    prof = int(form.get("professor_id") or 0) or None
    if prof and not conn.execute("SELECT 1 FROM usuarios WHERE id=? AND escola_id=? AND papel='professor' AND ativo=1",
                                 (prof, escola_id)).fetchone():
        return None, "Professor regente inválido ou inativo nesta escola."
    turno = _texto(form.get("turno"), 20)
    serie = _texto(form.get("serie"), 60)
    tid = int(form.get("turma_id") or 0)
    duplicada = conn.execute("SELECT id FROM turmas WHERE escola_id=? AND ano=? AND lower(nome)=lower(?) AND id<>?",
                             (escola_id, ano, nome, tid)).fetchone()
    if duplicada:
        return None, f"Já existe a turma “{nome}” neste ano letivo."
    regente = 1 if prof else 0
    if tid:
        if not turma(conn, escola_id, tid):
            return None, "Turma não encontrada nesta escola."
        conn.execute("UPDATE turmas SET nome=?, serie=?, turno=?, professor_id=?, regente=? WHERE id=? AND escola_id=?",
                     (nome, serie, turno, prof, regente, tid, escola_id))
    else:
        cur = conn.execute("INSERT INTO turmas (escola_id, nome, serie, turno, professor_id, regente, ano) "
                           "VALUES (?,?,?,?,?,?,?)", (escola_id, nome, serie, turno, prof, regente, ano))
        tid = cur.lastrowid
    conn.commit()
    return tid, None


def _data_iso(texto):
    """Aceita aaaa-mm-dd (campo de data) ou dd/mm/aaaa. Retorna (iso, erro)."""
    t = (texto or "").strip()
    if not t:
        return "", None
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            d = datetime.strptime(t, fmt).date()
        except ValueError:
            continue
        if d.year < 1990 or d > date.today():
            return None, "Data de nascimento fora do intervalo aceito."
        return d.isoformat(), None
    return None, "Data de nascimento inválida (use dd/mm/aaaa)."


def salvar_aluno(conn, escola_id, form):
    """Cadastra ou edita aluno. Campos ausentes no formulário mantêm o valor atual.
    Retorna (aluno_id, erro)."""
    aid = int(form.get("aluno_id") or 0)
    atual = None
    if aid:
        atual = conn.execute("SELECT * FROM alunos WHERE id=? AND escola_id=?", (aid, escola_id)).fetchone()
        if not atual:
            return None, "Aluno não encontrado nesta escola."

    def campo(nome, padrao, limite=120):
        if nome in form:
            return _texto(form.get(nome), limite)
        return padrao if padrao is not None else ""

    nome = campo("nome", atual["nome"] if atual else "")
    if not nome:
        return None, "Informe o nome do aluno."
    turma_id = int(form.get("turma_id") or (atual["turma_id"] if atual else 0) or 0)
    t = turma(conn, escola_id, turma_id)
    if not t:
        return None, "Turma inválida."
    cfg = ano_ativo(conn, escola_id)
    if cfg and t["ano"] != cfg["ano"]:
        return None, "Só é possível matricular em turmas do ano letivo ativo."
    matricula = campo("matricula", atual["matricula"] if atual else "", 30)
    if not matricula:
        return None, "Informe o número de matrícula."
    if "data_nascimento" in form:
        nasc, erro = _data_iso(form.get("data_nascimento"))
        if erro:
            return None, erro
    else:
        nasc = atual["data_nascimento"] if atual else ""
    responsavel = campo("responsavel", atual["responsavel"] if atual else "")
    contato = campo("contato", atual["contato"] if atual else "", 60)
    situacao = form.get("situacao") if "situacao" in form else (atual["situacao"] if atual else "Ativo")
    if situacao not in SITUACOES_ALUNO:
        return None, "Situação inválida."
    repetida = conn.execute("SELECT id FROM alunos WHERE escola_id=? AND matricula=? AND id<>?",
                            (escola_id, matricula, aid)).fetchone()
    if repetida:
        return None, f"A matrícula {matricula} já está cadastrada nesta escola."
    if aid:
        conn.execute("""UPDATE alunos SET nome=?, matricula=?, turma_id=?, data_nascimento=?, responsavel=?,
                        contato=?, situacao=? WHERE id=? AND escola_id=?""",
                     (nome, matricula, turma_id, nasc, responsavel, contato, situacao, aid, escola_id))
    else:
        cur = conn.execute("""INSERT INTO alunos (escola_id, turma_id, nome, matricula, data_nascimento,
                              responsavel, contato, situacao) VALUES (?,?,?,?,?,?,?,?)""",
                           (escola_id, turma_id, nome, matricula, nasc, responsavel, contato, situacao))
        aid = cur.lastrowid
    conn.commit()
    return aid, None


def aluno_ficha(conn, escola_id, aluno_id):
    return conn.execute(
        """SELECT a.*, t.nome turma_nome, t.ano turma_ano FROM alunos a JOIN turmas t ON t.id=a.turma_id
           WHERE a.id=? AND a.escola_id=?""", (aluno_id, escola_id)).fetchone()


def listar_alunos(conn, escola_id, turma_ids=None, turma_id=None, situacao=None, busca=None):
    """Alunos do ano ativo. turma_ids limita o conjunto (ex.: turmas do professor)."""
    cfg = ano_ativo(conn, escola_id)
    sql = """SELECT a.*, t.nome turma_nome FROM alunos a JOIN turmas t ON t.id=a.turma_id
             WHERE a.escola_id=?"""
    params = [escola_id]
    if cfg:
        sql += " AND t.ano=?"
        params.append(cfg["ano"])
    if turma_ids is not None:
        if not turma_ids:
            return []
        sql += " AND a.turma_id IN (%s)" % ",".join("?" * len(turma_ids))
        params += list(turma_ids)
    if turma_id:
        sql += " AND a.turma_id=?"
        params.append(turma_id)
    if situacao in SITUACOES_ALUNO:
        sql += " AND a.situacao=?"
        params.append(situacao)
    if busca:
        sql += " AND (lower(a.nome) LIKE ? OR a.matricula LIKE ?)"
        params += [f"%{busca.lower()}%", f"%{busca}%"]
    return conn.execute(sql + " ORDER BY t.nome, a.nome", params).fetchall()


def excluir_turma(conn, escola_id, turma_id):
    """Exclui turma sem alunos nem registros. Retorna (ok, mensagem)."""
    if not turma(conn, escola_id, turma_id):
        return False, "Turma não encontrada nesta escola."
    usos = conn.execute(
        """SELECT (SELECT COUNT(*) FROM alunos WHERE turma_id=?1 AND escola_id=?2) +
                  (SELECT COUNT(*) FROM aulas WHERE turma_id=?1 AND escola_id=?2) +
                  (SELECT COUNT(*) FROM avaliacoes WHERE turma_id=?1 AND escola_id=?2) +
                  (SELECT COUNT(*) FROM planos_aula WHERE turma_id=?1 AND escola_id=?2) +
                  (SELECT COUNT(*) FROM diario_lancamentos WHERE turma_id=?1 AND escola_id=?2)""",
        (turma_id, escola_id)).fetchone()[0]
    if usos:
        return False, ("Esta turma tem alunos ou registros (aulas, notas, planos) e não pode ser excluída. "
                       "Transfira os alunos ou mantenha a turma como histórico.")
    conn.execute("DELETE FROM turma_disciplinas WHERE turma_id=? AND escola_id=?", (turma_id, escola_id))
    conn.execute("DELETE FROM horarios WHERE turma_id=? AND escola_id=?", (turma_id, escola_id))
    conn.execute("DELETE FROM turmas WHERE id=? AND escola_id=?", (turma_id, escola_id))
    conn.commit()
    return True, "Turma excluída."


def excluir_aluno(conn, escola_id, aluno_id):
    """Exclui aluno sem registros. Retorna (ok, mensagem). Com registros, use a situação Transferido/Desistente."""
    if not conn.execute("SELECT 1 FROM alunos WHERE id=? AND escola_id=?", (aluno_id, escola_id)).fetchone():
        return False, "Aluno não encontrado nesta escola."
    tem = conn.execute("SELECT (SELECT COUNT(*) FROM diario_lancamentos WHERE aluno_id=? AND escola_id=?) + "
                       "(SELECT COUNT(*) FROM notas WHERE aluno_id=? AND escola_id=?)",
                       (aluno_id, escola_id, aluno_id, escola_id)).fetchone()[0]
    if tem:
        return False, "Este aluno já tem frequência ou notas lançadas e não pode ser excluído. Transfira-o de turma."
    conn.execute("DELETE FROM alunos WHERE id=? AND escola_id=?", (aluno_id, escola_id))
    conn.commit()
    return True, "Aluno excluído."


def vincular_disciplina(conn, escola_id, turma_id, disciplina, professor_id):
    if not turma(conn, escola_id, turma_id):
        return False, "Turma inválida."
    if disciplina not in disciplinas_validas(conn, escola_id):
        return False, "Escolha uma disciplina da lista."
    prof = int(professor_id or 0) or None
    if prof and not conn.execute("SELECT 1 FROM usuarios WHERE id=? AND escola_id=? AND papel='professor' AND ativo=1",
                                 (prof, escola_id)).fetchone():
        return False, "Professor inválido ou inativo nesta escola."
    conn.execute("""INSERT INTO turma_disciplinas (escola_id, turma_id, disciplina, professor_id) VALUES (?,?,?,?)
                    ON CONFLICT(turma_id, disciplina) DO UPDATE SET professor_id=excluded.professor_id""",
                 (escola_id, turma_id, disciplina, prof))
    conn.commit()
    return True, f"{disciplina} vinculada à turma."


def remover_disciplina(conn, escola_id, turma_id, disciplina):
    conn.execute("DELETE FROM turma_disciplinas WHERE escola_id=? AND turma_id=? AND disciplina=?",
                 (escola_id, turma_id, disciplina))
    conn.commit()


def disciplinas_da_turma(conn, escola_id, turma_id):
    return conn.execute(
        """SELECT d.*, u.nome professor_nome FROM turma_disciplinas d
           LEFT JOIN usuarios u ON u.id=d.professor_id
           WHERE d.escola_id=? AND d.turma_id=? ORDER BY d.disciplina""", (escola_id, turma_id)).fetchall()


def aula_por_id(conn, escola_id, aula_id):
    return conn.execute("SELECT * FROM aulas WHERE id=? AND escola_id=?", (aula_id, escola_id)).fetchone()


def pode_mexer_aula(conn, escola_id, aula, usuario_id, papel):
    if papel in ("coordenador", "gestor"):
        return True
    return aula is not None and aula["professor_id"] == usuario_id


def atualizar_aula(conn, escola_id, aula_id, conteudo, observacoes):
    conn.execute("UPDATE aulas SET conteudo=?, observacoes=? WHERE id=? AND escola_id=?",
                 (_texto(conteudo, 2000), _texto(observacoes, 1000), aula_id, escola_id))
    conn.commit()


def excluir_aula(conn, escola_id, aula_id):
    conn.execute("DELETE FROM aulas WHERE id=? AND escola_id=?", (aula_id, escola_id))
    conn.commit()


DIAS_HORARIO = [(1, "Seg"), (2, "Ter"), (3, "Qua"), (4, "Qui"), (5, "Sex")]
AULAS_MAX = 8
SIGLAS_DISCIPLINA = {
    "Língua Portuguesa": "PORT", "Matemática": "MAT", "Ciências": "CIEN", "História": "HIST",
    "Geografia": "GEO", "Arte": "ART", "Educação Física": "EDFIS", "Inglês": "ING",
    "Ensino Religioso": "REL",
}


def horario_da_turma(conn, escola_id, turma_id):
    """Grade semanal: {'aulas': {n: hora}, 'celulas': {(dia, aula): {...}}, 'maxima': n}."""
    linhas = conn.execute(
        """SELECT h.dia, h.aula, h.hora, h.disciplina,
                  COALESCE(u.nome, pu.nome) professor_nome
           FROM horarios h
           LEFT JOIN usuarios u ON u.id=h.professor_id
           LEFT JOIN turma_disciplinas td ON td.turma_id=h.turma_id AND td.disciplina=h.disciplina
           LEFT JOIN usuarios pu ON pu.id=td.professor_id
           WHERE h.escola_id=? AND h.turma_id=? ORDER BY h.aula, h.dia""",
        (escola_id, turma_id)).fetchall()
    aulas, celulas = {}, {}
    for r in linhas:
        celulas[(r["dia"], r["aula"])] = {
            "sigla": SIGLAS_DISCIPLINA.get(r["disciplina"], r["disciplina"][:4].upper()),
            "disciplina": r["disciplina"], "professor": r["professor_nome"] or ""}
        if r["hora"] and not aulas.get(r["aula"]):
            aulas[r["aula"]] = r["hora"]
        aulas.setdefault(r["aula"], "")
    maxima = max([4] + list(aulas.keys()))
    return {"aulas": aulas, "celulas": celulas, "maxima": maxima}


def salvar_horario(conn, escola_id, form):
    turma_id = int(form.get("turma_id") or 0)
    if not turma(conn, escola_id, turma_id):
        return False, "Turma inválida."
    try:
        dia, aula = int(form.get("dia") or 0), int(form.get("aula") or 0)
    except ValueError:
        return False, "Escolha o dia e a aula."
    if dia not in [d for d, _ in DIAS_HORARIO] or not 1 <= aula <= AULAS_MAX:
        return False, "Escolha o dia e a aula."
    disciplina = form.get("disciplina", "")
    if disciplina not in disciplinas_validas(conn, escola_id):
        return False, "Escolha uma disciplina da lista."
    hora = _texto(form.get("hora"), 5)
    if hora and not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", hora):
        return False, "Horário de início inválido (use HH:MM, ex.: 07:15)."
    prof = int(form.get("professor_id") or 0) or None
    if prof and not conn.execute("SELECT 1 FROM usuarios WHERE id=? AND escola_id=? AND papel='professor' AND ativo=1",
                                 (prof, escola_id)).fetchone():
        return False, "Professor inválido ou inativo nesta escola."
    conn.execute(
        """INSERT INTO horarios (escola_id, turma_id, dia, aula, hora, disciplina, professor_id)
           VALUES (?,?,?,?,?,?,?)
           ON CONFLICT(turma_id, dia, aula) DO UPDATE SET hora=excluded.hora,
           disciplina=excluded.disciplina, professor_id=excluded.professor_id""",
        (escola_id, turma_id, dia, aula, hora, disciplina, prof))
    conn.commit()
    return True, "Aula salva no horário."


def excluir_horario(conn, escola_id, turma_id, dia, aula):
    conn.execute("DELETE FROM horarios WHERE escola_id=? AND turma_id=? AND dia=? AND aula=?",
                 (escola_id, turma_id, dia, aula))
    conn.commit()
    return True, "Aula removida do horário."


def disciplinas_do_diario(conn, escola_id, turma_id):
    """Disciplinas da turma: vinculadas (turma_disciplinas) ou com aula no horário."""
    rows = conn.execute(
        """SELECT disciplina FROM turma_disciplinas WHERE escola_id=? AND turma_id=?
           UNION SELECT disciplina FROM horarios WHERE escola_id=? AND turma_id=?""",
        (escola_id, turma_id, escola_id, turma_id)).fetchall()
    return sorted(r[0] for r in rows)


def slots_horario(conn, escola_id, turma_id):
    """Aulas previstas por disciplina e dia da semana (1=Seg ... 5=Sex)."""
    return [{"disciplina": r["disciplina"], "dia": r["dia"], "n": r["n"]} for r in conn.execute(
        """SELECT disciplina, dia, COUNT(*) n FROM horarios WHERE escola_id=? AND turma_id=?
           GROUP BY disciplina, dia""", (escola_id, turma_id)).fetchall()]


def aulas_do_turma(conn, escola_id, turma_id):
    return conn.execute(
        """SELECT a.*, u.nome professor_nome FROM aulas a LEFT JOIN usuarios u ON u.id=a.professor_id
           WHERE a.escola_id=? AND a.turma_id=? ORDER BY a.data DESC, a.id DESC""",
        (escola_id, turma_id)).fetchall()


def lancamentos_turma(conn, escola_id, turma_id):
    """Chamada de todas as datas da turma: {data: {aluno_id: lancamento}}."""
    mapa = {}
    for r in conn.execute("SELECT * FROM diario_lancamentos WHERE escola_id=? AND turma_id=?",
                          (escola_id, turma_id)).fetchall():
        mapa.setdefault(r["data"], {})[r["aluno_id"]] = r
    return mapa


def anos_da_escola(conn, escola_id):
    return [r["ano"] for r in conn.execute(
        "SELECT ano FROM anos_letivos WHERE escola_id=? ORDER BY ano DESC", (escola_id,)).fetchall()]


def salvar_anexo(conn, escola_id, plano_id, nome, caminho):
    """Troca o arquivo do plano; devolve o caminho antigo (para apagar do disco)."""
    antigo = conn.execute("SELECT arquivo_caminho FROM planos_aula WHERE id=? AND escola_id=?",
                          (plano_id, escola_id)).fetchone()
    conn.execute("UPDATE planos_aula SET arquivo_nome=?, arquivo_caminho=? WHERE id=? AND escola_id=?",
                 (nome, caminho, plano_id, escola_id))
    conn.commit()
    return antigo["arquivo_caminho"] if antigo else ""


def _valor_nota(bruto):
    """Nota 0-10 (aceita virgula). Retorna (valor, erro) ; vazio -> (None, None)."""
    texto = (bruto or "").replace(",", ".").strip()
    if texto == "":
        return None, None
    try:
        v = float(texto)
    except ValueError:
        return None, "invalida"
    if not 0 <= v <= 10:
        return None, "fora"
    return round(v, 2), None


def medias_bimestre(conn, escola_id, turma_id, disciplina, bimestre):
    """Media ponderada (pelo peso) de cada aluno nas avaliacoes do bimestre/disciplina."""
    rows = conn.execute(
        """SELECT n.aluno_id, n.nota, COALESCE(a.peso, 1) peso FROM notas n
           JOIN avaliacoes a ON a.id=n.avaliacao_id
           WHERE n.escola_id=? AND a.turma_id=? AND a.disciplina=? AND a.bimestre=?""",
        (escola_id, turma_id, disciplina, bimestre)).fetchall()
    soma, pesos = {}, {}
    for r in rows:
        soma[r["aluno_id"]] = soma.get(r["aluno_id"], 0) + r["nota"] * r["peso"]
        pesos[r["aluno_id"]] = pesos.get(r["aluno_id"], 0) + r["peso"]
    return {aid: round(soma[aid] / pesos[aid], 2) for aid in soma if pesos[aid] > 0}


def frequencia_aluno(conn, escola_id, aluno_id):
    lanc = conn.execute("SELECT presente FROM diario_lancamentos WHERE escola_id=? AND aluno_id=?",
                        (escola_id, aluno_id)).fetchall()
    if not lanc:
        return None
    presentes = sum(1 for l in lanc if l["presente"])
    return round(presentes / len(lanc) * 100, 1)


def situacao_final(mf, freq, tem_recuperacao):
    if mf is None:
        return "Sem notas"
    if freq is not None and freq < FREQUENCIA_MINIMA:
        return "Reprovado por faltas"
    if mf >= MEDIA_APROVACAO:
        return "Aprovado"
    if not tem_recuperacao and mf >= MEDIA_RECUPERACAO_MIN:
        return "Recuperação final"
    return "Reprovado"


def resultado_final(conn, escola_id, turma_id, disciplina):
    """Resultado final por aluno: 1o a 4o bimestre, media anual (MA), frequencia, recuperacao (RF), media final (MF)."""
    bimestres = {b: medias_bimestre(conn, escola_id, turma_id, disciplina, b) for b in BIMESTRES}
    rf = {r["aluno_id"]: r["nota"] for r in conn.execute(
        "SELECT aluno_id, nota FROM recuperacao_final WHERE escola_id=? AND turma_id=? AND disciplina=?",
        (escola_id, turma_id, disciplina)).fetchall()}
    linhas = []
    for aluno in alunos_da_turma(conn, escola_id, turma_id):
        notas_b = [bimestres[b].get(aluno["id"]) for b in BIMESTRES]
        validas = [x for x in notas_b if x is not None]
        ma = round(sum(validas) / len(validas), 1) if validas else None
        recup = rf.get(aluno["id"])
        mf = ma if (ma is None or recup is None) else round((ma + recup) / 2, 1)
        freq = frequencia_aluno(conn, escola_id, aluno["id"])
        linhas.append({"aluno": aluno, "bimestres": notas_b, "ma": ma, "freq": freq, "rf": recup, "mf": mf,
                       "situacao": situacao_final(mf, freq, recup is not None)})
    return linhas


def salvar_grade_notas(conn, escola_id, turma_id, bimestre, form):
    """Notas da grade (campos nota_<avaliacao>_<aluno>). Vazio apaga a nota."""
    avaliacoes_ids = {r["id"] for r in conn.execute(
        "SELECT id FROM avaliacoes WHERE escola_id=? AND turma_id=? AND bimestre=?",
        (escola_id, turma_id, bimestre)).fetchall()}
    alunos_ids = {a["id"] for a in alunos_da_turma(conn, escola_id, turma_id)}
    salvas = apagadas = ignoradas = 0
    for chave, valor in form.items():
        m = re.fullmatch(r"nota_(\d+)_(\d+)", chave)
        if not m:
            continue
        av, al = int(m.group(1)), int(m.group(2))
        if av not in avaliacoes_ids or al not in alunos_ids:
            ignoradas += 1
            continue
        nota, erro = _valor_nota(valor)
        if erro:
            ignoradas += 1
            continue
        if nota is None:
            conn.execute("DELETE FROM notas WHERE escola_id=? AND avaliacao_id=? AND aluno_id=?", (escola_id, av, al))
            apagadas += 1
            continue
        conn.execute(
            """INSERT INTO notas (escola_id, avaliacao_id, aluno_id, turma_id, nota) VALUES (?,?,?,?,?)
               ON CONFLICT(avaliacao_id, aluno_id) DO UPDATE SET nota=excluded.nota""",
            (escola_id, av, al, turma_id, nota))
        salvas += 1
    conn.commit()
    return {"salvas": salvas, "apagadas": apagadas, "ignoradas": ignoradas}


def salvar_recuperacao_final(conn, escola_id, turma_id, disciplina, form):
    alunos_ids = [a["id"] for a in alunos_da_turma(conn, escola_id, turma_id)]
    salvas = ignoradas = 0
    for aid in alunos_ids:
        nota, erro = _valor_nota(form.get(f"rf_{aid}"))
        if erro:
            ignoradas += 1
            continue
        if nota is None:
            conn.execute("DELETE FROM recuperacao_final WHERE turma_id=? AND disciplina=? AND aluno_id=?",
                         (turma_id, disciplina, aid))
            continue
        conn.execute(
            """INSERT INTO recuperacao_final (escola_id, turma_id, disciplina, aluno_id, nota) VALUES (?,?,?,?,?)
               ON CONFLICT(turma_id, disciplina, aluno_id) DO UPDATE SET nota=excluded.nota""",
            (escola_id, turma_id, disciplina, aid, nota))
        salvas += 1
    conn.commit()
    return {"salvas": salvas, "ignoradas": ignoradas}


def calendario_eventos(conn, escola_id, ano_cfg):
    """Ano letivo, inicio, fim e todos os eventos (padrao + cadastrados pela escola)."""
    ano = ano_cfg["ano"] if ano_cfg else config.ANO_LETIVO
    inicio, fim = calendario.datas_do_ano(ano_cfg, ano, date(ano, 2, 1), date(ano, 12, 15))
    eventos = calendario.eventos_padrao(ano, inicio, fim, config.MUNICIPIO)
    rows = conn.execute("SELECT * FROM calendario_eventos WHERE escola_id=? AND ano=? ORDER BY data_ini",
                        (escola_id, ano)).fetchall()
    for r in rows:
        ini = date.fromisoformat(r["data_ini"])
        fim_ev = date.fromisoformat(r["data_fim"])
        eventos.append(calendario._evento(r["tipo"], ini, fim_ev, r["titulo"],
                                          None if r["dia_letivo"] is None else bool(r["dia_letivo"]),
                                          origem="escola", id_=r["id"]))
    return ano, inicio, fim, eventos


def salvar_evento_calendario(conn, escola_id, ano, form):
    """Cadastra um evento do calendario. Retorna o id ou None se os dados forem invalidos."""
    tipo = form.get("tipo", "")
    if tipo not in calendario.LETIVO_PADRAO:
        return None
    try:
        ini = date.fromisoformat(form.get("data_ini", ""))
        fim_ev = date.fromisoformat(form.get("data_fim") or form.get("data_ini", ""))
    except ValueError:
        return None
    if fim_ev < ini:
        return None
    titulo = (form.get("titulo") or "").strip() or tipo
    escolha = form.get("dia_letivo", "padrao")
    letivo = {"sim": 1, "nao": 0}.get(escolha)
    cur = conn.execute(
        """INSERT INTO calendario_eventos (escola_id, ano, tipo, titulo, data_ini, data_fim, dia_letivo)
           VALUES (?,?,?,?,?,?,?)""",
        (escola_id, ano, tipo, titulo[:120], ini.isoformat(), fim_ev.isoformat(), letivo))
    conn.commit()
    return cur.lastrowid


def excluir_evento_calendario(conn, escola_id, evento_id):
    """Remove um evento cadastrado pela escola (os padroes nao podem ser excluidos)."""
    cur = conn.execute("DELETE FROM calendario_eventos WHERE escola_id=? AND id=?", (escola_id, evento_id))
    conn.commit()
    return cur.rowcount > 0


def usuario_da_escola(conn, escola_id, usuario_id):
    return conn.execute("SELECT * FROM usuarios WHERE id=? AND escola_id=?", (usuario_id, escola_id)).fetchone()


def vinculos_usuario(conn, escola_id, usuario_id):
    """Lista legivel dos vinculos do usuario: turmas em que e regente e disciplinas que leciona."""
    itens = [f"{r['nome']} (regente)" for r in conn.execute(
        "SELECT nome FROM turmas WHERE escola_id=? AND professor_id=? ORDER BY nome", (escola_id, usuario_id))]
    itens += [f"{r['turma']} · {r['disciplina']}" for r in conn.execute(
        """SELECT t.nome turma, d.disciplina FROM turma_disciplinas d JOIN turmas t ON t.id=d.turma_id
           WHERE d.escola_id=? AND d.professor_id=? ORDER BY t.nome, d.disciplina""", (escola_id, usuario_id))]
    return itens


def atualizar_usuario(conn, escola_id, ator_id, ator_papel, usuario_id, form):
    """Edita nome, papel e situação (ativo/inativo) de um usuário da escola. Retorna (ok, mensagem)."""
    u = usuario_da_escola(conn, escola_id, usuario_id)
    if not u:
        return False, "Usuário não encontrado nesta escola."
    if u["papel"] == "gestor" and ator_papel != "gestor":
        return False, "Só a gestão da rede altera este usuário."
    nome = _texto(form.get("nome"))
    if len(nome) < 3:
        return False, "Informe o nome completo."
    papel = form.get("papel") or u["papel"]
    if papel not in PAPEIS:
        return False, "Papel inválido."
    if papel == "gestor" and ator_papel != "gestor":
        return False, "Só a gestão da rede cria ou promove gestores."
    ativo = 0 if form.get("ativo") == "0" else 1
    if usuario_id == ator_id and (ativo == 0 or papel != u["papel"]):
        return False, "Você não pode desativar a sua própria conta nem trocar o seu papel."
    vinculos = vinculos_usuario(conn, escola_id, usuario_id)
    if vinculos and (ativo == 0 or papel != "professor"):
        acao = "desativar" if ativo == 0 else "mudar o papel de"
        return False, (f"Retire os vínculos antes de {acao} este usuário: " + "; ".join(vinculos) + ".")
    conn.execute("UPDATE usuarios SET nome=?, papel=?, ativo=? WHERE id=? AND escola_id=?",
                 (nome, papel, ativo, usuario_id, escola_id))
    if ativo == 0:
        conn.execute("DELETE FROM sessoes WHERE usuario_id=?", (usuario_id,))
    conn.commit()
    return True, "Usuário atualizado." if ativo else "Usuário desativado. Ele não consegue mais entrar."


def redefinir_senha_usuario(conn, escola_id, usuario_id, senha):
    """Coordenação define nova senha provisória; a pessoa troca no primeiro acesso."""
    u = usuario_da_escola(conn, escola_id, usuario_id)
    if not u:
        return False, "Usuário não encontrado nesta escola."
    senha = senha or ""
    if len(senha) < 8 or not (any(c.isdigit() for c in senha) and any(c.isalpha() for c in senha)):
        return False, "A senha provisória precisa ter 8 caracteres, com letras e números."
    if senha == u["cpf"]:
        return False, "A senha provisória não pode ser o CPF."
    h, salt = hash_senha(senha)
    conn.execute("UPDATE usuarios SET senha_hash=?, salt=?, trocar_senha=1 WHERE id=? AND escola_id=?",
                 (h, salt, usuario_id, escola_id))
    conn.execute("DELETE FROM sessoes WHERE usuario_id=?", (usuario_id,))
    conn.commit()
    return True, "Senha provisória definida. A pessoa vai trocá-la no próximo acesso."


# ---------- copias de seguranca e exportacao ----------

def _pasta_copias():
    return os.path.join(os.path.dirname(DB_PATH), "backups")


def gerar_copia(destino):
    """Copia completa e consistente do banco (API de backup do SQLite), mesmo com o sistema em uso."""
    os.makedirs(os.path.dirname(destino) or ".", exist_ok=True)
    origem = sqlite3.connect(DB_PATH)
    try:
        alvo = sqlite3.connect(destino)
        try:
            origem.backup(alvo)
        finally:
            alvo.close()
    finally:
        origem.close()
    return destino


def backup_automatico(manter=30):
    """Uma copia por dia em data/backups; remove as mais antigas além de `manter`."""
    pasta = _pasta_copias()
    os.makedirs(pasta, exist_ok=True)
    destino = os.path.join(pasta, f"app-{date.today().isoformat()}.db")
    if not os.path.exists(destino):
        gerar_copia(destino)
    arquivos = listar_copias()
    for antigo in arquivos[:-manter]:
        os.remove(os.path.join(pasta, antigo))
    return destino


def listar_copias():
    pasta = _pasta_copias()
    if not os.path.isdir(pasta):
        return []
    return sorted(f for f in os.listdir(pasta) if f.startswith("app-") and f.endswith(".db"))


def exportar_csv(conn, escola_id, tipo):
    """CSV com separador ';' e UTF-8 com BOM (abre com acentos no Excel). tipo: alunos, turmas ou equipe."""
    buf = io.StringIO()
    w = csv.writer(buf, delimiter=";")
    if tipo == "alunos":
        w.writerow(["Matrícula", "Nome", "Turma", "Data de nascimento", "Responsável", "Telefone", "Situação"])
        for a in listar_alunos(conn, escola_id):
            w.writerow([a["matricula"], a["nome"], a["turma_nome"], a["data_nascimento"], a["responsavel"],
                        a["contato"], a["situacao"]])
    elif tipo == "turmas":
        w.writerow(["Turma", "Série", "Turno", "Ano letivo", "Professor regente"])
        for t in turmas_da_escola(conn, escola_id, ano=None):
            regente = conn.execute("SELECT nome FROM usuarios WHERE id=?", (t["professor_id"],)).fetchone() \
                if t["professor_id"] else None
            w.writerow([t["nome"], t["serie"], t["turno"], t["ano"], regente["nome"] if regente else ""])
    elif tipo == "equipe":
        w.writerow(["Nome", "CPF", "Papel", "Situação"])
        for u in listar_usuarios(conn, escola_id):
            if u["escola_id"] != escola_id:
                continue
            w.writerow([u["nome"], u["cpf"], PAPEIS_TEXTO.get(u["papel"], u["papel"]),
                        "Ativo" if u["ativo"] else "Inativo"])
    else:
        raise ValueError("tipo de exportação desconhecido")
    return "\ufeff" + buf.getvalue()


PAPEIS_TEXTO = {"professor": "Professor(a)", "coordenador": "Coordenação", "gestor": "Gestão da rede"}


# ---------- cadastro amplo: professores, disciplinas, turmas, aulas e configuracao ----------

SITUACOES_TURMA = ["Ativa", "Inativa"]
PERIODOS_AULA = {"Manhã": ("00:00", "12:00"), "Tarde": ("12:00", "18:00"), "Noite": ("18:00", "23:59")}
UFS = ["AC", "AL", "AM", "AP", "BA", "CE", "DF", "ES", "GO", "MA", "MG", "MS", "MT", "PA", "PB", "PE", "PI",
       "PR", "RJ", "RN", "RO", "RR", "RS", "SC", "SE", "SP", "TO"]


def _hora_ok(texto):
    return bool(re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", texto or ""))


def disciplinas_validas(conn, escola_id):
    """Disciplinas cadastradas e ativas da escola; sem cadastro, vale a lista padrão."""
    nomes = [r["nome"] for r in conn.execute(
        "SELECT nome FROM disciplinas WHERE escola_id=? AND ativa=1 ORDER BY nome", (escola_id,))]
    return nomes or list(DISCIPLINAS)


def listar_disciplinas(conn, escola_id, busca="", status=""):
    sql = """SELECT d.*, (SELECT COUNT(*) FROM turma_disciplinas td WHERE td.escola_id=d.escola_id
                          AND td.disciplina=d.nome) turmas
             FROM disciplinas d WHERE d.escola_id=?"""
    params = [escola_id]
    if busca:
        sql += " AND lower(d.nome) LIKE ?"
        params.append(f"%{busca.lower()}%")
    if status == "Ativa":
        sql += " AND d.ativa=1"
    elif status == "Inativa":
        sql += " AND d.ativa=0"
    return conn.execute(sql + " ORDER BY d.nome", params).fetchall()


def disciplina_por_id(conn, escola_id, disciplina_id):
    return conn.execute("SELECT * FROM disciplinas WHERE id=? AND escola_id=?", (disciplina_id, escola_id)).fetchone()


def salvar_disciplina(conn, escola_id, form):
    """Cria ou edita disciplina e a vincula às turmas escolhidas. Retorna (id, erro)."""
    nome = _texto(form.get("nome"), 60)
    if len(nome) < 2:
        return None, "Informe o nome da disciplina."
    try:
        carga = int(form.get("carga_horaria") or 0)
    except ValueError:
        return None, "Carga horária deve ser um número (h/a)."
    if not 0 <= carga <= 2000:
        return None, "Carga horária fora do intervalo (0 a 2000 h/a)."
    ativa = 0 if form.get("status") == "Inativa" else 1
    did = int(form.get("disciplina_id") or 0)
    duplicada = conn.execute("SELECT id FROM disciplinas WHERE escola_id=? AND lower(nome)=lower(?) AND id<>?",
                             (escola_id, nome, did)).fetchone()
    if duplicada:
        return None, f"Já existe a disciplina “{nome}”."
    if did:
        atual = disciplina_por_id(conn, escola_id, did)
        if not atual:
            return None, "Disciplina não encontrada nesta escola."
        if atual["nome"] != nome:
            conn.execute("UPDATE turma_disciplinas SET disciplina=? WHERE escola_id=? AND disciplina=?",
                         (nome, escola_id, atual["nome"]))
            conn.execute("UPDATE horarios SET disciplina=? WHERE escola_id=? AND disciplina=?",
                         (nome, escola_id, atual["nome"]))
        conn.execute("UPDATE disciplinas SET nome=?, carga_horaria=?, ativa=? WHERE id=? AND escola_id=?",
                     (nome, carga, ativa, did, escola_id))
    else:
        cur = conn.execute("INSERT INTO disciplinas (escola_id, nome, carga_horaria, ativa) VALUES (?,?,?,?)",
                           (escola_id, nome, carga, ativa))
        did = cur.lastrowid
    # vinculos com turmas: inclui as escolhidas; remove as desmarcadas que não têm professor definido
    escolhidas = {int(x) for x in str(form.get("turmas") or "").split(",") if x.strip().isdigit()}
    escolhidas = {t for t in escolhidas if turma(conn, escola_id, t)}
    for tid in escolhidas:
        conn.execute("""INSERT INTO turma_disciplinas (escola_id, turma_id, disciplina, professor_id) VALUES (?,?,?,NULL)
                        ON CONFLICT(turma_id, disciplina) DO NOTHING""", (escola_id, tid, nome))
    for r in conn.execute("SELECT turma_id FROM turma_disciplinas WHERE escola_id=? AND disciplina=? AND professor_id IS NULL",
                          (escola_id, nome)).fetchall():
        if r["turma_id"] not in escolhidas:
            conn.execute("DELETE FROM turma_disciplinas WHERE escola_id=? AND turma_id=? AND disciplina=?",
                         (escola_id, r["turma_id"], nome))
    conn.commit()
    return did, None


def excluir_disciplina(conn, escola_id, disciplina_id):
    d = disciplina_por_id(conn, escola_id, disciplina_id)
    if not d:
        return False, "Disciplina não encontrada nesta escola."
    usos = conn.execute("""SELECT (SELECT COUNT(*) FROM turma_disciplinas WHERE escola_id=?1 AND disciplina=?2) +
                           (SELECT COUNT(*) FROM horarios WHERE escola_id=?1 AND disciplina=?2) +
                           (SELECT COUNT(*) FROM avaliacoes WHERE escola_id=?1 AND disciplina=?2)""",
                        (escola_id, d["nome"])).fetchone()[0]
    if usos:
        return False, "Esta disciplina está em turmas, aulas ou avaliações. Desative-a em vez de excluir."
    conn.execute("DELETE FROM disciplinas WHERE id=? AND escola_id=?", (disciplina_id, escola_id))
    conn.commit()
    return True, "Disciplina excluída."


def listar_professores(conn, escola_id, busca="", disciplina="", status=""):
    sql = """SELECT u.*, (SELECT GROUP_CONCAT(DISTINCT td.disciplina) FROM turma_disciplinas td
                          WHERE td.escola_id=u.escola_id AND td.professor_id=u.id) disciplinas
             FROM usuarios u WHERE u.escola_id=? AND u.papel='professor'"""
    params = [escola_id]
    if busca:
        sql += " AND (lower(u.nome) LIKE ? OR u.cpf LIKE ?)"
        digitos = re.sub(r"\D", "", busca)
        params += [f"%{busca.lower()}%", f"%{digitos}%"]
    if status == "Ativo":
        sql += " AND u.ativo=1"
    elif status == "Inativo":
        sql += " AND u.ativo=0"
    if disciplina:
        sql += """ AND u.id IN (SELECT professor_id FROM turma_disciplinas WHERE escola_id=? AND disciplina=?)"""
        params += [escola_id, disciplina]
    return conn.execute(sql + " ORDER BY u.nome", params).fetchall()


CAMPOS_PROFESSOR = ["rg", "email", "telefone", "celular", "data_admissao", "formacao", "especializacao", "cep",
                    "logradouro", "numero", "complemento", "bairro", "cidade", "uf", "observacoes"]


def salvar_professor(conn, escola_id, form, foto_nome=None):
    """Cadastra ou edita professor com ficha completa. Na criação, define a senha inicial.
    Retorna (uid, erro)."""
    nome = _texto(form.get("nome"))
    if len(nome) < 3:
        return None, "Informe o nome completo do professor."
    cpf = re.sub(r"\D", "", form.get("cpf", ""))
    if len(cpf) != 11:
        return None, "CPF deve ter 11 dígitos."
    uid = int(form.get("usuario_id") or 0)
    atual = usuario_da_escola(conn, escola_id, uid) if uid else None
    if uid and not atual:
        return None, "Professor não encontrado nesta escola."
    outro = conn.execute("SELECT id FROM usuarios WHERE cpf=? AND id<>?", (cpf, uid)).fetchone()
    if outro:
        return None, "Já existe uma pessoa com este CPF."
    campos = {c: _texto(form.get(c), 200) for c in CAMPOS_PROFESSOR}
    campos["cep"] = re.sub(r"\D", "", campos["cep"])[:8]
    campos["uf"] = campos["uf"].upper()
    if campos["uf"] and campos["uf"] not in UFS:
        return None, "UF inválida."
    if campos["email"] and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", campos["email"]):
        return None, "E-mail em formato inválido."
    admissao, erro = _data_iso(form.get("data_admissao"))
    if erro:
        return None, erro.replace("nascimento", "admissão")
    campos["data_admissao"] = admissao or ""
    ativo = 0 if form.get("status") == "Inativo" else 1
    if uid:
        if atual["papel"] != "professor":
            return None, "Este usuário não é professor."
        if not ativo and vinculos_usuario(conn, escola_id, uid):
            return None, "Retire os vínculos com turmas antes de inativar este professor."
        sets = ", ".join(f"{c}=?" for c in CAMPOS_PROFESSOR)
        conn.execute(f"UPDATE usuarios SET nome=?, cpf=?, ativo=?, {sets}"
                     + (", foto=?" if foto_nome else "") + " WHERE id=? AND escola_id=?",
                     [nome, cpf, ativo, *campos.values(), *([foto_nome] if foto_nome else []), uid, escola_id])
        if not ativo:
            conn.execute("DELETE FROM sessoes WHERE usuario_id=?", (uid,))
    else:
        senha = form.get("senha", "")
        if len(senha) < 8 or not (any(c.isdigit() for c in senha) and any(c.isalpha() for c in senha)):
            return None, "A senha inicial precisa ter 8 caracteres, com letras e números."
        if senha == cpf:
            return None, "A senha inicial não pode ser o CPF."
        if conn.execute("SELECT id FROM usuarios WHERE cpf=?", (cpf,)).fetchone():
            return None, "Já existe uma pessoa com este CPF."
        uid = _usuario(conn, nome, cpf, senha, "professor", escola_id, trocar=1)
        sets = ", ".join(f"{c}=?" for c in CAMPOS_PROFESSOR)
        conn.execute(f"UPDATE usuarios SET {sets}" + (", foto=?" if foto_nome else "")
                     + " WHERE id=?", [*campos.values(), *([foto_nome] if foto_nome else []), uid])
    conn.commit()
    return uid, None


def excluir_professor(conn, escola_id, uid):
    """Professor sem vínculos, aulas ou registros pode ser excluído; caso contrário, fica inativo."""
    u = usuario_da_escola(conn, escola_id, uid)
    if not u or u["papel"] != "professor":
        return False, "Professor não encontrado nesta escola."
    if vinculos_usuario(conn, escola_id, uid):
        return False, "Este professor tem turmas ou disciplinas vinculadas. Retire os vínculos ou inative o cadastro."
    registros = conn.execute("""SELECT (SELECT COUNT(*) FROM aulas WHERE professor_id=?1 AND escola_id=?2) +
                                (SELECT COUNT(*) FROM horarios WHERE professor_id=?1 AND escola_id=?2) +
                                (SELECT COUNT(*) FROM planos_aula WHERE professor_id=?1 AND escola_id=?2)""",
                             (uid, escola_id)).fetchone()[0]
    if registros:
        return False, "Este professor já tem aulas ou planos registrados. Inative o cadastro em vez de excluir."
    conn.execute("DELETE FROM sessoes WHERE usuario_id=?", (uid,))
    conn.execute("DELETE FROM usuarios WHERE id=? AND escola_id=?", (uid, escola_id))
    conn.commit()
    return True, "Professor excluído."


def listar_turmas_gestao(conn, escola_id, nome="", periodo="", status="", ano=None):
    cfg = ano_ativo(conn, escola_id)
    ano = ano or (cfg["ano"] if cfg else config.ANO_LETIVO)
    sql = """SELECT t.*, u.nome professor_nome,
             (SELECT COUNT(*) FROM alunos a WHERE a.turma_id=t.id AND a.escola_id=t.escola_id AND a.situacao='Ativo') alunos
             FROM turmas t LEFT JOIN usuarios u ON u.id=t.professor_id
             WHERE t.escola_id=? AND t.ano=?"""
    params = [escola_id, ano]
    if nome:
        sql += " AND lower(t.nome) LIKE ?"
        params.append(f"%{nome.lower()}%")
    if periodo in TURNOS_TURMA:
        sql += " AND t.turno=?"
        params.append(periodo)
    if status in SITUACOES_TURMA:
        sql += " AND t.status=?"
        params.append(status)
    return conn.execute(sql + " ORDER BY t.nome", params).fetchall()


TURNOS_TURMA = ["Manhã", "Tarde", "Noite", "Integral"]


def salvar_aula(conn, escola_id, form):
    """Cadastra ou edita uma aula do quadro: turma, professor, disciplina, dia, horário e sala.
    Não deixa turma, professor ou sala em dois lugares no mesmo horário. Retorna (id, erro)."""
    turma_id = int(form.get("turma_id") or 0)
    t = turma(conn, escola_id, turma_id)
    if not t:
        return None, "Escolha a turma."
    try:
        dia = int(form.get("dia") or 0)
    except ValueError:
        dia = 0
    if dia not in [d for d, _ in DIAS_HORARIO]:
        return None, "Escolha o dia da semana (segunda a sexta)."
    inicio, fim = _texto(form.get("hora_inicio"), 5), _texto(form.get("hora_fim"), 5)
    if not (_hora_ok(inicio) and _hora_ok(fim)):
        return None, "Informe o horário de início e de fim (HH:MM)."
    if fim <= inicio:
        return None, "O horário de fim precisa ser depois do início."
    disciplina = form.get("disciplina", "")
    if disciplina not in disciplinas_validas(conn, escola_id):
        return None, "Escolha uma disciplina cadastrada."
    prof = int(form.get("professor_id") or 0) or None
    if not prof or not conn.execute(
            "SELECT 1 FROM usuarios WHERE id=? AND escola_id=? AND papel='professor' AND ativo=1",
            (prof, escola_id)).fetchone():
        return None, "Escolha um professor ativo."
    sala = _texto(form.get("sala"), 40)
    aid = int(form.get("aula_id") or 0)
    if aid and not conn.execute("SELECT 1 FROM horarios WHERE id=? AND escola_id=?", (aid, escola_id)).fetchone():
        return None, "Aula não encontrada nesta escola."

    def conflito(sql, params):
        return conn.execute(sql, params).fetchone()

    base = "AND id<>? AND hora_fim<>'' AND hora<? AND hora_fim>?"
    if conflito(f"SELECT 1 FROM horarios WHERE escola_id=? AND turma_id=? AND dia=? {base}",
                (escola_id, turma_id, dia, aid, fim, inicio)):
        return None, "Esta turma já tem aula nesse horário."
    if conflito(f"SELECT 1 FROM horarios WHERE escola_id=? AND professor_id=? AND dia=? {base}",
                (escola_id, prof, dia, aid, fim, inicio)):
        return None, "Este professor já tem aula nesse horário, em outra turma."
    if sala and conflito(f"SELECT 1 FROM horarios WHERE escola_id=? AND sala=? AND dia=? {base}",
                         (escola_id, sala, dia, aid, fim, inicio)):
        return None, f"A sala {sala} já está ocupada nesse horário."
    if aid:
        conn.execute("""UPDATE horarios SET dia=?, hora=?, hora_fim=?, disciplina=?, professor_id=?, sala=?
                        WHERE id=? AND escola_id=?""", (dia, inicio, fim, disciplina, prof, sala, aid, escola_id))
        conn.commit()
        return aid, None
    usados = {r["aula"] for r in conn.execute("SELECT aula FROM horarios WHERE escola_id=? AND turma_id=? AND dia=?",
                                              (escola_id, turma_id, dia))}
    livre = next((n for n in range(1, AULAS_MAX + 1) if n not in usados), None)
    if livre is None:
        return None, f"A turma já tem {AULAS_MAX} aulas nesse dia."
    cur = conn.execute("""INSERT INTO horarios (escola_id, turma_id, dia, aula, hora, hora_fim, disciplina,
                          professor_id, sala) VALUES (?,?,?,?,?,?,?,?,?)""",
                       (escola_id, turma_id, dia, livre, inicio, fim, disciplina, prof, sala))
    conn.commit()
    return cur.lastrowid, None


def listar_aulas_quadro(conn, escola_id, turma_id=None, professor_id=None, disciplina="", dia=None, periodo="", sala=""):
    cfg = ano_ativo(conn, escola_id)
    sql = """SELECT h.*, t.nome turma_nome, t.ano turma_ano, u.nome professor_nome
             FROM horarios h JOIN turmas t ON t.id=h.turma_id LEFT JOIN usuarios u ON u.id=h.professor_id
             WHERE h.escola_id=?"""
    params = [escola_id]
    if cfg:
        sql += " AND t.ano=?"
        params.append(cfg["ano"])
    if turma_id:
        sql += " AND h.turma_id=?"
        params.append(turma_id)
    if professor_id:
        sql += " AND h.professor_id=?"
        params.append(professor_id)
    if disciplina:
        sql += " AND h.disciplina=?"
        params.append(disciplina)
    if dia:
        sql += " AND h.dia=?"
        params.append(dia)
    if sala:
        sql += " AND lower(h.sala) LIKE ?"
        params.append(f"%{sala.lower()}%")
    if periodo in PERIODOS_AULA:
        ini, fim = PERIODOS_AULA[periodo]
        sql += " AND h.hora>=? AND h.hora<?"
        params += [ini, fim]
    return conn.execute(sql + " ORDER BY h.dia, h.hora, t.nome", params).fetchall()


def aula_horario_por_id(conn, escola_id, aula_id):
    return conn.execute("SELECT * FROM horarios WHERE id=? AND escola_id=?", (aula_id, escola_id)).fetchone()


def excluir_aula_quadro(conn, escola_id, aula_id):
    if not aula_horario_por_id(conn, escola_id, aula_id):
        return False, "Aula não encontrada nesta escola."
    conn.execute("DELETE FROM horarios WHERE id=? AND escola_id=?", (aula_id, escola_id))
    conn.commit()
    return True, "Aula removida do quadro."


def checklist_configuracao(conn, escola_id):
    """Cinco etapas da configuração inicial, com contagem e a tela da próxima ação."""
    cfg = ano_ativo(conn, escola_id)
    ano = cfg["ano"] if cfg else config.ANO_LETIVO
    prof = conn.execute("SELECT COUNT(*) FROM usuarios WHERE escola_id=? AND papel='professor' AND ativo=1",
                        (escola_id,)).fetchone()[0]
    disc = conn.execute("SELECT COUNT(*) FROM disciplinas WHERE escola_id=? AND ativa=1", (escola_id,)).fetchone()[0]
    turmas = conn.execute("SELECT COUNT(*) FROM turmas WHERE escola_id=? AND ano=?", (escola_id, ano)).fetchone()[0]
    aulas = conn.execute("""SELECT COUNT(*) FROM horarios h JOIN turmas t ON t.id=h.turma_id
                            WHERE h.escola_id=? AND t.ano=?""", (escola_id, ano)).fetchone()[0]
    alunos = conn.execute("""SELECT COUNT(*) FROM alunos a JOIN turmas t ON t.id=a.turma_id
                             WHERE a.escola_id=? AND t.ano=? AND a.situacao='Ativo'""", (escola_id, ano)).fetchone()[0]
    return [
        {"etapa": "Professores", "quantidade": prof, "link": "/professores", "feito": prof > 0},
        {"etapa": "Disciplinas", "quantidade": disc, "link": "/disciplinas", "feito": disc > 0},
        {"etapa": "Turmas", "quantidade": turmas, "link": "/turmas", "feito": turmas > 0},
        {"etapa": "Aulas", "quantidade": aulas, "link": "/aulas", "feito": aulas > 0},
        {"etapa": "Alunos", "quantidade": alunos, "link": "/alunos", "feito": alunos > 0},
    ]
