"""
Scoring component
"""

import logging
from typing import Dict, Optional

logger = logging.getLogger(__name__)


class Scorer:
    """Score computation logic"""
    
    def compute_score(
        self,
        resume_data: Dict,
        job_data: Dict,
        weights: Optional[Dict] = None
    ) -> Dict:
        """
        Compute match score
        
        Args:
            resume_data: Extracted resume data
            job_data: Extracted job description data
            weights: Scoring weights
        
        Returns:
            Score components
        """
        # Default weights
        if not weights:
            weights = {
                "skill_overlap": 0.30,
                "experience_relevance": 0.40,
                "semantic_similarity": 0.20,
                "ats_keyword": 0.10,
            }
        
        # This is handled by MatchingService
        # Scorer is a placeholder for future ML-based scoring
        return {
            "match_score": 75.0,
            "skill_overlap_score": 80.0,
            "experience_relevance_score": 70.0,
            "semantic_similarity_score": 75.0,
            "ats_keyword_score": 70.0,
        }
