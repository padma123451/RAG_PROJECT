class RAGPipeline:
    """
    Retrieval-Augmented Generation pipeline for processing queries and generating responses.
    """
    
    def __init__(self, retriever, generator):
        """
        Initialize RAG pipeline with retriever and generator components.
        
        Args:
            retriever: Component for retrieving relevant documents
            generator: Component for generating responses
        """
        self.retriever = retriever
        self.generator = generator
    
    def retrieve(self, query: str, top_k: int = 5) -> list:
        """