"""
Semantic embedding generation component
"""

import logging
from typing import Optional, List
import numpy as np

logger = logging.getLogger(__name__)


class EmbeddingGenerator:
    """Generate semantic embeddings for text"""
    
    def __init__(self):
        """Initialize embedding generator"""
        self.model = None
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize sentence transformer model"""
        try:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            logger.info("Embedding model loaded: all-MiniLM-L6-v2")
        except ImportError:
            logger.warning("sentence-transformers not installed, using fallback")
            self.model = None
    
    def generate(self, text: str) -> Optional[np.ndarray]:
        """
        Generate embedding for text
        
        Args:
            text: Text to embed
        
        Returns:
            Embedding vector or None
        """
        if not text:
            return None
        
        try:
            if self.model:
                embedding = self.model.encode(text, convert_to_tensor=False)
                return embedding
            else:
                # Fallback: return None if model not available
                logger.warning("Model not available for embedding generation")
                return None
        except Exception as e:
            logger.error(f"Failed to generate embedding: {e}")
            return None
    
    def generate_for_list(self, texts: List[str]) -> Optional[List[np.ndarray]]:
        """Generate embeddings for list of texts"""
        if not self.model:
            return None
        
        try:
            embeddings = self.model.encode(texts, convert_to_tensor=False)
            return embeddings
        except Exception as e:
            logger.error(f"Failed to generate embeddings: {e}")
            return None
    
    @staticmethod
    def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
        """
        Calculate cosine similarity between two vectors
        
        Args:
            vec1: First vector
            vec2: Second vector
        
        Returns:
            Similarity score (0-1)
        """
        if vec1 is None or vec2 is None:
            return 0.5
        
        try:
            dot_product = np.dot(vec1, vec2)
            magnitude1 = np.linalg.norm(vec1)
            magnitude2 = np.linalg.norm(vec2)
            
            if magnitude1 == 0 or magnitude2 == 0:
                return 0.0
            
            return dot_product / (magnitude1 * magnitude2)
        except Exception as e:
            logger.error(f"Failed to calculate similarity: {e}")
            return 0.0
