"""Leitura de listas de alunos (PDF, Word, CSV) para a importacao por turma.

Rodar:  python3 -m unittest discover -s tests -v
"""
import io
import os
import sys
import unittest
import zipfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import leitor_alunos as L  # noqa: E402


def pdf_com_texto(linhas):
    """PDF minimo com uma linha de texto por item (Helvetica)."""
    fluxo = "BT /F1 11 Tf 40 780 Td 14 TL " + " ".join(
        f"({l.replace('(', '').replace(')', '')}) Tj T*" for l in linhas) + " ET"
    objetos = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 842] /Contents 4 0 R "
        "/Resources << /Font << /F1 5 0 R >> >> >>",
        f"<< /Length {len(fluxo)} >>\nstream\n{fluxo}\nendstream",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    saida = b"%PDF-1.4\n"
    posicoes = []
    for i, obj in enumerate(objetos, 1):
        posicoes.append(len(saida))
        saida += f"{i} 0 obj\n{obj}\nendobj\n".encode("latin-1")
    xref = len(saida)
    saida += f"xref\n0 {len(objetos) + 1}\n0000000000 65535 f \n".encode()
    for p in posicoes:
        saida += f"{p:010d} 00000 n \n".encode()
    saida += f"trailer\n<< /Size {len(objetos) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    return saida


def docx_com(paragrafos, tabela=None):
    ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    corpo = "".join(f"<w:p><w:r><w:t>{p}</w:t></w:r></w:p>" for p in paragrafos)
    if tabela:
        linhas = "".join("<w:tr>" + "".join(f"<w:tc><w:p><w:r><w:t>{c}</w:t></w:r></w:p></w:tc>" for c in lin)
                         + "</w:tr>" for lin in tabela)
        corpo += f"<w:tbl>{linhas}</w:tbl>"
    xml = f'<?xml version="1.0" encoding="UTF-8"?><w:document {ns}><w:body>{corpo}</w:body></w:document>'
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("word/document.xml", xml)
    return buf.getvalue()


class Csv(unittest.TestCase):
    def test_com_cabecalho_e_colunas_extras(self):
        dados = "Nome;Matrícula;Data de nascimento;Responsável\nMaria Silva;2027001;10/05/2012;Ana Silva\n".encode()
        regs, nao = L.ler_arquivo("turma.csv", dados)
        self.assertEqual(regs[0]["nome"], "Maria Silva")
        self.assertEqual(regs[0]["matricula"], "2027001")
        self.assertEqual(regs[0]["data_nascimento"], "10/05/2012")
        self.assertEqual(regs[0]["responsavel"], "Ana Silva")
        self.assertEqual(nao, [])

    def test_sem_cabecalho_usa_ordem_padrao(self):
        regs, _ = L.ler_arquivo("l.csv", "João Pedro;2027002\nAna Lima;2027003\n".encode())
        self.assertEqual([r["matricula"] for r in regs], ["2027002", "2027003"])

    def test_linha_sem_matricula_vai_para_nao_lidas(self):
        regs, nao = L.ler_arquivo("l.csv", "Maria Silva;2027001\nSem matricula;\n".encode())
        self.assertEqual(len(regs), 1)
        self.assertEqual(nao, ["Sem matricula;"])

    def test_arquivo_vazio_ou_formato_errado(self):
        with self.assertRaises(L.ErroArquivo):
            L.ler_arquivo("l.csv", b"")
        with self.assertRaises(L.ErroArquivo):
            L.ler_arquivo("foto.jpg", b"123")


class Docx(unittest.TestCase):
    def test_paragrafos_e_tabela(self):
        dados = docx_com(["Turma 3B", "1. Maria Silva Souza 2027010 10/05/2012"],
                         tabela=[["2027011", "José Alves Lima"], ["2027012", "Lucia Ramos"]])
        regs, _ = L.ler_arquivo("3B.docx", dados)
        nomes = {r["matricula"]: r["nome"] for r in regs}
        self.assertEqual(nomes["2027010"], "Maria Silva Souza")
        self.assertEqual(nomes["2027011"], "José Alves Lima")
        self.assertEqual(nomes["2027012"], "Lucia Ramos")
        self.assertEqual(regs[0]["data_nascimento"], "10/05/2012")

    def test_arquivo_quebrado(self):
        with self.assertRaises(L.ErroArquivo):
            L.ler_arquivo("x.docx", b"nao sou zip")


class Pdf(unittest.TestCase):
    def test_pdf_com_texto(self):
        dados = pdf_com_texto(["Relacao de alunos 3B", "2027021 Carlos Eduardo Pereira", "2027022 Ana Paula Ribeiro"])
        regs, _ = L.ler_arquivo("3B.pdf", dados)
        matriculas = [r["matricula"] for r in regs]
        self.assertIn("2027021", matriculas)
        self.assertIn("2027022", matriculas)
        nome = next(r["nome"] for r in regs if r["matricula"] == "2027021")
        self.assertEqual(nome, "Carlos Eduardo Pereira")

    def test_pdf_sem_texto_explica(self):
        vazio = pdf_com_texto([])
        with self.assertRaises(L.ErroArquivo) as ctx:
            L.ler_arquivo("scan.pdf", vazio)
        self.assertIn("não tem texto", str(ctx.exception).lower())


if __name__ == "__main__":
    unittest.main()
