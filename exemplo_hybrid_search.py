"""
Exemplo de uso do Hybrid Search
Auditor de Contratos - Bootcamp Itaú FIAP 2026

Demonstra:
1. BM25 isolado (sem API externa)
2. HybridSearchAdapter completo (requer OpenAI)
"""

import os
import sys
from dotenv import load_dotenv
from langchain.schema import Document

# Carrega variáveis de ambiente (override=True sobrescreve vars do sistema)
load_dotenv(override=True)

# Imports do projeto
from adapters.hybrid_search import BM25, HybridSearchAdapter, SearchResult


def exemplo_bm25_isolado():
    """
    Exemplo 1: Usar BM25 isoladamente (sem OpenAI).
    
    Este exemplo NÃO precisa de API key - usa apenas o algoritmo BM25
    para busca por palavras-chave.
    """
    print("=" * 60)
    print("EXEMPLO 1: BM25 Isolado (sem API externa)")
    print("=" * 60)
    
    # Documentos de exemplo (simulando chunks de um contrato)
    docs = [
        Document(page_content="Contrato de mútuo com taxa de juros de 5% ao ano. "
                              "O mutuário compromete-se a pagar em parcelas mensais."),
        Document(page_content="Garantia hipotecária sobre imóvel residencial localizado "
                              "na Rua das Flores, 123, São Paulo/SP."),
        Document(page_content="Prazo de 36 meses com parcelas mensais fixas. "
                              "O vencimento ocorre todo dia 10 de cada mês."),
        Document(page_content="Cláusula penal prevê multa de 2% sobre valor devido "
                              "em caso de atraso no pagamento das parcelas."),
        Document(page_content="O mutuário declara ter recebido o valor de R$ 100.000,00 "
                              "(cem mil reais) na data de assinatura deste contrato."),
    ]
    
    # Criar e treinar BM25
    print("\n📚 Indexando documentos...")
    bm25 = BM25(k1=1.5, b=0.75)
    bm25.fit(docs)
    
    print(f"   ✓ Corpus indexado: {bm25.corpus_size} documentos")
    print(f"   ✓ Vocabulário: {len(bm25.doc_freqs)} termos únicos")
    print(f"   ✓ Tamanho médio: {bm25.avg_doc_length:.1f} tokens/documento")
    
    # Executar buscas
    queries = [
        "taxa de juros",
        "garantia imóvel hipoteca",
        "multa atraso pagamento",
        "valor recebido reais",
    ]
    
    print("\n🔍 Executando buscas BM25:")
    print("-" * 60)
    
    for query in queries:
        print(f"\n📝 Query: '{query}'")
        results = bm25.search(query, k=2)
        
        if not results:
            print("   Nenhum resultado encontrado.")
            continue
            
        for rank, (idx, score) in enumerate(results, 1):
            content = docs[idx].page_content
            # Truncar para exibição
            preview = content[:80] + "..." if len(content) > 80 else content
            print(f"   {rank}. [Score: {score:.4f}] {preview}")
    
    print("\n" + "=" * 60)
    print("✅ Exemplo BM25 concluído!")
    print("=" * 60)


def exemplo_hybrid_search_completo():
    """
    Exemplo 2: HybridSearchAdapter completo (requer OpenAI).
    
    Combina BM25 (keyword) + busca semântica (embeddings) usando
    Reciprocal Rank Fusion (RRF) para melhor ranking.
    """
    print("\n" + "=" * 60)
    print("EXEMPLO 2: Hybrid Search Completo")
    print("=" * 60)
    
    # Verificar API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("\n❌ OPENAI_API_KEY não configurada!")
        print("   Configure a variável de ambiente e tente novamente.")
        print("   Exemplo: export OPENAI_API_KEY='sua-chave-aqui'")
        return
    
    # Debug: mostrar qual key está sendo usada (mascarada)
    print(f"\n🔑 API Key carregada: {api_key[:8]}...{api_key[-4:]}")
    
    # Imports que dependem de config
    from adapters.openai_adapter import OpenAIAdapter
    from adapters.chromadb_adapter import ChromaDBAdapter
    from adapters.document_loader import DocumentLoader
    from core.config import Config
    
    try:
        # Carregar configuração
        print("\n⚙️  Carregando configuração...")
        config = Config.from_env()
        
        # Inicializar OpenAI adapter
        print("🔧 Inicializando OpenAI adapter...")
        openai_adapter = OpenAIAdapter(
            api_key=config.openai_api_key,
            embedding_model=config.embedding_model
        )
        
        # Inicializar ChromaDB adapter
        print("🔧 Inicializando ChromaDB adapter...")
        chromadb_adapter = ChromaDBAdapter(
            embeddings=openai_adapter.embeddings,
            collection_name="hybrid_search_demo",
            persist_directory="./chroma_demo"
        )
        
        # Carregar documento
        contract_path = "v1/contrato_mutuo_exemplo.txt"
        if not os.path.exists(contract_path):
            print(f"\n❌ Arquivo não encontrado: {contract_path}")
            return
        
        print(f"📄 Processando documento: {contract_path}")
        loader = DocumentLoader(chunk_size=500, chunk_overlap=50)
        chunks = loader.process_document(contract_path)
        print(f"   ✓ {len(chunks)} chunks criados")
        
        # Criar vectorstore
        print("📊 Criando vectorstore...")
        chromadb_adapter.create_from_documents(chunks)
        
        # Criar HybridSearchAdapter
        print("🔀 Inicializando Hybrid Search...")
        hybrid = HybridSearchAdapter(
            chromadb_adapter=chromadb_adapter,
            alpha=0.5,  # 50% semântico, 50% BM25
            rrf_k=60
        )
        hybrid.index_documents(chunks)
        print("   ✓ Hybrid Search pronto!")
        
        # Executar buscas
        queries = [
            "qual a taxa de juros do contrato?",
            "informações sobre a garantia",
            "prazo e valor das parcelas",
        ]
        
        print("\n🔍 Executando buscas híbridas:")
        print("-" * 60)
        
        for query in queries:
            print(f"\n📝 Query: '{query}'")
            results = hybrid.search(query, k=3)
            
            for r in results:
                content = r.document.page_content
                preview = content[:100] + "..." if len(content) > 100 else content
                
                print(f"\n   Rank {r.rank}:")
                print(f"   ├─ Score combinado: {r.combined_score:.4f}")
                print(f"   ├─ Score semântico: {r.semantic_score:.4f}")
                print(f"   ├─ Score keyword:   {r.keyword_score:.4f}")
                print(f"   └─ Conteúdo: {preview}")
        
        print("\n" + "=" * 60)
        print("✅ Exemplo Hybrid Search concluído!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Erro: {e}")
        import traceback
        traceback.print_exc()


def comparar_bm25_vs_semantico():
    """
    Exemplo 3: Comparar resultados BM25 vs Semântico.
    
    Mostra as diferenças entre busca por palavras-chave e busca semântica.
    """
    print("\n" + "=" * 60)
    print("EXEMPLO 3: Comparação BM25 vs Semântico")
    print("=" * 60)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("\n❌ OPENAI_API_KEY não configurada!")
        return
    
    from adapters.openai_adapter import OpenAIAdapter
    from adapters.chromadb_adapter import ChromaDBAdapter
    from core.config import Config
    
    # Documentos com sinônimos e variações
    docs = [
        Document(page_content="O empréstimo tem taxa de juros de 1.5% ao mês."),
        Document(page_content="Os custos financeiros são de 18% ao ano."),  # Sinônimo
        Document(page_content="A garantia é um apartamento de 3 quartos."),
        Document(page_content="O imóvel dado em hipoteca está na Av. Paulista."),  # Relacionado
        Document(page_content="Prazo de pagamento: 48 parcelas mensais."),
    ]
    
    try:
        config = Config.from_env()
        
        openai_adapter = OpenAIAdapter(
            api_key=config.openai_api_key,
            embedding_model=config.embedding_model
        )
        
        chromadb_adapter = ChromaDBAdapter(
            embeddings=openai_adapter.embeddings,
            collection_name="comparacao_demo"
        )
        chromadb_adapter.create_from_documents(docs)
        
        # BM25
        bm25 = BM25()
        bm25.fit(docs)
        
        query = "juros do financiamento"
        print(f"\n📝 Query: '{query}'")
        
        # Resultado BM25
        print("\n🔤 Resultados BM25 (palavras-chave):")
        bm25_results = bm25.search(query, k=3)
        for rank, (idx, score) in enumerate(bm25_results, 1):
            print(f"   {rank}. [Score: {score:.4f}] {docs[idx].page_content}")
        
        # Resultado Semântico
        print("\n🧠 Resultados Semânticos (significado):")
        sem_results = chromadb_adapter.search_with_score(query, k=3)
        for rank, (doc, score) in enumerate(sem_results, 1):
            print(f"   {rank}. [Dist: {score:.4f}] {doc.page_content}")
        
        print("\n💡 Observação:")
        print("   - BM25 encontra matches exatos de palavras")
        print("   - Semântico encontra sinônimos e conceitos relacionados")
        print("   - Hybrid Search combina o melhor dos dois!")
        
    except Exception as e:
        print(f"\n❌ Erro: {e}")


if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║         DEMONSTRAÇÃO DO HYBRID SEARCH                                ║
║         Auditor de Contratos - Bootcamp FIAP 2026                    ║
╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    print("Escolha um exemplo para executar:\n")
    print("1. BM25 Isolado (NÃO precisa de API key)")
    print("2. Hybrid Search Completo (precisa de OPENAI_API_KEY)")
    print("3. Comparação BM25 vs Semântico (precisa de OPENAI_API_KEY)")
    print("0. Executar TODOS os exemplos")
    
    choice = input("\nDigite o número do exemplo (ou Enter para sair): ").strip()
    
    if choice == "1":
        exemplo_bm25_isolado()
    elif choice == "2":
        exemplo_hybrid_search_completo()
    elif choice == "3":
        comparar_bm25_vs_semantico()
    elif choice == "0":
        exemplo_bm25_isolado()
        exemplo_hybrid_search_completo()
        comparar_bm25_vs_semantico()
    else:
        print("Saindo...")
    
    print("\n" + "=" * 60)
    print("🎉 Demonstração finalizada!")
    print("=" * 60)
