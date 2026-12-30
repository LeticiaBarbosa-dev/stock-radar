# Stock Radar

Sistema de monitoramento e análise de ações da Bolsa brasileira (B3) e do mercado americano.

> **Importante:** o Stock Radar **não realiza compras nem vendas automáticas**. Ele apenas analisa dados e apresenta informações para auxiliar a tomada de decisão. Nada aqui é recomendação de investimento.

## Objetivo

- Monitorar ações selecionadas.
- Analisar indicadores técnicos e fundamentalistas.
- Identificar possíveis oportunidades de investimento.
- Apresentar os resultados em um dashboard web.
- Enviar alertas pelo Telegram.

## Status atual

**Feito**

- Backend com FastAPI, configurações centralizadas e testes automatizados.
- Banco PostgreSQL no Supabase, com migrações versionadas (Alembic).
- API para cadastrar e listar as ações monitoradas.
- Frontend em React com a lista de ações e um formulário de cadastro.

**Próximos passos**

- Escolher a fonte de dados financeiros (cotações e indicadores).
- Cálculo de indicadores técnicos e fundamentalistas.
- Alertas pelo Telegram.
- Dashboard com gráficos.

## Tecnologias

| Camada | Tecnologia |
|---|---|
| Frontend | React + TypeScript + Vite |
| Backend | Python + FastAPI |
| Banco de dados | PostgreSQL (Supabase), SQLAlchemy e Alembic |
| Testes | pytest |
| Análise de dados (planejado) | Pandas e bibliotecas financeiras |
| Notificações (planejado) | Telegram Bot API |

## Estrutura do projeto

```
stock-radar/
├── backend/
│   ├── alembic/          migrações do banco
│   ├── app/
│   │   ├── api/          rotas da API
│   │   ├── core/         configurações
│   │   ├── db/           conexão com o banco
│   │   ├── models/       tabelas (SQLAlchemy)
│   │   ├── schemas/      formato dos dados da API (Pydantic)
│   │   └── main.py       criação da aplicação
│   ├── tests/            testes automatizados
│   ├── requirements.txt
│   └── requirements-dev.txt
├── frontend/             aplicação React
└── database/             reservada para a documentação do banco
```

## Como rodar

Os comandos abaixo são para **Windows (CMD)**. São necessários Python 3.13 e Node.js 20.19 ou superior (ou 22.12 ou superior).

### 1. Backend

```
cd backend
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements-dev.txt
```

> **Windows com bloqueio de aplicativos:** em alguns computadores, o Windows bloqueia os arquivos compilados do SQLAlchemy. Se aparecer `DLL load failed ... Uma política de Controle de Aplicativo bloqueou este arquivo`, instale-o sem as extensões compiladas:
>
> ```
> set DISABLE_SQLALCHEMY_CEXT=1
> python -m pip install --no-binary sqlalchemy --force-reinstall --no-deps --no-cache-dir sqlalchemy==2.1.10
> ```
>
> Use sempre `python -m pip` e `python -m uvicorn`, em vez de `pip` e `uvicorn`, porque os executáveis soltos também podem ser bloqueados.

Crie o arquivo de configuração a partir do modelo:

```
copy .env.example .env
```

Abra o `.env` e preencha o `DATABASE_URL` com a conexão do Supabase (use o **Session pooler**, na porta 5432, e troque o início `postgresql://` por `postgresql+psycopg://`). O `.env` nunca vai para o Git.

Crie as tabelas no banco e inicie a API:

```
python -m alembic upgrade head
python -m uvicorn app.main:app --reload
```

A API fica em http://127.0.0.1:8000, e a documentação interativa em http://127.0.0.1:8000/docs.

### 2. Frontend

Em **outro** CMD:

```
cd frontend
copy .env.example .env
npm install
npm run dev
```

A tela fica em http://localhost:5173. O backend precisa estar rodando.

### 3. Testes

```
cd backend
python -m pytest
```

Os testes usam um banco SQLite temporário e **não** acessam o Supabase.

Para conferir o TypeScript do frontend:

```
cd frontend
npm run build
```

## Rotas da API

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Mensagem de boas-vindas |
| GET | `/health` | Verifica se a API está no ar |
| GET | `/health/db` | Verifica a conexão com o banco |
| POST | `/stocks` | Cadastra uma ação (`ticker`, `name`, `market`: `B3` ou `US`) |
| GET | `/stocks` | Lista as ações cadastradas, em ordem de ticker |

## Migrações do banco

As mudanças na estrutura do banco são registradas com o Alembic (sempre dentro de `backend`):

```
python -m alembic revision --autogenerate -m "descricao da mudanca"
python -m alembic upgrade head
```

Revise o arquivo gerado em `backend/alembic/versions/` antes de aplicar.