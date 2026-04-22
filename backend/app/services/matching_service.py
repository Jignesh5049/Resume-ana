"""
Matching service - Compute job match scores
"""

from typing import Dict, Optional, List
from app.utils.logger import setup_logger
from app.utils.config import settings
from app.utils.constants import TECHNICAL_SKILLS, SOFT_SKILLS, ATS_KEYWORDS
import re

logger = setup_logger(__name__)


class MatchingService:
    """Compute match scores between resume and job description"""
    
    @staticmethod
    def extract_skills_from_text(text: str) -> List[str]:
        """Extract skills from text using skill database"""
        skills = []
        text_lower = text.lower()
        
        # Build comprehensive skill database
        all_skills = {**TECHNICAL_SKILLS, **SOFT_SKILLS}
        
        for skill_category, aliases in all_skills.items():
            for alias in aliases:
                if re.search(rf'\b{re.escape(alias)}\b', text_lower):
                    if skill_category not in skills:
                        skills.append(skill_category)
                    break
        
        return skills
    
    @staticmethod
    def calculate_skill_overlap(
        resume_skills: List[str],
        required_skills: List[str],
        preferred_skills: List[str]
    ) -> tuple[float, List[str], List[str]]:
        """
        Calculate skill overlap score
        
        Returns:
            Tuple[score (0-100), matched_skills, missing_skills]
        """
        resume_skills_lower = [s.lower() for s in resume_skills]
        required_skills_lower = [s.lower() for s in required_skills]
        preferred_skills_lower = [s.lower() for s in preferred_skills]
        
        matched_required = [
            s for s in required_skills_lower
            if any(s in rs for rs in resume_skills_lower)
        ]
        matched_preferred = [
            s for s in preferred_skills_lower
            if any(s in rs for rs in resume_skills_lower)
        ]
        
        total_required = len(required_skills_lower) if required_skills_lower else 1
        total_preferred = len(preferred_skills_lower) if preferred_skills_lower else 0
        
        # Weight required skills more heavily
        required_match_pct = len(matched_required) / total_required * 100 if total_required else 0
        preferred_match_pct = len(matched_preferred) / (total_preferred + total_required) * 50 if total_preferred else 0
        
        score = (required_match_pct * 0.7) + (preferred_match_pct * 0.3)
        score = min(100, score)  # Cap at 100
        
        # Missing skills
        missing = list(set(required_skills_lower) - set(matched_required))
        
        return score, [m for m in matched_required], missing[:10]  # Top 10 missing
    
    @staticmethod
    def calculate_experience_relevance(
        resume_years: Optional[float],
        required_years: Optional[float],
        resume_level: Optional[str],
        job_level: Optional[str]
    ) -> float:
        """
        Calculate experience relevance score
        
        Returns:
            Score (0-100)
        """
        score = 50.0  # Base score
        
        # Years of experience matching
        if resume_years and required_years:
            if resume_years >= required_years:
                score += 30
            else:
                pct_experience = resume_years / required_years
                score += pct_experience * 30
        else:
            score += 20  # Partial credit if not explicitly stated
        
        # Experience level alignment
        level_hierarchy = {"entry": 1, "mid": 2, "senior": 3, "executive": 4}
        
        resume_level_score = level_hierarchy.get(resume_level.lower() if resume_level else "mid", 2)
        job_level_score = level_hierarchy.get(job_level.lower() if job_level else "mid", 2)
        
        if resume_level_score >= job_level_score:
            score += 20
        else:
            score += (resume_level_score / job_level_score) * 20
        
        return min(100, score)
    
    @staticmethod
    def calculate_ats_score(resume_text: str) -> float:
        """
        Calculate ATS (Applicant Tracking System) compatibility score
        
        Returns:
            Score (0-100)
        """
        score = 50.0
        text_lower = resume_text.lower()
        
        # Count ATS keywords
        keyword_count = sum(1 for keyword in ATS_KEYWORDS if keyword in text_lower)
        keyword_score = (keyword_count / len(ATS_KEYWORDS)) * 30
        score += keyword_score
        
        # Check formatting
        # Good formatting indicators
        if '\n' in resume_text and len(resume_text) > 500:
            score += 10
        
        # Contact information presence
        if '@' in resume_text or '(' in resume_text:
            score += 10
        
        return min(100, score)
    
    @staticmethod
    def calculate_semantic_similarity(
        resume_skills: List[str],
        job_skills: List[str]
    ) -> float:
        """
        Calculate semantic similarity based on skill intersection
        
        Returns:
            Score (0-100)
        """
        if not resume_skills or not job_skills:
            return 50.0
        
        # Convert to sets for comparison
        resume_set = set(s.lower() for s in resume_skills)
        job_set = set(s.lower() for s in job_skills)
        
        # Jaccard similarity
        intersection = len(resume_set & job_set)
        union = len(resume_set | job_set)
        
        if union == 0:
            return 50.0
        
        similarity = (intersection / union) * 100
        return min(100, similarity)
    
    @staticmethod
    def compute_match_score(
        resume_data: Dict,
        job_data: Dict,
        weights: Optional[Dict] = None
    ) -> Dict:
        """
        Compute final match score and component scores
        
        Returns:
            Dict with all score components
        """
        try:
            # Use provided weights or defaults
            if not weights:
                weights = {
                    "skill_overlap": settings.SKILL_OVERLAP_WEIGHT,
                    "experience_relevance": settings.EXPERIENCE_RELEVANCE_WEIGHT,
                    "semantic_similarity": settings.SEMANTIC_SIMILARITY_WEIGHT,
                    "ats_keyword": settings.ATS_KEYWORD_WEIGHT,
                }
            
            # Extract skills from resume
            resume_skills = MatchingService.extract_skills_from_text(
                resume_data.get("full_text", "")
            )
            
            # Get skills from parsed data if available
            if resume_skills_data := resume_data.get("skills"):
                resume_skills.extend(resume_skills_data)
                resume_skills = list(set(resume_skills))
            
            # Calculate scores
            skill_overlap_score, matched_skills, missing_skills = MatchingService.calculate_skill_overlap(
                resume_skills,
                job_data.get("required_skills", []),
                job_data.get("preferred_skills", [])
            )
            
            experience_relevance_score = MatchingService.calculate_experience_relevance(
                resume_data.get("years_of_experience"),
                job_data.get("years_required"),
                resume_data.get("experience_level"),
                job_data.get("level")
            )
            
            ats_keyword_score = MatchingService.calculate_ats_score(
                resume_data.get("full_text", "")
            )
            
            semantic_similarity_score = MatchingService.calculate_semantic_similarity(
                resume_skills,
                job_data.get("required_skills", [])
            )
            
            # Compute final score
            final_score = (
                skill_overlap_score * weights["skill_overlap"] +
                experience_relevance_score * weights["experience_relevance"] +
                semantic_similarity_score * weights["semantic_similarity"] +
                ats_keyword_score * weights["ats_keyword"]
            )
            
            result = {
                "match_score": round(final_score, 2),
                "skill_overlap_score": round(skill_overlap_score, 2),
                "experience_relevance_score": round(experience_relevance_score, 2),
                "semantic_similarity_score": round(semantic_similarity_score, 2),
                "ats_keyword_score": round(ats_keyword_score, 2),
                "matched_skills": matched_skills[:10],
                "missing_skills": missing_skills[:10],
            }
            
            logger.info(f"Match score computed: {final_score:.2f}")
            return result
            
        except Exception as e:
            logger.error(f"Failed to compute match score: {e}", exc_info=True)
            raise
