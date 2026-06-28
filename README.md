# LangGraph Content Creator

Um agente de geração de redações com múltiplas etapas, construído com **LangGraph**, **OpenAI GPT** e **DuckDuckGo Search**, com interface web via **Gradio**.

## Como funciona

O agente executa um pipeline de 5 nós em loop até atingir o número máximo de revisões:

```
planner → research_plan → generate → reflect → research_critique → generate → ...
```

| Nó | O que faz |
|---|---|
| `planner` | Cria um plano estruturado para a redação |
| `research_plan` | Pesquisa na web conteúdo relevante para o plano |
| `generate` | Escreve o rascunho com base no plano e pesquisa |
| `reflect` | Critica o rascunho e sugere melhorias |
| `research_critique` | Pesquisa conteúdo adicional para endereçar a crítica |

O loop se encerra quando `revision_number > max_revisions`.

## Pré-requisitos

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (gerenciador de pacotes)
- Chave de API da OpenAI

## Instalação

```bash
git clone <repo-url>
cd langgraph-content-creator

# Instalar dependências com uv
uv sync
```

## Configuração

Crie um arquivo `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sua-chave-aqui
PYTHONPATH=.
```

## Uso

```bash
uv run app.py
```

Acesse a interface em `http://localhost:7860`.

Na interface, informe:
- **Tópico da Redação** — o assunto a ser desenvolvido
- **Número Máximo de Revisões** — quantos ciclos de revisão o agente deve realizar (0–3)

## Estrutura do projeto

```
.
├── app.py                          # Interface Gradio e ponto de entrada
├── graphs/
│   └── content_creator_graph.py   # Definição do grafo LangGraph
├── nodes/
│   └── main.py                    # Implementação dos nós e lógica de controle
├── agents/
│   ├── agent_states.py            # Estado do agente (AgentState, Queries)
│   └── models.py                  # Configuração do modelo OpenAI
├── prompts/
│   └── main.py                    # Prompts de sistema para cada nó
├── tools/
│   └── search_web.py              # Ferramenta de busca via DuckDuckGo
├── data/
│   └── sqlite.py                  # Checkpointer SQLite para persistência de estado
└── utils.py                       # Utilitários e carregamento de variáveis de ambiente
```

## Dependências principais

- [`langgraph`](https://github.com/langchain-ai/langgraph) — orquestração do grafo de agentes
- [`langchain-openai`](https://github.com/langchain-ai/langchain) — integração com OpenAI
- [`gradio`](https://www.gradio.app/) — interface web
- [`duckduckgo-search`](https://pypi.org/project/duckduckgo-search/) — pesquisa web sem API key
- [`langgraph-checkpoint-sqlite`](https://pypi.org/project/langgraph-checkpoint-sqlite/) — persistência de checkpoints