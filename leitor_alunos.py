"""Leitura de listas de alunos a partir de arquivos (PDF, DOCX, CSV/TXT).

Cada arquivo vira uma lista de registros:
    {"nome": ..., "matricula": ..., "data_nascimento": "dd/mm/aaaa" ou "", "responsavel": "", "contato": ""}
Linhas que nao tem nome e matricula reconheciveis ficam em "nao_lidas", para a coordenacao
conferir na tela de previa. Nada e gravado aqui: quem grava e a validacao de aluno do sistema.
"""
import csv
import io
import re
import xml.etree.ElementTree as ET
import zipfile

LIMITE_LINHAS = 400
EXTENSOES = (".pdf", ".docx", ".csv", ".txt")

_MATRICULA = re.compile(r"(?<![\d/.-])\d{4,}(?![\d/.-])")
_DATA = re.compile(r"\b(\d{2})/(\d{2})/(\d{4})\b")
_CABECALHO = re.compile(r"^(nome|aluno|alunos|matr[ií]cula|turma|relat[oó]rio|lista|p[aá]gina|escola|ano)\b", re.I)
_CAMPOS_CSV = {
    "nome": "nome", "aluno": "nome",
    "matricula": "matricula", "matrícula": "matricula", "matrucula": "matricula",
    "nascimento": "data_nascimento", "data de nascimento": "data_nascimento", "data_nascimento": "data_nascimento",
    "responsavel": "responsavel", "responsável": "responsavel", "nome do responsavel": "responsavel",
    "nome do responsável": "responsavel",
    "telefone": "contato", "contato": "contato", "celular": "contato", "telefone do responsavel": "contato",
    "telefone do responsável": "contato",
}


class ErroArquivo(Exception):
    pass


def _registro(nome="", matricula="", nascimento="", responsavel="", contato=""):
    return {"nome": nome.strip(), "matricula": matricula.strip(), "data_nascimento": nascimento.strip(),
            "responsavel": responsavel.strip(), "contato": contato.strip()}


def _linha_para_registro(texto):
    """Tenta achar matricula e nome numa linha livre (PDF e Word)."""
    texto = re.sub(r"\s+", " ", texto).strip()
    if not texto or _CABECALHO.match(texto):
        return None
    m = _MATRICULA.search(texto)
    if not m:
        return None
    nascimento = ""
    dm = _DATA.search(texto)
    if dm:
        nascimento = dm.group(0)
    resto = (texto[:m.start()] + " " + texto[m.end():])
    resto = _DATA.sub(" ", resto)
    # tira numeracao inicial (1, 1., 1-) e separadores
    resto = re.sub(r"^\s*\d{1,3}\s*[.)\-]?\s+", " ", resto)
    resto = re.sub(r"[|;:,\t]+", " ", resto)
    resto = re.sub(r"\s+", " ", resto).strip(" -–")
    letras = re.findall(r"[A-Za-zÀ-ÿ]", resto)
    if len(letras) < 5 or len(resto.split()) < 2:
        return None
    return _registro(nome=resto, matricula=m.group(0), nascimento=nascimento)


def _separar(linhas_texto):
    registros, nao_lidas = [], []
    for linha in linhas_texto:
        linha = (linha or "").strip()
        if not linha:
            continue
        reg = _linha_para_registro(linha)
        if reg:
            registros.append(reg)
        elif not _CABECALHO.match(linha) and len(linha) > 3:
            nao_lidas.append(linha)
    return registros, nao_lidas


def ler_pdf(dados):
    try:
        from pypdf import PdfReader
    except ImportError as erro:
        raise ErroArquivo("Leitura de PDF indisponível neste programa (biblioteca pypdf ausente).") from erro
    try:
        leitor = PdfReader(io.BytesIO(dados))
        linhas = []
        for pagina in leitor.pages:
            linhas.extend((pagina.extract_text() or "").splitlines())
    except Exception as erro:  # arquivo corrompido ou protegido
        raise ErroArquivo("Não consegui abrir este PDF. Confira se o arquivo não está protegido por senha.") from erro
    if not any(l.strip() for l in linhas):
        raise ErroArquivo("Este PDF não tem texto (provavelmente é uma foto ou digitalização). "
                          "Envie o arquivo original em Word, CSV ou PDF com texto.")
    return linhas


def ler_docx(dados):
    ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    try:
        with zipfile.ZipFile(io.BytesIO(dados)) as z:
            xml = z.read("word/document.xml")
    except (zipfile.BadZipFile, KeyError) as erro:
        raise ErroArquivo("Não consegui abrir este documento Word (.docx).") from erro
    raiz = ET.fromstring(xml)
    corpo = raiz.find(ns + "body")
    linhas = []

    def texto_de(el):
        return "".join(t.text or "" for t in el.iter(ns + "t"))

    for el in list(corpo or []):
        if el.tag == ns + "p":
            linhas.append(texto_de(el))
        elif el.tag == ns + "tbl":
            for tr in el.iter(ns + "tr"):
                celulas = [texto_de(tc) for tc in tr.iter(ns + "tc")]
                linhas.append(" ; ".join(c for c in celulas if c.strip()))
    return linhas


def ler_csv(dados):
    try:
        texto = dados.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = dados.decode("latin-1")
    amostra = texto[:2048]
    try:
        separador = csv.Sniffer().sniff(amostra, delimiters=";,\t").delimiter
    except csv.Error:
        separador = ";"
    linhas = list(csv.reader(io.StringIO(texto), delimiter=separador))
    if not linhas:
        return [], []
    mapa = {}
    cabecalho = [c.strip().lower() for c in linhas[0]]
    for i, c in enumerate(cabecalho):
        if c in _CAMPOS_CSV:
            mapa[_CAMPOS_CSV[c]] = i
    registros, nao_lidas = [], []
    if "nome" in mapa and "matricula" in mapa:
        inicio = 1
    else:  # sem cabecalho: ordem nome;matricula;nascimento;responsavel;contato
        mapa = {"nome": 0, "matricula": 1, "data_nascimento": 2, "responsavel": 3, "contato": 4}
        inicio = 0
    for linha in linhas[inicio:]:
        if not any(c.strip() for c in linha):
            continue

        def campo(chave):
            i = mapa.get(chave)
            return linha[i].strip() if i is not None and i < len(linha) else ""

        nome, matricula = campo("nome"), campo("matricula")
        if nome and matricula:
            registros.append(_registro(nome, matricula, campo("data_nascimento"), campo("responsavel"), campo("contato")))
        else:
            nao_lidas.append(";".join(linha))
    return registros, nao_lidas


def ler_arquivo(nome_arquivo, dados):
    """Retorna (registros, nao_lidas). Levanta ErroArquivo com mensagem para a tela."""
    if not dados:
        raise ErroArquivo("O arquivo está vazio.")
    nome = (nome_arquivo or "").lower()
    if not nome.endswith(EXTENSOES):
        raise ErroArquivo("Formato não aceito. Envie PDF, Word (.docx) ou CSV.")
    if nome.endswith(".pdf"):
        registros, nao_lidas = _separar(ler_pdf(dados))
    elif nome.endswith(".docx"):
        registros, nao_lidas = _separar(ler_docx(dados))
    else:
        registros, nao_lidas = ler_csv(dados)
    if not registros:
        raise ErroArquivo("Nenhum aluno reconhecido. O arquivo precisa ter nome e número de matrícula em cada linha.")
    if len(registros) > LIMITE_LINHAS:
        raise ErroArquivo(f"Arquivo com mais de {LIMITE_LINHAS} alunos. Divida em partes.")
    return registros, nao_lidas
