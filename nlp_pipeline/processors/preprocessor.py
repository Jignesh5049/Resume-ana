"""
Text preprocessing component
"""

import re
from typing import List
import logging

logger = logging.getLogger(__name__)


class Preprocessor:
    """Text preprocessing and normalization"""
    
    def __init__(self):
        """Initialize preprocessor"""
        self.stop_words = self._load_stop_words()
    
    @staticmethod
    def _load_stop_words() -> set:
        """Load common stop words"""
        return {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'up', 'about', 'into', 'through', 'during',
            'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had',
            'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might',
            'must', 'can', 'this', 'that', 'these', 'those', 'i', 'you', 'he', 'she',
            'it', 'we', 'they', 'what', 'which', 'who', 'when', 'where', 'why', 'how'
        }
    
    def preprocess(self, text: str) -> str:
        """
        Preprocess text - normalize, remove special chars, etc.
        
        Args:
            text: Raw text
        
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+', '', text)
        
        # Remove email addresses
        text = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', '', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Remove special characters but keep space and alphanumeric
        text = re.sub(r'[^a-z0-9\s\+\#]', ' ', text)
        
        # Remove extra whitespace again
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def tokenize(self, text: str) -> List[str]:
        """
        Simple tokenization
        
        Args:
            text: Text to tokenize
        
        Returns:
            List of tokens
        """
        tokens = text.split()
        return tokens
    
    def remove_stop_words(self, tokens: List[str]) -> List[str]:
        """Remove stop words from tokens"""
        return [t for t in tokens if t not in self.stop_words and len(t) > 2]
