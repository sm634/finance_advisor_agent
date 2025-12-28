"""
Vector Store wrapper for ChromaDB.
Provides RAG capabilities for the Finance Advisor Agent.
"""

import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any, Optional, Union, Sequence, cast
from pathlib import Path


class VectorStore:
    """
    Wrapper around ChromaDB for vector storage and retrieval.
    Used for RAG (Retrieval-Augmented Generation) in financial planning.
    """
    
    def __init__(
        self,
        persist_directory: str = "data/chroma_db",
        collection_name: str = "financial_knowledge"
    ):
        """
        Initialize vector store.
        
        Args:
            persist_directory: Directory to persist the database
            collection_name: Name of the collection
        """
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        
        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(
            path=str(self.persist_directory),
            settings=Settings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"description": "Financial knowledge base for RAG"}
        )
        
        self.collection_name = collection_name
    
    def add_documents(
        self,
        documents: List[str],
        metadatas: Optional[Sequence[Dict[str, Union[str, int, float, bool, None]]]] = None,
        ids: Optional[List[str]] = None
    ) -> None:
        """
        Add documents to the vector store.
        
        Args:
            documents: List of document texts
            metadatas: Optional list of metadata dicts
            ids: Optional list of document IDs
        """
        if ids is None:
            ids = [f"doc_{i}" for i in range(len(documents))]
        
        if metadatas is None:
            metadatas = [{}] * len(documents)
        
        self.collection.add(
            documents=documents,
            metadatas=cast(Any, metadatas),  # Type cast to satisfy ChromaDB's complex type requirements
            ids=ids
        )
    
    def query(
        self,
        query_text: str,
        n_results: int = 5,
        where: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Query the vector store for similar documents.
        
        Args:
            query_text: Query text
            n_results: Number of results to return
            where: Optional metadata filter
            
        Returns:
            Query results with documents, distances, and metadata
        """
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results,
            where=where
        )
        
        return {
            "documents": results["documents"][0] if results["documents"] else [],
            "distances": results["distances"][0] if results["distances"] else [],
            "metadatas": results["metadatas"][0] if results["metadatas"] else [],
            "ids": results["ids"][0] if results["ids"] else []
        }
    
    def get_by_id(self, doc_id: str) -> Optional[Dict[str, Any]]:
        """
        Get a document by ID.
        
        Args:
            doc_id: Document ID
            
        Returns:
            Document data or None if not found
        """
        try:
            result = self.collection.get(ids=[doc_id])
            if result["documents"]:
                return {
                    "document": result["documents"][0],
                    "metadata": result["metadatas"][0] if result["metadatas"] else {},
                    "id": doc_id
                }
        except Exception:
            pass
        
        return None
    
    def delete(self, ids: List[str]) -> None:
        """
        Delete documents by IDs.
        
        Args:
            ids: List of document IDs to delete
        """
        self.collection.delete(ids=ids)
    
    def count(self) -> int:
        """
        Get the number of documents in the collection.
        
        Returns:
            Document count
        """
        return self.collection.count()
    
    def reset(self) -> None:
        """Reset the collection (delete all documents)."""
        self.client.delete_collection(self.collection_name)
        self.collection = self.client.create_collection(
            name=self.collection_name,
            metadata={"description": "Financial knowledge base for RAG"}
        )
    
    def load_knowledge_base(self, knowledge_base_path: str = "data/knowledge_base") -> int:
        """
        Load markdown files from knowledge base directory.
        
        Args:
            knowledge_base_path: Path to knowledge base directory
            
        Returns:
            Number of documents loaded
        """
        kb_path = Path(knowledge_base_path)
        
        if not kb_path.exists():
            return 0
        
        documents = []
        metadatas = []
        ids = []
        
        # Recursively find all markdown files
        for md_file in kb_path.rglob("*.md"):
            try:
                content = md_file.read_text(encoding="utf-8")
                relative_path = md_file.relative_to(kb_path)
                
                documents.append(content)
                metadatas.append({
                    "source": str(relative_path),
                    "category": relative_path.parts[0] if len(relative_path.parts) > 1 else "general",
                    "filename": md_file.name
                })
                ids.append(str(relative_path).replace("/", "_").replace("\\", "_"))
            except Exception as e:
                print(f"Error loading {md_file}: {e}")
                continue
        
        if documents:
            self.add_documents(documents, metadatas, ids)
        
        return len(documents)
    
    def search_by_category(self, category: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """
        Search documents by category.
        
        Args:
            category: Category name
            n_results: Number of results
            
        Returns:
            List of documents
        """
        try:
            results = self.collection.get(
                where={"category": category},
                limit=n_results
            )
            
            return [
                {
                    "document": doc,
                    "metadata": meta,
                    "id": doc_id
                }
                for doc, meta, doc_id in zip(
                    results["documents"] or [],
                    results["metadatas"] or [],
                    results["ids"] or []
                )
            ]
        except Exception:
            return []
    
    def __repr__(self) -> str:
        return f"VectorStore(collection={self.collection_name}, count={self.count()})"
