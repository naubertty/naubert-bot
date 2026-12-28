"""Configuracao do Professor Online, lida de variaveis de ambiente.

Modo padrao (producao): MODO_DEMO=0.
  - sem logins de demonstracao e sem dados ficticios;
  - nome da escola, municipio, ano letivo e o primeiro acesso vem do ambiente;
  - a primeira senha (ADMIN_SENHA) precisa ser trocada no primeiro login.

Modo demonstracao: MODO_DEMO=1 (apenas para testes e previa da Arena).
"""
import os
import re
import unicodedata


def _bool(nome, padrao):
    valor = os.environ.get(nome)
    if valor is None or valor.strip() == "":
        return padrao
    return valor.strip().lower() in ("1", "true", "sim", "yes", "on")


def slugify(texto):
    base = unicodedata.normalize("NFKD", texto or "").encode("ascii", "ignore").decode()
    base = re.sub(r"[^a-z0-9]+", "-", base.lower()).strip("-")
    return base or "escola"


MODO_DEMO = _bool("MODO_DEMO", False)

ANO_LETIVO = int(os.environ.get("ANO_LETIVO", "2027"))
ANO_INICIO = os.environ.get("ANO_INICIO", f"{ANO_LETIVO}-02-01")
ANO_FIM = os.environ.get("ANO_FIM", f"{ANO_LETIVO}-12-15")

if MODO_DEMO:
    _NOME_PADRAO = "ESCOLA PAROQUIAL PADRE PIO"
    _MUNICIPIO_PADRAO = "Lago Verde/MA"
    _SLUG_PADRAO = "escola-paroquial-padre-pio"
else:
    _NOME_PADRAO = "Escola Municipal"
    _MUNICIPIO_PADRAO = "Bacabal/MA"
    _SLUG_PADRAO = None

NOME_ESCOLA = os.environ.get("ESCOLA_NOME", _NOME_PADRAO)
ESCOLA_SLUG = os.environ.get("ESCOLA_SLUG") or _SLUG_PADRAO or slugify(NOME_ESCOLA)
MUNICIPIO = os.environ.get("MUNICIPIO", _MUNICIPIO_PADRAO)

# Primeiro acesso (coordenacao). Criado uma unica vez, com troca de senha obrigatoria.
ADMIN_CPF = re.sub(r"\D", "", os.environ.get("ADMIN_CPF", ""))
ADMIN_NOME = os.environ.get("ADMIN_NOME", "Coordenação")
ADMIN_SENHA = os.environ.get("ADMIN_SENHA", "")


def validar():
    """Confere a configuracao. Lanca ValueError em erro grave; devolve avisos."""
    avisos = []
    if MODO_DEMO:
        return ["MODO_DEMO=1: dados e logins de demonstracao estao ativos."]
    if ADMIN_CPF:
        if len(ADMIN_CPF) != 11:
            raise ValueError("ADMIN_CPF deve ter 11 digitos (so numeros).")
        if len(ADMIN_SENHA) < 8:
            raise ValueError("ADMIN_SENHA precisa ter pelo menos 8 caracteres.")
    else:
        avisos.append("ADMIN_CPF nao definido: nenhum acesso inicial sera criado.")
    if not os.environ.get("ESCOLA_NOME"):
        avisos.append("ESCOLA_NOME nao definido: usando 'Escola Municipal'.")
    return avisos

# Media minima para aprovacao (escala 0-10). Padrao 6,0; a escola pode usar 7,0 (MEDIA_MINIMA=7).
MEDIA_MINIMA = float(os.environ.get("MEDIA_MINIMA", "6.0").replace(",", "."))
