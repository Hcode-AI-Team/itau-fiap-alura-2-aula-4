# 🏦 Auditor de Contratos - Documentação Técnica

Documentação técnica da **versão profissional** do Auditor de Contratos — um sistema de auditoria de contratos bancários usando RAG (Retrieval-Augmented Generation), ChromaDB, Hybrid Search (BM25 + embeddings + RRF) e Agente ReAct do LangChain.

**Bootcamp Itaú FIAP 2026 - Aula 2**

> 📌 Para a visão geral do projeto (raiz), veja [../README.md](../README.md).
> 📌 Para o índice completo da documentação, veja [INDICE.md](INDICE.md).
> 📌 Para a versão didática simples (arquivo único), veja [../v1/README.md](../v1/README.md).

---

## 🎯 Funcionalidades

- ✅ **Ingestão automática** de contratos (PDF ou TXT)
- ✅ **Chunking inteligente** com `RecursiveCharacterTextSplitter`
- ✅ **Embeddings vetoriais** com OpenAI `text-embedding-3-small`
- ✅ **Busca semântica** no ChromaDB
- ✅ **Hybrid Search** (BM25 + embeddings + Reciprocal Rank Fusion)
- ✅ **Agente ReAct** com raciocínio passo a passo
- ✅ **Output estruturado** validado com Pydantic
- ✅ **Extração de 7 metadados** de risco e compliance
- ✅ **Testes unitários** com pytest
- ✅ **Deploy via Docker** (Dockerfile + docker-compose)

## 🏗️ Arquitetura

A versão profissional segue uma **arquitetura modular** com separação clara de responsabilidades:

```
PDF/TXT → DocumentLoader → RecursiveTextSplitter → OpenAIEmbeddings
                                                         ↓
                                                   ChromaDBAdapter
                                                         ↓
User Query → AuditorAgent (ReAct) → Tools → HybridSearchAdapter
                      ↓                         (BM25 + Dense + RRF)
                 JSON Output
             (ContractMetadata)
```

Para detalhes completos das camadas (`adapters/`, `core/`, `domain/`, `common/`, `prompts/`), veja **[ARQUITETURA.md](ARQUITETURA.md)**.

## 📋 Pré-requisitos

- **Python 3.9+**
- **Chave API da OpenAI** ([obtenha aqui](https://platform.openai.com/api-keys))
- ~100MB de espaço em disco para o ChromaDB
- (Opcional) Docker + Docker Compose para deploy conteinerizado

## 🚀 Instalação

> Guia detalhado: **[INSTALACAO.md](INSTALACAO.md)**
> Setup rápido: **[QUICKSTART.md](QUICKSTART.md)**

### 1. Navegue até a raiz do projeto

```bash
cd aula2
```

### 2. Crie um ambiente virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure a API Key da OpenAI

Crie um arquivo `.env` na **raiz do projeto**:

```bash
OPENAI_API_KEY=sk-sua-chave-aqui
```

## 💻 Uso

> Guia detalhado: **[COMO_USAR.md](COMO_USAR.md)**

### Execução principal (versão profissional)

```bash
python main.py
```

O sistema irá:
1. Carregar o contrato configurado (PDF ou TXT)
2. Dividir em chunks e gerar embeddings
3. Indexar no ChromaDB
4. Criar o agente ReAct com as tools configuradas
5. Analisar o contrato e extrair metadados
6. Exibir resultado em JSON validado por Pydantic

### Demo de Hybrid Search

```bash
python exemplo_hybrid_search.py
```

Demonstra o algoritmo BM25 isolado e o `HybridSearchAdapter` completo (com RRF).

### Exemplo de Output

```json
{
  "garantia_tipo": "Alienação Fiduciária",
  "garantia_objeto": "Imóvel Matrícula 12345 do 2º CRI São Paulo",
  "taxa_juros": 1.0,
  "prazo_meses": 36,
  "valor_principal": 1500000.0,
  "risco_legal": "Baixo",
  "compliance_check": true
}
```

## 📦 Estrutura do Projeto (raiz)

```
aula2/
├── adapters/                  # Integrações externas
│   ├── openai_adapter.py      # LLM + Embeddings
│   ├── chromadb_adapter.py    # Vector Store
│   ├── document_loader.py     # PDFs / TXT
│   └── hybrid_search.py       # BM25 + Dense + RRF
├── common/                    # Código compartilhado
│   ├── exceptions.py
│   └── types.py
├── core/                      # Lógica principal
│   ├── agent.py               # AuditorAgent (ReAct)
│   └── config.py
├── domain/                    # Modelos de domínio
│   ├── contract_schema.py     # ContractMetadata (Pydantic)
│   └── tools.py               # search_contract, extract_clause
├── prompts/                   # Templates de prompts
│   └── system_prompt.txt
├── tests/                     # Testes unitários
├── docs/                      # Documentação (esta pasta)
├── v1/                        # Versão didática simples
├── tutorial/                  # Tutorial passo a passo (em construção)
├── main.py                    # Ponto de entrada
├── exemplo_hybrid_search.py   # Demo Hybrid Search
├── rag_II.html                # Material didático: RAG & Agentes
├── hybrid_search.html         # Material didático: Hybrid Search
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── pytest.ini
```

## 🛠️ Componentes Principais

Detalhes completos em **[IMPLEMENTACAO_COMPLETA.md](IMPLEMENTACAO_COMPLETA.md)** e **[API.md](API.md)**.

### 1. Schema Pydantic — `domain/contract_schema.py`

Define a estrutura dos metadados extraídos:
- `garantia_tipo`: Tipo de garantia
- `garantia_objeto`: Objeto dado em garantia
- `taxa_juros`: Taxa mensal (%)
- `prazo_meses`: Prazo em meses
- `valor_principal`: Valor em reais
- `risco_legal`: "Baixo", "Médio" ou "Alto"
- `compliance_check`: Booleano

### 2. Document Loader — `adapters/document_loader.py`

- Carrega PDF ou TXT
- Divide em chunks com `RecursiveCharacterTextSplitter`
- Configuração centralizada em `core/config.py`

### 3. ChromaDB Adapter — `adapters/chromadb_adapter.py`

- Cliente para o vector store
- Gera embeddings com OpenAI
- Indexa e consulta coleções

### 4. Hybrid Search Adapter — `adapters/hybrid_search.py`

Combina dois paradigmas de busca:
- **BM25** (keyword, léxica) — ótimo para termos exatos (ex.: "CLÁUSULA QUARTA")
- **Dense** (embeddings, semântica) — ótimo para sinônimos e intenção
- **Reciprocal Rank Fusion (RRF)** para combinar os rankings

Veja a [masterclass interativa](../hybrid_search.html) para o algoritmo passo a passo.

### 5. Tools — `domain/tools.py`

**`search_contract`**: Busca (híbrida) por palavras-chave
```python
query = "garantias"
# Retorna top-k chunks mais relevantes
```

**`extract_clause`**: Extrai cláusula por número
```python
clause_number = "4"
# Retorna texto da CLÁUSULA QUARTA
```

### 6. Agente ReAct — `core/agent.py`

Segue o padrão **Reasoning + Acting**:
```
Thought: Preciso buscar informações sobre garantias
Action: search_contract
Action Input: "garantias"
Observation: [resultado da busca]
...
Thought: Agora tenho informação suficiente
Final Answer: {...json...}
```

## 🧪 Testes

```bash
# Rodar todos os testes
pytest tests/

# Com cobertura
pytest tests/ --cov=.

# Teste específico
pytest tests/test_config.py
```

## 🐳 Docker

```bash
# Build + run
docker compose up --build

# Apenas build
docker build -t auditor-contratos .
```

## 🧪 Exercícios Avançados

O material didático (HTMLs na raiz) contém exercícios extras:

### 🟢 Básico
- Setup do ambiente
- Ingestão de documento
- Testar diferentes `chunk_sizes` (256, 512, 1024)

### 🔵 Intermediário
- Criar tool customizada de cálculo financeiro
- Validação avançada com Pydantic
- Adicionar campos extras ao schema

### 🟠 Avançado
- **Hybrid Search**: ✅ já implementado em `adapters/hybrid_search.py`
- **Memory**: `ConversationBufferMemory` para múltiplas perguntas
- **Multi-Document RAG**: Indexar vários contratos

### 🔴 Expert
- **Plan-and-Execute Agent**: Substituir ReAct por planejamento complexo
- Comparar custos e latência entre abordagens

## 🐛 Troubleshooting

### Erro: "OPENAI_API_KEY não encontrada"
Certifique-se de criar o arquivo `.env` na raiz com a chave válida.

### Erro: "No module named 'langchain'"
Ative o ambiente virtual e rode `pip install -r requirements.txt`.

### ChromaDB retorna poucos resultados
Ajuste o parâmetro `k` em `search_kwargs={"k": 3}` (ver `core/config.py`).

### Agente entra em loop infinito
- Reduza `max_iterations` no `AgentExecutor`
- Melhore as descrições das tools
- Use modelo mais avançado (GPT-4)

### ChromaDB locked
```bash
rm -rf chroma_db
python main.py
```

Mais detalhes em **[REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)**.

## 📚 Recursos Adicionais

### Material didático do projeto
- **[../rag_II.html](../rag_II.html)** - Aula 2: RAG & Agentes Inteligentes
- **[../hybrid_search.html](../hybrid_search.html)** - Masterclass: Hybrid Search (BM25 + RRF)

### Links externos
- [LangChain Docs](https://python.langchain.com/docs/get_started/introduction)
- [ChromaDB Docs](https://docs.trychroma.com/)
- [ReAct Paper](https://arxiv.org/abs/2210.03629)
- [OpenAI Embeddings](https://platform.openai.com/docs/guides/embeddings)
- [BM25 (Wikipedia)](https://en.wikipedia.org/wiki/Okapi_BM25)
- [Reciprocal Rank Fusion](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf)

## 📝 Licença

Este projeto é material didático do Bootcamp Itaú FIAP 2026.

## 👥 Autores

Material desenvolvido para o Bootcamp de IA - Itaú & FIAP

---

**💡 Dica**: Abra os arquivos `rag_II.html` e `hybrid_search.html` no navegador (a partir da raiz) para ver todo o material teórico interativo sobre RAG, chunking, embeddings, vector databases, agentes ReAct e Hybrid Search!
