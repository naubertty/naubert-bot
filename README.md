# Professor Online — Diário de Classe para escola pública

Sistema web de diário de classe, planejamento pedagógico (BNCC), avaliações, boletim e calendário escolar,
pensado para uma rede municipal: **várias escolas no mesmo sistema**, cada uma com seus dados isolados.

Feito em **Python 3.11+ puro** (sem dependências externas) e SQLite. Roda em qualquer servidor com Python.

## O que o sistema faz

- **Diário de classe:** registro de aulas (conteúdo ministrado), chamada diária com falta justificada e nota rápida.
- **Planejamento (BNCC):** plano de aula por turma e disciplina; envio para a coordenação, validação ou devolução com parecer.
- **Avaliações e notas:** criação de provas e trabalhos, lançamento de notas de 0 a 10, médias e resumo por turma.
- **Boletim:** médias por disciplina, faltas, frequência (75% mínimo) e situação do aluno.
- **Calendário escolar:** dias letivos, feriados nacionais, recesso, períodos e meta LDB de 200 dias.
- **Ano letivo:** cada escola tem anos configuráveis; a virada de ano promove turmas e alunos (sem copiar notas nem faltas).
- **Fechamento de bimestre:** a coordenação fecha o período; os registros dele ficam somente leitura até a reabertura.
- **Usuários e papéis:** professor, coordenador e gestor da rede. Cada conta tem CPF e senha próprios.
- **Auditoria:** quem fez o quê e quando (aulas, chamadas, notas, pareceres, senhas, bimestres, importações).
- **Comunicados** e **importação de alunos por CSV** (ponte com o sistema oficial da rede).

## Implantação em produção (escola real)

O padrão é **produção**: não há logins de demonstração nem dados fictícios.

### Configuração (variáveis de ambiente)

| Variável | Para que serve | Padrão |
|---|---|---|
| `ESCOLA_NOME` | Nome oficial da escola (tela de entrada, cabeçalho, relatórios) | `Escola Paroquial Padre Pio` |
| `ESCOLA_SLUG` | Identificador da escola na URL (`/e/<slug>/`). Pode ficar vazio: é derivado do nome | derivado do nome |
| `MUNICIPIO` | Município mostrado nas telas | `Lago Verde/MA` |
| `ANO_LETIVO` | Ano letivo criado e ativado | `2027` |
| `ANO_INICIO` / `ANO_FIM` | Período das aulas (base do calendário) | `2027-02-01` / `2027-12-15` |
| `ADMIN_CPF` | CPF do primeiro acesso (coordenação), criado uma única vez | — |
| `ADMIN_NOME` | Nome do primeiro acesso | `Coordenação` |
| `ADMIN_SENHA` | Senha provisória do primeiro acesso (mínimo 8 caracteres) | — |
| `NAUBERT_DB` | Caminho do banco SQLite | `data/app.db` |
| `PORT` | Porta do servidor | `8000` |
| `MODO_DEMO` | `1` liga a demonstração. **Nunca use em escola real** | `0` |

Modelo completo: `.env.example`.

### Primeiro uso

1. Defina as variáveis acima. Sem `ADMIN_CPF`, nenhum acesso é criado.
2. Rode `python3 app.py`. Na primeira vez o sistema cria a escola, o ano letivo e o primeiro acesso.
3. Entre com o `ADMIN_CPF` e a `ADMIN_SENHA`. O sistema **obriga a troca da senha** antes de liberar as demais telas.
4. **Depois do primeiro login, apague `ADMIN_SENHA` do ambiente.** Ela não é mais usada.
5. Em **Ano Letivo**, confira as datas do ano.
6. Em **Usuários e acessos**, cadastre os professores e demais coordenadores. Cada conta nova entra com senha provisória e troca no primeiro acesso.
7. Em **Minhas Turmas**, cadastre cada turma do ano (nome, série, turno e professor regente).
8. Abra a turma e cadastre os **alunos** (nome e matrícula, que é única na escola). Aluno com frequência ou notas não pode ser excluído: transfira-o de turma.
9. Ainda na turma, **vincule as disciplinas**: quem leciona Matemática, Língua Portuguesa etc. Um professor vê a turma se for regente ou se lecionar alguma disciplina dela.
10. Para volumes grandes, use **Importar do EduGestão** (CSV `nome;matricula;turma`).

Regras de correção: o professor edita ou exclui só as aulas que ele mesmo registrou; a coordenação edita qualquer uma; bimestre fechado bloqueia as duas ações.

### Segurança desta versão

- **Limite de tentativas de login:** após 5 senhas erradas para o mesmo CPF, ou 30 para o mesmo IP, em 15 minutos,
  o login fica bloqueado por esse período. O contador fica na memória e zera ao reiniciar o servidor.
- **Senhas:** armazenadas com PBKDF2-SHA256 (120 mil iterações) e sal aleatório. Mínimo de 8 caracteres, com letras e números,
  e diferente do CPF.
- **Sessão:** token aleatório em cookie `HttpOnly`. Com HTTPS usa `SameSite=None; Secure`; em HTTP local, `SameSite=Lax`.
- **Proteção contra CSRF** em todos os formulários da área logada e **isolamento por escola** nas consultas.

### Publicar na Hostinger (SaaS em VPS com Docker)

Recomendado: **VPS Hostinger com Ubuntu 22.04/24.04** e Docker. O sistema guarda os dados em um arquivo SQLite,
por isso precisa de disco persistente e de um processo sempre ligado, o que a hospedagem compartilhada não garante.

1. **Domínio:** aponte o registro `A` do domínio (ex.: `diario.suaescola.com.br`) para o IP da VPS.
2. **Docker:** no hPanel, use o *Docker Manager* da VPS (ou instale com `apt install docker.io docker-compose-v2`).
3. **Código:** envie o projeto para a VPS (`git clone` do repositório, ou upload do ZIP) em `/opt/professor-online`.
4. **Configuração:** copie `.env.example` para `.env` e preencha `ESCOLA_NOME`, `ADMIN_CPF`, `ADMIN_NOME`, `ADMIN_SENHA`, `ANO_LETIVO`.
5. **Domínio no Caddy:** exporte `DOMINIO=diario.suaescola.com.br` (ou edite `Caddyfile`).
6. **Subir:**
   ```bash
   cd /opt/professor-online
   docker compose up -d --build
   docker compose logs -f app   # confira "Professor Online em http://0.0.0.0:8000"
   ```
   O Caddy emite o certificado HTTPS automaticamente na primeira visita.
7. **Primeiro acesso:** entre com o `ADMIN_CPF`, troque a senha e **apague `ADMIN_SENHA` do `.env`** (`docker compose up -d` para aplicar).
8. **Backup diário** (cron na VPS):
   ```bash
   docker compose exec app python3 -c "import sqlite3,os;s=sqlite3.connect(os.environ['NAUBERT_DB']);d=sqlite3.connect('/tmp/b.db');s.backup(d);d.close()" && docker cp $(docker compose ps -q app):/tmp/b.db ./backups/app-$(date +%F).db
   ```
9. **Atualizar:** `git pull && docker compose up -d --build`. Os dados ficam no volume `dados` e não são perdidos.

Verificação de saúde: `https://seu-dominio/api/status`.

### Publicação alternativa (Render)

O arquivo `render.yaml` já traz o disco persistente (`/var/data`). **Sem disco, o banco é apagado a cada deploy.**
O disco exige plano pago. No painel, preencha `ESCOLA_NOME`, `ADMIN_CPF`, `ADMIN_NOME` e `ADMIN_SENHA`.
Verificação de saúde: `GET /api/status`.

### Backup

O banco é um único arquivo (`NAUBERT_DB`). Faça cópia diária com o servidor parado ou usando `sqlite3 app.db ".backup copia.db"`.

## Multi-escola

Cada escola é uma linha na tabela `escolas`, com `slug` próprio. A escola da sessão é resolvida no servidor
(caminho `/e/<slug>/…`, subdomínio ou escola do login) e toda consulta filtra por `escola_id`.
Um professor não acessa turma, aluno ou comunicado de outra escola. O gestor da rede (`escola_id` nulo)
escolhe a escola no login.

Com uma escola só, o sistema funciona igual. Para acrescentar outra escola depois, use o banco
(a interface de cadastro de escolas ainda não existe).

## Modo demonstração (somente testes)

Com `MODO_DEMO=1`, o sistema cria duas escolas fictícias, dados de exemplo e logins de demonstração na tela de entrada:

| Escola | Usuário fictício | CPF | Senha |
|---|---|---|---|
| Escola Paroquial Padre Pio | Maria José (professora) | `11111111111` | `prof123` |
| Escola Paroquial Padre Pio | Fernanda Costa (coordenadora) | `33333333333` | `coord123` |
| Centro Educacional Exemplo | Carlos Eduardo (professor) | `22222222222` | `prof123` |
| Centro Educacional Exemplo | Ricardo Almeida (coordenador) | `44444444444` | `coord123` |
| Gestora da rede | Ana Paula Ribeiro | `00000000000` | `admin123` |

```bash
MODO_DEMO=1 python3 app.py
```

## Testes

```bash
python3 -m unittest discover -s tests -v
```

Teste de ponta a ponta (`tests/test_fluxo.py`): sobe o servidor e percorre cadastro, aula, chamada, notas, plano, boletim e permissões.
Cobrem também: configuração, ausência de dados de demonstração em produção, troca de senha, fechamento de bimestre,
bloqueio por tentativas, primeiro acesso com troca obrigatória (servidor HTTP real) e não duplicação de escola ao mudar o nome.

## Estrutura

| Arquivo | Papel |
|---|---|
| `app.py` | Servidor HTTP, roteamento, sessão, CSRF, limite de tentativas, regras de bloqueio por bimestre |
| `db.py` | Schema, migração, inicialização (produção e demo), consultas sempre com `escola_id`, boletim, calendário de dados |
| `config.py` | Configuração por variáveis de ambiente e validação |
| `paginas.py` | Telas da área logada |
| `portal.py` | Página inicial pública e tela de entrada |
| `tema.py` | Ícones, estilos e interações (menu recolhível, tutorial em modal) |
| `tests/` | Testes automatizados |
| `render.yaml`, `Procfile` | Publicação |

## Antes do uso oficial (pendências)

- **Calendário 2027:** confirmar datas, feriados e recesso com a SEMED. O recesso de julho é uma regra fixa do código.
- **Avaliação:** a regra atual é nota de 0 a 10 com média 6,0 (referência, ajustável em `db.py`).
  Se a escola atende Anos Iniciais, a avaliação deve ser por parecer ou conceito. Isso ainda não existe.
- **LGPD:** termo de uso, política de acesso a dados de alunos e registro de quem acessa.
- **Banco:** SQLite atende uma escola ou poucas. Para a rede inteira, o próximo passo é PostgreSQL.
- **Censo escolar, planos anuais e bate-papo em tempo real:** não implementados nesta versão.

## Backup e dados

- **Cópia completa:** em *Dados e backup* (somente coordenação/gestão), baixe o arquivo `.db`. Ele contém todas as escolas do banco, CPF e dados de alunos: guarde em local seguro.
- **Cópia automática:** ao iniciar, o servidor grava uma cópia por dia em `data/backups/` (ou no disco persistente, em `NAUBERT_DB`). São mantidas as últimas 30.
- **Planilhas:** alunos, turmas e equipe em CSV (separador `;`, UTF-8 com BOM, abre com acentos no Excel).
- **Restaurar:** pare o servidor, guarde o arquivo atual e copie a cópia escolhida por cima de `app.db`. Não há restauração pela tela, para evitar sobrescrever dados por engano.
