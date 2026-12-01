# Triagem Inteligente de Demandas com IA

Sistema full-stack de triagem corporativa que recebe relatos de problemas em linguagem natural e utiliza Inteligência Artificial (Google Gemini) para classificar automaticamente o setor responsável, o nível de prioridade, gerar um resumo objetivo e sugerir a primeira ação prática.

![Preview da Interface](TriagemIA.png)

## Funcionalidades

- **Classificação Automática:** identifica o setor responsável (`TI`, `RH`, `Financeiro` ou `Outros`).
- **Definição de Prioridade:** classifica a urgência em `Alta`, `Média` ou `Baixa`, com destaque visual por cores na interface.
- **Saída Estruturada (Structured Output):** utiliza Pydantic e JSON Schema para garantir que a resposta da IA siga rigorosamente o contrato da API.
- **Documentação Interativa:** endpoints documentados automaticamente via Swagger UI (`/docs`).
- **Segurança de Credenciais:** proteção da chave de API via variáveis de ambiente (`.env`).

## Arquitetura do Fluxo

1. **Front-end (`index.html`):** envia o texto da demanda via `fetch` (`POST`) para a API local.
2. **Back-end (`main.py`):** valida a entrada com `Pydantic` e monta o prompt de triagem corporativa.
3. **IA (`Google GenAI SDK`):** processa o texto usando o modelo `gemini-3.8-flash` com resposta restrita ao schema `AnaliseOutput`.
4. **Resposta:** a API devolve o JSON validado (HTTP `200`) e o front-end renderiza o cartão com as tags de categoria e prioridade.

## Tecnologias Utilizadas

- **Back-end:** Python, FastAPI, Uvicorn, Pydantic, python-dotenv
- **Inteligência Artificial:** Google GenAI SDK (`gemini-3.8-flash`)
- **Front-end:** HTML5, CSS3, JavaScript (Fetch API)

## Como Executar Localmente

### 1. Clone o repositório
```bash
git clone [https://github.com/YedaGomes/triagem-ia.git](https://github.com/YedaGomes/triagem-ia.git)
cd triagem-ia