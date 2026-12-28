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
escola-paroquial-padre-pio.seusite.com ─┐
                                        ├─► este servidor (app.py) ─► mesmo banco (SQLite)
escola-exemplo.seusite.com ─────────────┘        filtro por escola_id em toda consulta
```

1. Cada escola é uma linha na tabela `escolas`, com `slug` próprio.
2. A escola da sessão é resolvida **no servidor** (caminho `/e/<slug>/…`,
   subdomínio `<slug>.dominio…` ou seleção no login) e guardada na sessão.
3. Toda consulta SQL filtra por esse `escola_id` — o navegador não manda
   na escola, então um professor não acessa turma/aluno/comunicado da outra.
4. Usuário **gestor da rede** (`escola_id` nulo) escolhe a escola no login e
   enxerga qualquer uma da rede — útil para a secretaria municipal.

## Implantação para o ano letivo de 2027 (escola real)

O padrão agora é **produção**: sem logins de demonstração e sem dados fictícios.
A demonstração só aparece com `MODO_DEMO=1`.

| Variável | Para que serve | Padrão |
|---|---|---|
| `MODO_DEMO` | `1` liga a demonstração (logins fictícios e dados de exemplo) | `0` |
| `ESCOLA_NOME` | Nome oficial da escola (tela de entrada, cabeçalho, relatórios) | `Escola Municipal` |
| `MUNICIPIO` | Município mostrado nas telas | `Bacabal/MA` |
| `ANO_LETIVO` | Ano letivo criado e ativado | `2027` |
| `ANO_INICIO` / `ANO_FIM` | Período das aulas, usado no calendário | `2027-02-01` / `2027-12-15` |
| `ADMIN_CPF` / `ADMIN_NOME` / `ADMIN_SENHA` | Primeiro acesso (coordenação), criado uma única vez | — |
| `NAUBERT_DB` | Caminho do banco SQLite (em produção, use um disco persistente) | `data/app.db` |

Passos:
1. Defina as variáveis (ver `.env.example`). `ADMIN_SENHA` precisa ter 8 caracteres ou mais.
2. Rode `python3 app.py`. Na primeira vez o sistema cria a escola, o ano letivo e o primeiro acesso.
3. Entre com o `ADMIN_CPF`. O sistema **obriga a troca da senha** antes de liberar as demais telas.
4. Em **Ano Letivo**, confira as datas e cadastre os usuários reais (**Usuários e acessos**). Contas novas também entram com senha provisória e precisam trocá-la.
5. Ao fim de cada bimestre, a coordenação **fecha o bimestre** em **Ano Letivo**. Os registros desse período ficam somente leitura até a reabertura, com registro na auditoria.

Segurança desta versão:
- Após 5 senhas erradas para o mesmo CPF (ou 30 para o mesmo IP) em 15 minutos, o login fica bloqueado por esse período.
  O contador fica na memória do servidor e zera ao reiniciar.
- Troca de senha em **Meu Perfil**: mínimo de 8 caracteres, com letras e números, diferente do CPF.

Testes: `python3 -m unittest discover -s tests -v`

> Pendências antes de uso oficial: confirmar as datas do calendário 2027 com a SEMED, a regra de aprovação
> e a forma de avaliação das etapas (a regra atual é nota 0–10, média 6,0), a LGPD (termo de uso e
> política de acesso a dados de alunos) e backup do banco.

## Rodar (sem instalar nada — só Python 3.11+)

```bash
python3 app.py            # PORT=8000 por padrão; banco criado em data/app.db
MODO_DEMO=1 python3 app.py   # demonstração com dados fictícios
```

Acesse **`/e/escola-paroquial-padre-pio/`** ou **`/e/escola-exemplo/`**
(também dá pra entrar por `/login` escolhendo a escola). A escola principal
da demonstração é a **Escola Paroquial Padre Pio**; a outra escola continua
no mesmo sistema para provar o isolamento simultâneo.

### Usuários de demonstração (somente com `MODO_DEMO=1`)

| Escola | Usuário **fictício** | CPF | Senha |
|---|---|---|---|
| Escola Paroquial Padre Pio | Maria José da Silva (professora) | `11111111111` | `prof123` |
| Escola Paroquial Padre Pio | Fernanda Costa (coordenadora — corrige planos) | `33333333333` | `coord123` |
| Centro Educacional Exemplo | Carlos Eduardo Pereira (professor) | `22222222222` | `prof123` |
| Centro Educacional Exemplo | Ricardo Almeida (coordenador) | `44444444444` | `coord123` |
| Gestor da rede | Ana Paula Ribeiro | `00000000000` | `admin123` |

A tela de login é fictícia (selo "ambiente fictício de demonstração") e tem
botões de acesso rápido: um clique entra com cada perfil demo. Alunos, notas,
faltas e planos gerados automaticamente também são fictícios.

## O que já funciona

- **Ano letivo configurável (2027 ativo)**: cada escola tem anos letivos
  próprios (início/fim editáveis em **Ano Letivo**, só coordenação/gestão).
  O ano ativo comanda turmas, planos, aulas, avaliações, importações e o
  calendário; anos anteriores ficam arquivados para consulta. A **virada
  de ano** clona turmas e alunos do ano anterior (promoção) sem copiar
  notas/faltas — na demonstração, 2026 está arquivado e **2027 já nasce
  ativo**, com planos de exemplo aguardando correção.
- **Usuários e acessos**: coordenação/gestão cadastram contas reais
  (nome, CPF, senha inicial e papel — professor/coordenador/gestor) em
  **Usuários e acessos**; professor não vê os menus de gestão.
- **Acompanhamento da coordenação**: na Área do Professor, cada turma
  mostra **aulas previstas × dadas** (planejamento × diário), percentual
  cumprido e status do diário (em dia / em digitação / sem registros).
- **Auditoria**: toda ação relevante (aula registrada, chamada, notas,
  plano salvo, parecer, importação, usuário criado, ano ativado) fica
  registrada com quem fez e quando, visível à coordenação/gestão.

- **Página pública inicial** (`/`) da Escola Paroquial Padre Pio com os
  módulos do sistema, e **login** (`/login`) em cartão simples com máscara
  de CPF e mostrar/ocultar senha.
- Login fictício por CPF + senha (hash com PBKDF2), sessão com token + CSRF,
  com botões de acesso rápido para os perfis demo.
- **Visual institucional em azul** (sem degradês chamativos, sem animação de
  "vitrine"): menu lateral com Dashboard, **Área do Professor**, Minhas
  Turmas, Diário de Classe, Planejamento, Avaliações, Calendário,
  Comunicados, Bate-Papo e Tutorial; topo com escola ativa, usuário e avatar.
- **Dashboard completo**: hero da **Escola Paroquial Padre Pio**, cards de
  turmas/alunos/aulas/avaliações, média geral e frequência geral, caixa
  "Conferir antes do relatório" (alunos <75% de frequência, sem notas, abaixo
  da média, planos em rascunho), desempenho por turma, alunos com mais faltas,
  próximos planos e avaliações, comunicados recentes e acesso rápido.
- Turmas e alunos (detalhe por turma, com link para o boletim do aluno).
- **Área do Professor**: tela-guia do preenchimento no fluxo dos diários
  oficiais — 1) plano BNCC enviado à coordenação, 2) aula registrada +
  chamada, 3) avaliação e notas, 4) conferência no boletim — com a situação
  de cada etapa por turma e a fila de planos pendentes/devolvidos.
- **Diário de classe / faltas**: primeiro o formulário **Nova Aula ·
  Conteúdo ministrado** (data, disciplina, quantidade de aulas, conteúdo e
  observações), depois a chamada do dia (todos presentes por padrão; o
  professor só marca falta/falta justificada — justificada continua
  contando nos 75%), nota rápida do dia, tabela **Registros Diários** das
  aulas da turma, faltas acumuladas e resumo dos mais faltosos.
- **Notas**: criar avaliação (turma, disciplina, tipo, bimestre, data) e lançar
  nota 0–10 por aluno, com média e pendentes calculados.
- **Boletim**: por aluno — média geral e por disciplina, faltas (e justificadas),
  % de frequência e situação; detalhe do aluno com todas as notas e faltas.
  Regra **fictícia** de demonstração, ajustável em `db.py`: média ≥ 6,0
  aprovado · 4,0–5,9 recuperação · frequência < 75% = risco por faltas.
- **Planos de aula (BNCC) + correção da coordenação**: plano completo por
  turma/disciplina (unidade temática, objeto de conhecimento, habilidade
  BNCC, objetivo, conteúdo, metodologia, recursos, atividade avaliativa,
  adaptações, referências) com status Rascunho/Pendente/Validado/Devolvido
  e filtros por turma/status. O professor salva como **Pendente** para
  enviar; enquanto Pendente/Validado ele **não edita nem exclui** o plano.
  A **coordenação** (login próprio por escola) abre a fila de pendentes,
  confere o plano e registra **parecer**: **Validado** aprova;
  **Devolvido** devolve com a orientação escrita e o plano volta a ficar
  editável para o professor ajustar. A devolutiva aparece no plano e na
  lista de planejamento.
- **Avaliações**: filtros por turma/disciplina/bimestre, agrupamento por
  bimestre, tabela de avaliações e resumo de notas por aluno.
- **Calendário Escolar do ano ativo** (2027 na demonstração): dias letivos
  **calculados** do período configurado (desconta feriados nacionais —
  fixos e móveis pela Páscoa — e o recesso de julho), meta LDB de 200
  dias, 4 períodos com dias contados, próximas avaliações, planos de aula
  próximos e as **aulas registradas no diário** da escola.
- Comunicados com busca, recebidos/enviados e publicação isolada por escola.
- Bate-Papo visual por escola (envio em tempo real numa próxima etapa) e
  Tutorial do Professor em 7 módulos/29 passos.
- **Importar alunos por CSV** (`nome;matricula;turma`) para a escola logada —
  turma nova é criada automaticamente; funciona como ponte com os dados
  exportados do EduGestão.
- Página "Escolas conectadas" mostrando as escolas da rede e seus totais.
- API JSON mínima: `GET /api/status` (público), `GET /api/turmas` e
  `GET /api/boletim?turma_id=N` (autenticados, já filtrados pela escola da
  sessão) — base para um segundo site/front-end consumir o mesmo backend.

## Publicar na internet (link público, abre em qualquer guia/celular)

O preview dentro da Arena só funciona dentro dela. Para ter um link
público permanente (ex.: `professor-online-padre-pio.onrender.com`):

1. Crie uma conta gratuita em [render.com](https://render.com) e conecte
   seu GitHub.
2. **New → Web Service** e escolha este repositório
   (`naubertty/naubert-bot`, branch `arena/48f93c2d-naubert-bot`) — ou
   **New → Blueprint** para usar o `render.yaml` que já está pronto.
3. Confirme: Build `pip install -r requirements.txt` · Start
   `python3 app.py` (o app lê a porta da variável `PORT` sozinho).
4. Clique em **Create Web Service**. Em 1–2 minutos o Render mostra o
   link público no topo da página — esse abre em qualquer navegador.

> No plano gratuito o serviço "dorme" após inatividade e demora ~30s
> para acordar no primeiro acesso. Os dados demo vivem num SQLite local
> do serviço; para uso real, ver a seção abaixo.

Alternativa sem publicar: rodar no seu computador — clone o repositório,
rode `python3 app.py` e abra `http://localhost:8000`.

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
| `paginas.py` | HTML/CSS das telas da área logada |
| `portal.py` | Página pública inicial (`/`) e tela de login (`/login`) |
| `tema.py` | Tema institucional: ícones SVG, menu recolhível e Tutorial em modal |
