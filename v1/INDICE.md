# 📑 Índice - v1 (Versão Didática)

Guia de navegação rápida para a **versão didática simples** do Auditor de Contratos.

> 📌 Esta pasta contém a **v1 (arquivo único, ~350 linhas)** — ideal para aprender conceitos.
> Para a versão profissional (arquitetura modular), veja o [README da raiz](../README.md).

---

## 🚀 Por Onde Começar?

### 1️⃣ Primeira Vez Aqui?
👉 Leia: **[README.md](README.md)** - Visão geral da versão didática

### 2️⃣ Quer Começar Rápido?
👉 Siga: **[../docs/QUICKSTART.md](../docs/QUICKSTART.md)** - Setup em 5 minutos

### 3️⃣ Problemas na Instalação?
👉 Consulte: **[../docs/INSTALACAO.md](../docs/INSTALACAO.md)** - Guia detalhado + troubleshooting

### 4️⃣ Precisa de Referência?
👉 Use: **[../docs/REFERENCIA_RAPIDA.md](../docs/REFERENCIA_RAPIDA.md)** - Comandos e conceitos

---

## 🐍 Código Python (desta pasta)

### Arquivo Principal
- **[auditor_contratos.py](auditor_contratos.py)** - Sistema completo de auditoria (arquivo único)
  - `ingest_contract()` - Ingestão de documentos
  - `create_tools()` - Definição de tools
  - `create_auditor_agent()` - Criação do agente ReAct
  - `ContractMetadata` - Schema Pydantic
  - `main()` - Execução principal

### Scripts Auxiliares
- **[test_setup.py](test_setup.py)** - Validação de instalação
  - Testa Python, dependências, API Key, conexão

- **[exemplo_uso_avancado.py](exemplo_uso_avancado.py)** - 6 exemplos práticos
  - Análise básica
  - Query customizada
  - Múltiplos contratos
  - Validação Pydantic
  - Busca direta
  - Configurações customizadas

- **[utils.py](utils.py)** - Utilitários
  - `limpar_chromadb()` - Limpar banco vetorial
  - `listar_collections()` - Ver collections
  - `estatisticas_projeto()` - Estatísticas
  - `criar_contrato_teste()` - Gerar contrato de teste

---

## ⚙️ Configuração

| Arquivo | Localização | Descrição |
|---------|-------------|-----------|
| `requirements.txt` | raiz do projeto | Dependências (compartilhadas com a versão profissional) |
| `.env` | raiz do projeto | Variáveis de ambiente (criar manualmente) |
| `.gitignore` | raiz do projeto | Arquivos ignorados pelo Git |

---

## 📄 Dados

| Arquivo | Descrição |
|---------|-----------|
| [contrato_mutuo_exemplo.txt](contrato_mutuo_exemplo.txt) | Contrato de exemplo para testes |
| `../chroma_db/` | Banco vetorial (gerado automaticamente na raiz) |

---

## 📖 Material Didático (HTML, na raiz)

| Arquivo | Descrição |
|---------|-----------|
| [../rag_II.html](../rag_II.html) | Aula 2: RAG & Agentes Inteligentes |
| [../hybrid_search.html](../hybrid_search.html) | Masterclass: Hybrid Search (BM25 + RRF) |

💡 **Dica**: Abra os HTMLs no navegador para ver todo o conteúdo teórico interativo.

---

## 🎯 Fluxo de Uso Recomendado

### Para Iniciantes

```
1. Leia README.md (desta pasta)
   ↓
2. Siga ../docs/INSTALACAO.md (setup completo)
   ↓
3. Execute: python test_setup.py
   ↓
4. Execute: python auditor_contratos.py
   ↓
5. Explore: python exemplo_uso_avancado.py
   ↓
6. Estude: ../rag_II.html (teoria)
```

### Para Desenvolvedores

```
1. Leia ../docs/QUICKSTART.md (setup rápido)
   ↓
2. Execute: python auditor_contratos.py
   ↓
3. Leia código: auditor_contratos.py
   ↓
4. Customize: Adicione tools, modifique schema
   ↓
5. Consulte: ../docs/REFERENCIA_RAPIDA.md
   ↓
6. Evolua para a versão profissional (../main.py)
```

### Para Troubleshooting

```
1. Execute: python test_setup.py
   ↓
2. Consulte: ../docs/INSTALACAO.md (seção Problemas Comuns)
   ↓
3. Use: python utils.py (limpar ChromaDB)
   ↓
4. Veja: ../docs/REFERENCIA_RAPIDA.md (seção Troubleshooting)
```

---

## 🔍 Busca Rápida

### Quero saber sobre...

**Instalação**
- Passo a passo: [../docs/INSTALACAO.md](../docs/INSTALACAO.md)
- Rápido: [../docs/QUICKSTART.md](../docs/QUICKSTART.md)

**Conceitos**
- RAG: [../README.md](../README.md)
- ReAct: [../docs/REFERENCIA_RAPIDA.md](../docs/REFERENCIA_RAPIDA.md)
- Hybrid Search: [../hybrid_search.html](../hybrid_search.html)

**Código (v1)**
- Ingestão: [auditor_contratos.py](auditor_contratos.py) (função `ingest_contract`)
- Agente: [auditor_contratos.py](auditor_contratos.py) (função `create_auditor_agent`)
- Tools: [auditor_contratos.py](auditor_contratos.py) (função `create_tools`)
- Schema: [auditor_contratos.py](auditor_contratos.py) (classe `ContractMetadata`)

**Exemplos**
- Uso básico: [exemplo_uso_avancado.py](exemplo_uso_avancado.py)
- Query custom: [exemplo_uso_avancado.py](exemplo_uso_avancado.py)
- Validação: [exemplo_uso_avancado.py](exemplo_uso_avancado.py)

**Problemas**
- Erros comuns: [../docs/INSTALACAO.md](../docs/INSTALACAO.md)
- Troubleshooting: [../docs/REFERENCIA_RAPIDA.md](../docs/REFERENCIA_RAPIDA.md)

---

## 📊 Estatísticas (v1)

### Código
- **5 arquivos Python** (~1.050 linhas)
- **0 erros de linting**
- **100% documentado**

### Funcionalidades
- **2 tools implementadas** (`search_contract`, `extract_clause`)
- **7 campos de metadados** no `ContractMetadata`
- **6 exemplos práticos** em `exemplo_uso_avancado.py`
- **4 utilitários** em `utils.py`

---

## 🎓 Recursos de Aprendizado

### Teoria
1. **[../rag_II.html](../rag_II.html)** - Material didático completo
   - Fundamentos de RAG
   - Estratégias de chunking
   - Embedding models
   - Vector databases
   - Agentes ReAct
   - Exercícios práticos
2. **[../hybrid_search.html](../hybrid_search.html)** - Masterclass Hybrid Search
   - BM25 passo a passo
   - Reciprocal Rank Fusion (RRF)
   - Simulador interativo

### Prática
1. **[auditor_contratos.py](auditor_contratos.py)** - Código comentado
2. **[exemplo_uso_avancado.py](exemplo_uso_avancado.py)** - 6 exemplos
3. **[test_setup.py](test_setup.py)** - Validação

### Referência
1. **[../docs/REFERENCIA_RAPIDA.md](../docs/REFERENCIA_RAPIDA.md)** - Comandos e conceitos
2. **[../README.md](../README.md)** - Documentação geral do projeto

---

## 🚀 Próximos Passos

Após explorar a v1:

1. ✅ **Teste com seus contratos**
   - Substitua o PDF de exemplo
   - Ajuste `chunk_size` conforme necessário

2. ✅ **Implemente exercícios avançados**
   - Hybrid Search (BM25 + embeddings) — já implementado na versão profissional (`../adapters/hybrid_search.py`)
   - Memory conversacional
   - Multi-Document RAG

3. ✅ **Evolua para a versão profissional**
   - Leia o [README da raiz](../README.md)
   - Execute `python ../main.py`
   - Compare a arquitetura modular com a v1

4. ✅ **Estude o material teórico**
   - Abra `../rag_II.html` no navegador
   - Abra `../hybrid_search.html` no navegador
   - Complete os exercícios propostos

---

## ✅ Checklist de Uso

### Primeira Execução
- [ ] Ler README.md (desta pasta)
- [ ] Seguir ../docs/INSTALACAO.md
- [ ] Executar `test_setup.py`
- [ ] Executar `auditor_contratos.py`
- [ ] Verificar output JSON

### Desenvolvimento
- [ ] Estudar `auditor_contratos.py`
- [ ] Testar `exemplo_uso_avancado.py`
- [ ] Customizar para seu caso
- [ ] Implementar exercícios avançados

### Evolução
- [ ] Ler [../README.md](../README.md) (versão profissional)
- [ ] Comparar v1 com a arquitetura modular
- [ ] Rodar `python ../main.py`

---

**Bootcamp Itaú FIAP 2026** | Versão didática (v1)
