"""
NLP Service - Central NLP pipeline coordinator
"""

import logging
from typing import Optional, List, Dict
from app.utils.logger import setup_logger
from nlp_pipeline.processors.preprocessor import Preprocessor
from nlp_pipeline.processors.section_detector import SectionDetector
from nlp_pipeline.processors.skill_extractor import SkillExtractor
from nlp_pipeline.processors.embedding_generator import EmbeddingGenerator
from nlp_pipeline.processors.scorer import Scorer
from nlp_pipeline.processors.recommender import Recommender

logger = setup_logger(__name__)


class NLPService:
    """Central service for NLP operations"""
    
    _preprocessor: Optional[Preprocessor] = None
    _section_detector: Optional[SectionDetector] = None
    _skill_extractor: Optional[SkillExtractor] = None
    _embedding_generator: Optional[EmbeddingGenerator] = None
    _scorer: Optional[Scorer] = None
    _recommender: Optional[Recommender] = None
    _initialized: bool = False
    
    @classmethod
    def initialize(cls):
        """Initialize all NLP components"""
        if cls._initialized:
            return
        
        try:
            logger.info("Initializing NLP pipeline components...")
            
            cls._preprocessor = Preprocessor()
            cls._section_detector = SectionDetector()
            cls._skill_extractor = SkillExtractor()
            cls._embedding_generator = EmbeddingGenerator()
            cls._scorer = Scorer()
            cls._recommender = Recommender()
            
            cls._initialized = True
            logger.info("NLP pipeline initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize NLP pipeline: {e}", exc_info=True)
            raise
    
    @classmethod
    def preprocess_text(cls, text: str) -> str:
        """Preprocess resume/job description text"""
        cls._check_initialized()
        return cls._preprocessor.preprocess(text)
    
    @classmethod
    def detect_sections(cls, text: str) -> Dict[str, List[str]]:
        """Detect and extract resume sections"""
        cls._check_initialized()
        return cls._section_detector.detect(text)
    
    @classmethod
    def extract_skills(cls, text: str) -> List[Dict]:
        """Extract skills from text"""
        cls._check_initialized()
        return cls._skill_extractor.extract(text)
    
    @classmethod
    def generate_embeddings(cls, text: str):
        """Generate semantic embeddings for text"""
        cls._check_initialized()
        return cls._embedding_generator.generate(text)
    
    @classmethod
    def compute_match_score(
        cls,
        resume_data: Dict,
        job_data: Dict,
        weights: Optional[Dict] = None
    ) -> Dict:
        """Compute match score"""
        cls._check_initialized()
        return cls._scorer.compute_score(resume_data, job_data, weights)
    
    @classmethod
    def generate_recommendations(
        cls,
        resume_data: Dict,
        job_data: Dict,
        match_score: float
    ) -> List[Dict]:
        """Generate improvement recommendations"""
        cls._check_initialized()
        return cls._recommender.generate(resume_data, job_data, match_score)
    
    @classmethod
    def _check_initialized(cls):
        """Check if service is initialized"""
        if not cls._initialized:
            logger.warning("NLP service not initialized, initializing now...")
            cls.initialize()
