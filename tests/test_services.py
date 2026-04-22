"""
Unit tests for backend services
"""

import pytest
from app.services.matching_service import MatchingService
from app.services.recommendation_service import RecommendationService
from app.utils.constants import TECHNICAL_SKILLS, SOFT_SKILLS


class TestMatchingService:
    """Test matching service"""
    
    def test_skill_overlap_calculation(self):
        """Test skill overlap score calculation"""
        resume_skills = ["Python", "JavaScript", "React"]
        required_skills = ["Python", "JavaScript", "Java"]
        preferred_skills = ["React"]
        
        score, matched, missing = MatchingService.calculate_skill_overlap(
            resume_skills, required_skills, preferred_skills
        )
        
        assert score >= 0 and score <= 100
        assert "python" in [s.lower() for s in matched]
        assert "java" in [s.lower() for s in missing]
    
    def test_experience_relevance_calculation(self):
        """Test experience relevance scoring"""
        score = MatchingService.calculate_experience_relevance(
            resume_years=5.0,
            required_years=3.0,
            resume_level="senior",
            job_level="mid"
        )
        
        assert score >= 0 and score <= 100
        assert score > 80  # Should be high
    
    def test_ats_score_calculation(self):
        """Test ATS keyword scoring"""
        resume_text = "I developed and implemented solutions. Designed systems and improved processes."
        score = MatchingService.calculate_ats_score(resume_text)
        
        assert score >= 0 and score <= 100
        assert score > 50  # Should be decent with action verbs
    
    def test_semantic_similarity_calculation(self):
        """Test semantic similarity"""
        resume_skills = ["Python", "FastAPI", "PostgreSQL"]
        job_skills = ["Python", "Django", "PostgreSQL"]
        
        score = MatchingService.calculate_semantic_similarity(
            resume_skills, job_skills
        )
        
        assert score >= 0 and score <= 100
    
    def test_compute_match_score(self):
        """Test complete match score computation"""
        resume_data = {
            "full_text": "Experienced Python developer with 5 years developing and implementing solutions",
            "skills": ["Python", "FastAPI", "PostgreSQL"],
            "years_of_experience": 5.0,
            "experience_level": "senior"
        }
        
        job_data = {
            "full_text": "Senior Python developer required",
            "required_skills": ["Python", "FastAPI"],
            "preferred_skills": ["PostgreSQL", "Docker"],
            "years_required": 3.0,
            "level": "senior"
        }
        
        result = MatchingService.compute_match_score(resume_data, job_data)
        
        assert "match_score" in result
        assert result["match_score"] >= 0 and result["match_score"] <= 100
        assert "skill_overlap_score" in result
        assert "matched_skills" in result
        assert "missing_skills" in result


class TestRecommendationService:
    """Test recommendation service"""
    
    def test_missing_skill_recommendations(self):
        """Test missing skill recommendations generation"""
        missing_skills = ["Kubernetes", "AWS"]
        job_data = {"required_skills": ["Kubernetes"]}
        
        recommendations = RecommendationService.generate_missing_skill_recommendations(
            missing_skills, job_data
        )
        
        assert len(recommendations) > 0
        assert all(r["recommendation_type"] == "missing_skill" for r in recommendations)
        assert any("Kubernetes" in r["title"] for r in recommendations)
    
    def test_ats_recommendations(self):
        """Test ATS improvement recommendations"""
        short_resume = "Software engineer with 2 years experience"
        
        recommendations = RecommendationService.generate_ats_recommendations(short_resume)
        
        assert len(recommendations) > 0
        assert all(r["recommendation_type"] == "ats_improvement" for r in recommendations)
    
    def test_role_recommendations(self):
        """Test role recommendations based on score"""
        resume_data = {"full_text": "Experienced developer"}
        job_data = {"required_skills": ["Python"]}
        
        # Test high match
        recommendations = RecommendationService.generate_role_recommendations(
            resume_data, job_data, 85.0
        )
        assert len(recommendations) > 0
        assert any("excellent" in r["title"].lower() for r in recommendations)
        
        # Test low match
        recommendations = RecommendationService.generate_role_recommendations(
            resume_data, job_data, 35.0
        )
        assert len(recommendations) > 0
    
    def test_all_recommendations(self):
        """Test comprehensive recommendation generation"""
        resume_data = {
            "full_text": "I created web applications",
            "skills": ["Python"],
            "years_of_experience": 2.0
        }
        
        job_data = {
            "required_skills": ["Python", "Kubernetes"],
            "preferred_skills": ["AWS"],
            "years_required": 3.0
        }
        
        match_scores = {
            "match_score": 60.0,
            "missing_skills": ["Kubernetes"]
        }
        
        recommendations = RecommendationService.generate_all_recommendations(
            resume_data, job_data, match_scores
        )
        
        assert len(recommendations) > 0
        assert all("recommendation_type" in r for r in recommendations)
        assert all("title" in r and "description" in r for r in recommendations)


class TestSkillExtraction:
    """Test skill extraction"""
    
    def test_technical_skills_database(self):
        """Test technical skills are properly defined"""
        assert "python" in TECHNICAL_SKILLS
        assert "react" in TECHNICAL_SKILLS
        assert "fastapi" in TECHNICAL_SKILLS
    
    def test_soft_skills_database(self):
        """Test soft skills are properly defined"""
        assert "communication" in SOFT_SKILLS
        assert "leadership" in SOFT_SKILLS


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
