"""Calendario escolar: feriados, recesso, periodos e regra de dia letivo.

Modulo sem banco: recebe datas e a lista de eventos cadastrados pela escola.
Compartilhado pela pagina do calendario e pelo Diario de Classe (meta de aulas).
"""
import calendar as _cal
from datetime import date, timedelta

# (tipo, cor, dia letivo por padrao)
TIPOS = [
    ("Dia Letivo", "#16a34a", True),
    ("Feriado", "#dc2626", False),
    ("Recesso", "#facc15", False),
    ("Férias Docente", "#0ea5e9", False),
    ("Sábado Letivo", "#1d4ed8", True),
    ("Avaliação", "#be185d", True),
    ("Recuperação", "#f97316", True),
    ("Reunião", "#7c3aed", False),
    ("Conselho de Classe", "#475569", False),
    ("Planejamento", "#8ea7e8", False),
    ("Formação", "#92400e", False),
    ("Evento Escolar", "#ec4899", False),
    ("Início de Bimestre", "#7dd3fc", True),
    ("Fim de Bimestre", "#5eead4", True),
    ("Início das Aulas", "#4ade80", True),
    ("Fim das Aulas", "#86efac", True),
]
COR = {n: c for n, c, _ in TIPOS}
LETIVO_PADRAO = {n: l for n, _, l in TIPOS}
# prioridade para colorir o dia quando ha mais de um evento
PRIORIDADE = [n for n, _, _ in TIPOS]

FERIADOS_NACIONAIS = [
    (1, 1, "Confraternização Universal"), (4, 21, "Tiradentes"), (5, 1, "Dia do Trabalho"),
    (9, 7, "Independência do Brasil"), (10, 12, "Nossa Senhora Aparecida"), (11, 2, "Finados"),
    (11, 15, "Proclamação da República"), (11, 20, "Dia da Consciência Negra"), (12, 25, "Natal"),
]


def pascoa(ano):
    """Domingo de Pascoa (algoritmo de Meeus/Jones/Butcher)."""
    a = ano % 19
    b, c = divmod(ano, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes, dia = divmod(h + l - 7 * m + 114, 31)
    return date(ano, mes, dia + 1)


def periodos(inicio, fim):
    """Divide o ano letivo em 4 periodos de tamanho parecido: lista de (ini, fim)."""
    span = (fim - inicio).days
    cortes = [inicio + timedelta(days=round(span * i / 4)) for i in range(5)]
    out = []
    for i in range(4):
        pi = cortes[i]
        pf = cortes[i + 1] - timedelta(days=1) if i < 3 else fim
        out.append((pi, pf))
    return out


def _evento(tipo, ini, fim=None, titulo=None, letivo=None, origem="padrao", id_=None):
    return {"id": id_, "tipo": tipo, "titulo": titulo or tipo, "ini": ini, "fim": fim or ini,
            "letivo": LETIVO_PADRAO[tipo] if letivo is None else bool(letivo), "origem": origem}


def eventos_padrao(ano, inicio, fim, municipio=""):
    """Eventos gerados automaticamente: feriados nacionais, estaduais e municipais, moveis, ferias, recesso e periodos."""
    p = pascoa(ano)
    ev = []
    for m, d, nome in FERIADOS_NACIONAIS:
        ev.append(_evento("Feriado", date(ano, m, d), titulo=nome))
    ev.append(_evento("Feriado", p - timedelta(days=48), p - timedelta(days=47), "Carnaval"))
    ev.append(_evento("Feriado", p - timedelta(days=46), titulo="Quarta-feira de Cinzas"))
    ev.append(_evento("Feriado", p - timedelta(days=2), titulo="Sexta-feira Santa"))
    ev.append(_evento("Feriado", p + timedelta(days=60), titulo="Corpus Christi"))
    uf = municipio.rsplit("/", 1)[-1].strip().upper() if "/" in municipio else ""
    if uf == "MA":
        ev.append(_evento("Feriado", date(ano, 7, 28), titulo="Adesão do Maranhão à Independência"))
    if "bacabal" in municipio.lower():
        ev.append(_evento("Feriado", date(ano, 4, 17), titulo="Aniversário de Bacabal"))
        ev.append(_evento("Feriado", date(ano, 11, 1), titulo="Feriado Municipal de Bacabal"))
    ev.append(_evento("Evento Escolar", date(ano, 10, 15), titulo="Dia do Professor", letivo=False))
    ev.append(_evento("Evento Escolar", date(ano, 10, 28), titulo="Dia do Servidor Público", letivo=False))
    ev.append(_evento("Férias Docente", date(ano, 1, 1), date(ano, 1, 31), "Férias docente"))
    ev.append(_evento("Recesso", date(ano, 7, 13), date(ano, 7, 31), "Recesso escolar"))
    ev.append(_evento("Início das Aulas", inicio, titulo="Início das aulas"))
    ev.append(_evento("Fim das Aulas", fim, titulo="Fim das aulas"))
    for i, (a, b) in enumerate(periodos(inicio, fim), 1):
        ev.append(_evento("Início de Bimestre", a, titulo=f"Início do {i}º período letivo"))
        ev.append(_evento("Fim de Bimestre", b, titulo=f"Encerramento do {i}º período letivo"))
    return ev


def mapa_dias(eventos):
    """Dicionario data -> lista de eventos que cobrem o dia."""
    mapa = {}
    for ev in eventos:
        d = ev["ini"]
        while d <= ev["fim"]:
            mapa.setdefault(d, []).append(ev)
            d += timedelta(days=1)
    return mapa


def e_letivo(d, dias, inicio, fim):
    """Dia letivo: dentro do ano, sem evento que nao seja letivo, e (dia util ou evento letivo)."""
    if d < inicio or d > fim:
        return False
    evs = dias.get(d, [])
    if any(not ev["letivo"] for ev in evs):
        return False
    return d.weekday() < 5 or any(ev["letivo"] for ev in evs)


def resumo(ano, inicio, fim, eventos):
    """Dados prontos para o calendario: letivos por mes e total, periodos, feriados, mapa de dias."""
    dias = mapa_dias(eventos)
    letivos_mes = {m: 0 for m in range(1, 13)}
    total = 0
    d = inicio
    while d <= fim:
        if e_letivo(d, dias, inicio, fim):
            total += 1
            letivos_mes[d.month] += 1
        d += timedelta(days=1)
    per = []
    for pi, pf in periodos(inicio, fim):
        n, x = 0, pi
        while x <= pf:
            n += 1 if e_letivo(x, dias, inicio, fim) else 0
            x += timedelta(days=1)
        per.append((pi, pf, n))
    feriados = sum(1 for dd, evs in dias.items() if inicio <= dd <= fim and any(e["tipo"] == "Feriado" for e in evs))
    return {"ano": ano, "inicio": inicio, "fim": fim, "eventos": eventos, "dias": dias,
            "letivos_mes": letivos_mes, "total": total, "periodos": per, "feriados": feriados,
            "eh_letivo": lambda x: e_letivo(x, dias, inicio, fim)}


def datas_do_ano(ano_cfg, ano_padrao, inicio_padrao, fim_padrao):
    """Inicio e fim do ano letivo a partir do cadastro (ou padrao)."""
    if ano_cfg:
        try:
            return date.fromisoformat(ano_cfg["inicio"]), date.fromisoformat(ano_cfg["fim"])
        except Exception:
            pass
    return inicio_padrao, fim_padrao


def cor_do_dia(evs):
    """Cor do dia: o evento de maior prioridade (ou None)."""
    if not evs:
        return None
    melhor = min(evs, key=lambda e: PRIORIDADE.index(e["tipo"]) if e["tipo"] in PRIORIDADE else 99)
    return COR.get(melhor["tipo"])


def dias_do_mes(ano, mes):
    return _cal.Calendar(firstweekday=6).monthdayscalendar(ano, mes)
