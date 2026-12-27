# Professor Online — clone multi-escola (Diário de Classe)

Sistema em construção inspirado no Professor Online do EduGestão
(`lagoverde.edugestao.com/professor`), já nascido **multi-escola**: um backend
e um banco só, dados separados por `escola_id`. Duas escolas do mesmo
município trabalham **simultaneamente** no mesmo sistema, sem ver os dados
uma da outra.

> ⚠️ Importante: este projeto **não** é dono do `edugestao.com`. Conectar
> direto dentro do sistema oficial da SEMED só com API/acesso liberado por
> eles. Sem API oficial, a ponte é a **importação por CSV** (relação de
> alunos exportada do EduGestão), já implementada em "Importar do EduGestão".
> Se a SEMED um dia liberar uma API, basta plugar um conector no lugar do
> importador — o restante do sistema não muda.

## Como funciona a simultaneidade

```
pedro-martins-filho.seusite.com ─┐
                                 ├─► este servidor (app.py) ─► mesmo banco (SQLite)
escola-exemplo.seusite.com ──────┘        filtro por escola_id em toda consulta
```

1. Cada escola é uma linha na tabela `escolas`, com `slug` próprio.
2. A escola da sessão é resolvida **no servidor** (caminho `/e/<slug>/…`,
   subdomínio `<slug>.dominio…` ou seleção no login) e guardada na sessão.
3. Toda consulta SQL filtra por esse `escola_id` — o navegador não manda
   na escola, então um professor não acessa turma/aluno/comunicado da outra.
4. Usuário **gestor da rede** (`escola_id` nulo) escolhe a escola no login e
   enxerga qualquer uma da rede — útil para a secretaria municipal.

## Rodar (sem instalar nada — só Python 3.11+)

```bash
python3 app.py            # PORT=8000 por padrão; banco criado em data/app.db
```

Acesse **`/e/pedro-martins-filho/`** ou **`/e/escola-exemplo/`** (também dá
pra entrar por `/login` escolhendo a escola).

### Usuários de demonstração (trocar antes de produção!)

| Escola | CPF | Senha |
|---|---|---|
| U I Pedro Martins Filho | `11111111111` | `prof123` |
| Centro Educacional Exemplo | `22222222222` | `prof123` |
| Gestor da rede | `00000000000` | `admin123` |

## O que já funciona

- Login por CPF + senha (hash com PBKDF2), sessão com token + CSRF.
- Dashboard igual ao conceito do print (escola ativa, estatísticas,
  acesso rápido, minhas turmas) — números reais e **só da escola logada**.
- Turmas e alunos (detalhe por turma).
- Diário de classe: frequência + notas por aluno/data, salvos no banco.
- Comunicados: publicar e listar (isolado por escola).
- Avaliações, calendário, planejamento (listas a partir dos dados reais).
- **Importar alunos por CSV** (`nome;matricula;turma`) para a escola logada —
  turma nova é criada automaticamente; funciona como ponte com os dados
  exportados do EduGestão.
- Página "Escolas conectadas" mostrando as escolas da rede e seus totais.
- API JSON mínima: `GET /api/status` (público) e `GET /api/turmas`
  (autenticado, já filtrada pela escola da sessão) — base para um segundo
  site/front-end consumir o mesmo backend.

## Em produção (quando sair do demo)

- Subdomínio por escola apontando para este servidor (nginx/caddy), ou
  manter `/e/<slug>/`.
- Trocar SQLite por PostgreSQL se a rede crescer (o `db.py` é o único lugar
  com SQL — fácil de portar).
- Senhas reais de professores, HTTPS obrigatório (cookies já `HttpOnly`),
  e regras da LGPD para dados de alunos.
- Se a SEMED/EduGestão liberar API ou exportação oficial em outro formato,
  adaptar `importar_alunos_csv` em `db.py` para o formato deles.

## Estrutura

| Arquivo | Papel |
|---|---|
| `app.py` | Servidor HTTP, roteamento, sessão/CSRF, resolução da escola |
| `db.py` | Schema, seed das 2 escolas, consultas sempre com `escola_id`, importador CSV |
| `paginas.py` | HTML/CSS das telas |
