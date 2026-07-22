# Sistema Escolar — FastAPI + MySQL

Sistema de gestão escolar com cadastro de alunos, professores e disciplinas,
lançamento de notas (4 notas por aluno/disciplina), relatórios (diário de
disciplina e atestado de matrícula) e autenticação de usuários (login/logout
com senha em MD5).

## 📁 Estrutura do projeto

```
escola_api/
├── app/
│   ├── main.py              # Aplicação FastAPI (API + páginas web)
│   ├── database.py          # Conexão com o MySQL (SQLAlchemy)
│   ├── models.py            # Modelos ORM
│   ├── schemas.py           # Schemas Pydantic
│   ├── auth.py               # Autenticação (MD5 + sessão)
│   ├── routers/
│   │   ├── auth.py           # /login /logout (API e web)
│   │   ├── alunos.py         # /api/alunos
│   │   ├── professores.py    # /api/professores
│   │   ├── disciplinas.py    # /api/disciplinas
│   │   └── relatorios.py     # /api/relatorios/...
│   ├── templates/            # Páginas HTML (Jinja2 + Bootstrap)
│   └── static/
├── sql/
│   ├── schema.sql            # Criação do banco (DDL)
│   └── seed.sql               # Dados de exemplo (DML)
├── populate.py                 # Popula o banco via Python/SQLAlchemy
├── requirements.txt
├── .env.example
└── README.md
```

## 🗄️ a) Criar o banco de dados (MySQL)

```bash
mysql -u root -p < sql/schema.sql
```

Isso cria o banco `escola` com as tabelas:

- **alunos** (nome, rua, numero, bairro, cidade, estado, telefone)
- **professores** (nome, rua, numero, bairro, cidade, estado, telefone)
- **disciplinas** (nome, horario, professor_id) — N:1 com professor
- **matriculas** (aluno_id, disciplina_id, nota1..nota4) — resolve o N:N aluno↔disciplina
- **usuarios** (username, senha_md5) — login do sistema

## 🌱 b) Popular o banco de dados

Opção 1 — via SQL puro:
```bash
mysql -u root -p escola < sql/seed.sql
```

Opção 2 — via Python (cria as tabelas automaticamente se não existirem):
```bash
pip install -r requirements.txt
python populate.py
```

Usuário de teste criado: **admin** / senha **admin123**

## ⚙️ Configuração

```bash
cp .env.example .env
# edite o .env com o usuário/senha do seu MySQL
export $(cat .env | xargs)   # Linux/Mac
```

## 🚀 c) e d) Rodar a API + Sistema Web (FastAPI)

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Acesse:

- Sistema Web: http://localhost:8000  (faça login primeiro em `/login`)
- Documentação interativa da API (Swagger): http://localhost:8000/docs
- Documentação alternativa (Redoc): http://localhost:8000/redoc

### Páginas web disponíveis
| Rota | Descrição |
|---|---|
| `/login` | Tela de login |
| `/` | Página inicial |
| `/alunos` | 1. Lista de alunos cadastrados |
| `/professores` | 2. Lista de professores cadastrados |
| `/relatorios/disciplinas` | 3. Diário: disciplina, alunos matriculados e notas |
| `/relatorios/alunos` | 4. Atestado de matrícula: aluno, disciplinas, notas e resultado final |
| `/logout` | Encerra a sessão |

### Endpoints da API (JSON)
| Método | Rota | Descrição |
|---|---|---|
| POST | `/api/login` | Login (retorna sessão via cookie) |
| POST | `/api/logout` | Logout |
| GET | `/api/alunos` | Lista todos os alunos |
| GET | `/api/alunos/{id}` | Detalhe de um aluno |
| POST | `/api/alunos` | Cadastra aluno |
| GET | `/api/professores` | Lista todos os professores |
| POST | `/api/professores` | Cadastra professor |
| GET | `/api/disciplinas` | Lista disciplinas (com professor) |
| POST | `/api/disciplinas` | Cadastra disciplina |
| GET | `/api/relatorios/disciplinas` | Diário de **todas** as disciplinas |
| GET | `/api/relatorios/disciplinas/{id}` | Diário de **uma** disciplina |
| GET | `/api/relatorios/alunos/{id}` | Atestado de matrícula do aluno (notas + resultado final) |

Todas as rotas `/api/...` (exceto login) exigem estar autenticado (cookie de
sessão obtido no login). Teste pelo Swagger (`/docs`) fazendo primeiro o
`POST /api/login`.

## 🔐 e) Autenticação (login/logout com MD5)

- A senha é armazenada na tabela `usuarios.senha_md5` já como hash MD5
  (`MD5('admin123')` no SQL, ou `hashlib.md5(...)` no Python — veja
  `app/auth.py`, função `md5_hash`).
- No login, o sistema calcula o MD5 da senha digitada e compara com o
  hash salvo no banco.
- Após autenticar, os dados do usuário ficam guardados numa **sessão em
  cookie assinado** (Starlette `SessionMiddleware`), usada para proteger
  as rotas (`login_obrigatorio`, em `app/auth.py`).
- `GET /logout` (web) ou `POST /api/logout` (API) encerram a sessão.

> ⚠️ MD5 é usado aqui por ser o requisito do exercício. Em um sistema real
> de produção, o recomendado é usar bcrypt/argon2 (mais resistentes a
> ataques de força bruta e rainbow tables).

## 📤 f) Subir no GitHub

Este projeto já vem com um repositório git inicializado localmente. Para
publicar no GitHub:

```bash
# 1. Crie um repositório vazio no GitHub (ex: "sistema-escolar")
# 2. Na pasta do projeto:
git remote add origin https://github.com/SEU-USUARIO/sistema-escolar.git
git branch -M main
git push -u origin main
```

Se preferir começar do zero:
```bash
cd escola_api
git init
git add .
git commit -m "Sistema Escolar: FastAPI + MySQL + autenticação MD5"
git remote add origin https://github.com/SEU-USUARIO/sistema-escolar.git
git branch -M main
git push -u origin main
```

> O arquivo `.gitignore` já exclui `__pycache__`, `.env` e ambientes
> virtuais. **O `sql/schema.sql` e `sql/seed.sql` vão no repositório**
> normalmente — isso é o "banco de dados" versionado junto do código,
> como pedido no enunciado.

## 🧪 Regras de negócio implementadas

- Aluno pode cursar 1 ou várias disciplinas ↔ Disciplina tem 1 ou vários
  alunos → resolvido pela tabela `matriculas` (N:N).
- Professor ministra 1 ou várias disciplinas; disciplina tem apenas 1
  professor → FK `disciplinas.professor_id` (1:N).
- 4 notas por aluno/disciplina → colunas `nota1..nota4` em `matriculas`.
- Resultado final = média das 4 notas; **Aprovado** se média ≥ 6.0, senão
  **Reprovado** (regra em `models.Matricula.situacao`).
