# nivela-ai

Sistema web com IA que gera atividades em diferentes níveis de aprendizagem para professores da educação básica.

## Links

| O que | Endereço |
|---|---|
| Sistema (site) | https://nivela-ai-nine.vercel.app |
| API, com a documentação interativa | https://nivela-ai.onrender.com/docs |
| Status da API | https://nivela-ai.onrender.com/ |
| Conexão com o banco de dados | https://nivela-ai.onrender.com/saude |
| Repositório | https://github.com/srodrigogomes/nivela-ai |

O site e a API estão em planos gratuitos. Quando ninguém usa, a API "dorme", e o primeiro acesso do dia pode levar até 1 minuto. Para testar o sistema, crie uma conta na tela inicial do site.

## O problema

Uma mesma turma tem aluno que já domina o conteúdo, aluno com defasagem e aluno com deficiência. Preparar atividade para todos esses perfis toma um tempo que o professor nem sempre tem.

## O que o sistema faz

O professor informa a disciplina, a série e o tema, escolhe o tipo de questão (alternativas, abertas ou mistas) e, se quiser, cola um material de apoio. A IA do Google (Gemini) escreve a mesma atividade em quatro versões: reforço, padrão, avançada e adaptada, cada uma com gabarito. O professor revisa, copia ou salva a atividade na própria conta. A IA faz só o rascunho, e quem decide o que usar é o professor.

Também tem login (cadastro e entrada com JWT), cada professor vendo só as suas atividades e uma Central de ajuda dentro do sistema.

## Como funciona

| Parte | Tecnologia | Onde fica |
|---|---|---|
| Frontend | Next.js e Tailwind CSS | Vercel |
| Backend | Python e FastAPI | Render |
| Banco de dados | SQLModel, com PostgreSQL (Neon) em produção e SQLite no computador | Neon |
| Autenticação | JWT | Backend |
| Inteligência artificial | Google Gemini, com modelo reserva | Serviço do Google |

## Estrutura do repositório

- `frontend/`: o site (Next.js)
- `backend/`: a API (FastAPI)
- `docs/`: documentos do projeto
  - [`backlog.md`](docs/backlog.md): o que o sistema precisa fazer
  - [`autenticacao.md`](docs/autenticacao.md): como funciona o login
  - [`modelo-de-dados.md`](docs/modelo-de-dados.md): as tabelas do banco
  - [`prompt-base.md`](docs/prompt-base.md): o prompt enviado à IA
  - [`descricao-sistema.md`](docs/descricao-sistema.md): descrição do sistema

## Como rodar no computador

Precisa de Git, Node.js 20 ou superior e Python 3.12.

```bash
git clone https://github.com/srodrigogomes/nivela-ai.git
cd nivela-ai
```

### Backend

No PowerShell (Windows):

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
copy .env.example .env
```

Abra o arquivo `.env` e preencha as variáveis (tabela abaixo). Para testar sem chave do Gemini, use `AI_PROVIDER=mock`. Depois:

```powershell
python -m uvicorn app.main:app --reload
```

A API fica em http://127.0.0.1:8000, e a documentação em http://127.0.0.1:8000/docs. Mais detalhes em [`backend/README.md`](backend/README.md).

### Frontend

```bash
cd frontend
npm install
npm run dev
```

O site abre em http://localhost:3000. Sem configurar nada, ele usa a API local (http://127.0.0.1:8000). Para usar outra, defina `NEXT_PUBLIC_API_URL`. Mais detalhes em [`frontend/README.md`](frontend/README.md).

## Variáveis de ambiente do backend

| Variável | Para que serve |
|---|---|
| `AI_PROVIDER` | `gemini` (padrão) ou `mock` (respostas de exemplo, sem chave) |
| `GEMINI_API_KEY` | Chave do Google AI Studio |
| `GEMINI_MODEL` | Modelo principal do Gemini |
| `GEMINI_FALLBACK_MODEL` | Modelo reserva, usado quando o principal está sobrecarregado |
| `JWT_SECRET` | Segredo que assina os tokens de login (obrigatório) |
| `DATABASE_URL` | Endereço do banco. Sem ela, usa um arquivo SQLite local. Em produção, a URL do PostgreSQL |
| `CORS_ORIGINS` | Sites autorizados a usar a API, separados por vírgula |
| `DEMO_EMAIL` e `DEMO_SENHA` | Usuário de demonstração (opcional) |

O arquivo `.env` não vai para o repositório. O modelo com os nomes das variáveis é o `.env.example`.

## Testes

```powershell
cd backend
python -m pip install -r requirements-dev.txt
python -m pytest
```

## Publicação

- Frontend na Vercel, com Root Directory `frontend` e a variável `NEXT_PUBLIC_API_URL`.
- Backend no Render, com Root Directory `backend`, Build Command `pip install -r requirements.txt` e Start Command `uvicorn app.main:app --host 0.0.0.0 --port $PORT`, mais as variáveis acima.
- Banco PostgreSQL na Neon, com a URL guardada em `DATABASE_URL`.
- A cada `git push` na branch `main`, a Vercel e o Render publicam sozinhos.

## Sprints

| Sprint | O que foi entregue |
|---|---|
| 1 | Frontend em Next.js, com dados de teste |
| 2 | API em FastAPI publicada, com a IA gerando as atividades |
| 3 | Site ligado à API, com cadastro, login e rotas protegidas |
| 4 | Banco de dados (SQLModel e PostgreSQL), Central de ajuda e documentação |

## Equipe

| Integrante | GitHub |
|---|---|
| Rodrigo Gomes da Silva | [srodrigogomes](https://github.com/srodrigogomes) |
| Gabriel Takeshi Abe | [gabe1405](https://github.com/gabe1405) |
| Plinio Vinicius Ryu Miyata Koiama | [plinchan](https://github.com/plinchan) |

Cliente: professor Ricardo. O projeto veio da ideia 10 da lista dele (dificuldade de produzir atividades para diferentes níveis de aprendizagem).
