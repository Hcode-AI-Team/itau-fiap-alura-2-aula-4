# 📑 Índice da Documentação - Auditor de Contratos

Guia de navegação da pasta `docs/` do projeto **Auditor de Contratos (versão profissional)**.

> 📌 Para o índice da **v1 didática** (arquivo único), veja [v1/INDICE.md](../v1/INDICE.md).

---

## 🚀 Por Onde Começar?

### 1️⃣ Primeira Vez Aqui?
👉 Leia: **[../README.md](../README.md)** - Visão geral do projeto (raiz)

### 2️⃣ Quer Começar Rápido?
👉 Siga: **[QUICKSTART.md](QUICKSTART.md)** - Setup em 5 minutos

### 3️⃣ Problemas na Instalação?
👉 Consulte: **[INSTALACAO.md](INSTALACAO.md)** - Guia detalhado + troubleshooting

### 4️⃣ Quer Entender a Arquitetura?
👉 Estude: **[ARQUITETURA.md](ARQUITETURA.md)** - Arquitetura modular (adapters/core/domain)

### 5️⃣ Precisa de Referência?
👉 Use: **[REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)** - Comandos e conceitos

### 6️⃣ Quer Ver o Projeto Completo?
👉 Veja: **[PROJETO_COMPLETO.md](PROJETO_COMPLETO.md)** - Status e visão geral

---

## 📚 Documentação (pasta docs/)

| Arquivo | Quando Usar | Tempo de Leitura |
|---------|-------------|------------------|
| [README.md](README.md) | Documentação técnica da versão profissional | 10 min |
| [QUICKSTART.md](QUICKSTART.md) | Começar rapidamente | 5 min |
| [INSTALACAO.md](INSTALACAO.md) | Instalar e configurar | 15 min |
| [COMO_USAR.md](COMO_USAR.md) | Guia de uso do sistema | 10 min |
| [ARQUITETURA.md](ARQUITETURA.md) | Entender a arquitetura modular | 15 min |
| [IMPLEMENTACAO_COMPLETA.md](IMPLEMENTACAO_COMPLETA.md) | Detalhes da implementação | 20 min |
| [API.md](API.md) | Referência da API interna | 10 min |
| [REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md) | Consultar comandos | 5 min |
| [PROJETO_COMPLETO.md](PROJETO_COMPLETO.md) | Ver status e visão geral | 8 min |
| [INDICE.md](INDICE.md) | Navegar pelos arquivos (este arquivo) | 2 min |

---

## 🐍 Código Python (versão profissional)

A raiz do projeto segue uma **arquitetura modular**. Veja [ARQUITETURA.md](ARQUITETURA.md) para detalhes.

### Ponto de entrada
- **[../main.py](../main.py)** - Executa o agente auditor

### Adapters (integrações externas)
- **[../adapters/openai_adapter.py](../adapters/openai_adapter.py)** - Cliente LLM e Embeddings
- **[../adapters/chromadb_adapter.py](../adapters/chromadb_adapter.py)** - Cliente Vector Store
- **[../adapters/document_loader.py](../adapters/document_loader.py)** - Carregamento de PDFs/TXT
- **[../adapters/hybrid_search.py](../adapters/hybrid_search.py)** - BM25 + embeddings (RRF)

### Core (lógica principal)
- **[../core/agent.py](../core/agent.py)** - `AuditorAgent` (ReAct)
- **[../core/config.py](../core/config.py)** - Sistema de configuração

### Domain (modelos de domínio)
- **[../domain/contract_schema.py](../domain/contract_schema.py)** - `ContractMetadata` (Pydantic)
- **[../domain/tools.py](../domain/tools.py)** - `search_contract`, `extract_clause`

### Common (compartilhado)
- **[../common/exceptions.py](../common/exceptions.py)** - Exceções customizadas
- **[../common/types.py](../common/types.py)** - Tipos compartilhados

### Prompts
- **[../prompts/system_prompt.txt](../prompts/system_prompt.txt)** - Prompt do agente ReAct

### Scripts complementares
- **[../exemplo_hybrid_search.py](../exemplo_hybrid_search.py)** - Demo de BM25 + Hybrid Search

### Testes
- **[../tests/](../tests/)** - Testes unitários (rodar com `pytest tests/`)

---

## ⚙️ Configuração

| Arquivo | Descrição |
|---------|-----------|
| [../requirements.txt](../requirements.txt) | Dependências do projeto |
| `../.env` | Variáveis de ambiente (criar manualmente) |
| [../.gitignore](../.gitignore) | Arquivos ignorados pelo Git |
| [../pytest.ini](../pytest.ini) | Configuração do pytest |
| [../Dockerfile](../Dockerfile) | Imagem Docker do projeto |
| [../docker-compose.yml](../docker-compose.yml) | Orquestração com Docker Compose |

---

## 📄 Dados

| Arquivo | Descrição |
|---------|-----------|
| [../contrato_teste_complexo.txt](../contrato_teste_complexo.txt) | Contrato de exemplo para testes |
| `../chroma_db/` | Banco vetorial principal (gerado automaticamente) |
| `../chroma_demo/` | Banco vetorial do demo de Hybrid Search (gerado) |

---

## 📖 Material Didático (HTML)

Páginas interativas na raiz do projeto:

| Arquivo | Descrição |
|---------|-----------|
| [../rag_II.html](../rag_II.html) | Aula 2: RAG & Agentes Inteligentes |
| [../hybrid_search.html](../hybrid_search.html) | Masterclass: Hybrid Search (BM25 + RRF) |

💡 **Dica**: Abra os HTMLs no navegador para ver todo o conteúdo teórico interativo!

---

## 🧭 Outras versões e documentos

| Arquivo | Descrição |
|---------|-----------|
| [../v1/README.md](../v1/README.md) | Versão didática simples (v1) |
| [../v1/INDICE.md](../v1/INDICE.md) | Índice da v1 |
| [../tutorial/README.md](../tutorial/README.md) | Tutorial passo a passo (em construção) |

---

## 🎯 Fluxo de Uso Recomendado

### Para Iniciantes

```
1. Leia ../README.md (raiz, visão geral)
   ↓
2. Siga INSTALACAO.md (setup completo)
   ↓
3. Rode a v1 primeiro: python ../v1/auditor_contratos.py
   ↓
4. Estude ../rag_II.html (teoria)
   ↓
5. Migre para a versão profissional: python ../main.py
```

### Para Desenvolvedores

```
1. Leia QUICKSTART.md (setup rápido)
   ↓
2. Execute: python ../main.py
   ↓
3. Leia ARQUITETURA.md (como o código está organizado)
   ↓
4. Explore: adapters/, core/, domain/
   ↓
5. Customize: Adicione tools, modifique schema
   ↓
6. Rode testes: pytest ../tests/
   ↓
7. Consulte REFERENCIA_RAPIDA.md e API.md
```

### Para Troubleshooting

```
1. Consulte: INSTALACAO.md (seção Problemas Comuns)
   ↓
2. Veja: REFERENCIA_RAPIDA.md (seção Troubleshooting)
   ↓
3. Limpe: rm -rf ../chroma_db && python ../main.py
```

---

## 🔍 Busca Rápida

### Quero saber sobre...

**Instalação**
- Passo a passo: [INSTALACAO.md](INSTALACAO.md)
- Rápido: [QUICKSTART.md](QUICKSTART.md)

**Arquitetura**
- Estrutura modular: [ARQUITETURA.md](ARQUITETURA.md)
- Implementação: [IMPLEMENTACAO_COMPLETA.md](IMPLEMENTACAO_COMPLETA.md)
- API interna: [API.md](API.md)

**Conceitos**
- RAG: [../rag_II.html](../rag_II.html)
- ReAct: [../rag_II.html](../rag_II.html) / [REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)
- Hybrid Search: [../hybrid_search.html](../hybrid_search.html)

**Código**
- Agente ReAct: [../core/agent.py](../core/agent.py)
- Tools: [../domain/tools.py](../domain/tools.py)
- Schema Pydantic: [../domain/contract_schema.py](../domain/contract_schema.py)
- Hybrid Search: [../adapters/hybrid_search.py](../adapters/hybrid_search.py)
- Config: [../core/config.py](../core/config.py)

**Uso**
- Como usar: [COMO_USAR.md](COMO_USAR.md)
- Exemplo Hybrid Search: [../exemplo_hybrid_search.py](../exemplo_hybrid_search.py)

**Problemas**
- Erros comuns: [INSTALACAO.md](INSTALACAO.md)
- Troubleshooting: [REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)

**Configuração**
- Dependências: [../requirements.txt](../requirements.txt)
- API Key: [INSTALACAO.md](INSTALACAO.md)
- Parâmetros: [REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)
- Docker: [../Dockerfile](../Dockerfile) / [../docker-compose.yml](../docker-compose.yml)

---

## 📊 Estatísticas do Projeto

### Código (versão profissional)
- Arquitetura modular em **7 camadas** (`adapters`, `common`, `core`, `domain`, `prompts`, `tests`, `main`)
- Testes unitários com `pytest`
- Hybrid Search (BM25 + embeddings + RRF)

### Documentação
- **10 arquivos Markdown** em `docs/`
- **2 páginas HTML** interativas
- Documentação técnica + material didático

### Funcionalidades
- **2 tools implementadas** (`search_contract`, `extract_clause`)
- **7 campos de metadados** no `ContractMetadata`
- Output estruturado validado com Pydantic
- Suporte a PDF e TXT

---

## 🎓 Recursos de Aprendizado

### Teoria
1. **[../rag_II.html](../rag_II.html)** - Aula 2: RAG & Agentes
2. **[../hybrid_search.html](../hybrid_search.html)** - Masterclass: Hybrid Search

### Prática
1. **[../main.py](../main.py)** - Ponto de entrada da versão profissional
2. **[../v1/auditor_contratos.py](../v1/auditor_contratos.py)** - Versão didática comentada
3. **[../exemplo_hybrid_search.py](../exemplo_hybrid_search.py)** - Demo Hybrid Search

### Referência
1. **[REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)** - Comandos e conceitos
2. **[API.md](API.md)** - API interna
3. **[ARQUITETURA.md](ARQUITETURA.md)** - Decisões de design

---

## 🚀 Próximos Passos

1. ✅ **Teste com seus contratos**
   - Substitua o contrato de exemplo
   - Ajuste `chunk_size` em [../core/config.py](../core/config.py)

2. ✅ **Implemente exercícios avançados**
   - Hybrid Search (✅ já disponível em `../adapters/hybrid_search.py`)
   - Memory conversacional
   - Multi-Document RAG

3. ✅ **Customize para seu caso de uso**
   - Adicione novas tools em `../domain/tools.py`
   - Modifique o schema em `../domain/contract_schema.py`
   - Ajuste o prompt em `../prompts/system_prompt.txt`

4. ✅ **Estude o material teórico**
   - Abra `../rag_II.html` e `../hybrid_search.html` no navegador
   - Complete os exercícios propostos

---

## 📞 Ajuda e Suporte

### Dúvidas Técnicas
- Consulte: [REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)
- Veja: [INSTALACAO.md](INSTALACAO.md) (Problemas Comuns)

### Dúvidas Conceituais
- Leia: [../README.md](../README.md)
- Estude: [../rag_II.html](../rag_II.html) / [../hybrid_search.html](../hybrid_search.html)

### Problemas de Código
- Rode testes: `pytest ../tests/`
- Inspecione: [ARQUITETURA.md](ARQUITETURA.md) para entender a separação de camadas

---

## ✅ Checklist de Uso

### Primeira Execução
- [ ] Ler [../README.md](../README.md)
- [ ] Seguir [INSTALACAO.md](INSTALACAO.md)
- [ ] Configurar `.env` com `OPENAI_API_KEY`
- [ ] Rodar `python ../main.py`
- [ ] Verificar output JSON

### Desenvolvimento
- [ ] Estudar [ARQUITETURA.md](ARQUITETURA.md)
- [ ] Explorar `../adapters/`, `../core/`, `../domain/`
- [ ] Customizar para seu caso
- [ ] Rodar `pytest ../tests/`

### Produção
- [ ] Configurar `.env` seguro
- [ ] Ajustar parâmetros em `../core/config.py`
- [ ] Validar com contratos reais
- [ ] Build Docker: `docker compose up --build`
- [ ] Monitorar custos OpenAI

---

**🎉 Projeto completo e pronto para uso!**

Escolha seu ponto de partida acima e comece a explorar! 🚀

---

**Bootcamp Itaú FIAP 2026** | Documentação da versão profissional
