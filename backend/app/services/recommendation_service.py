"""
Recommendation service - Generate improvement suggestions
"""

from typing import Dict, List, Optional
from app.utils.logger import setup_logger
from app.utils.constants import TECHNICAL_SKILLS, SOFT_SKILLS, ATS_KEYWORDS

logger = setup_logger(__name__)


class RecommendationService:
    """Generate personalized improvement recommendations"""
    
    @staticmethod
    def generate_missing_skill_recommendations(
        missing_skills: List[str],
        job_data: Dict
    ) -> List[Dict]:
        """Generate recommendations for missing skills"""
        recommendations = []
        
        skill_categories = {"hard": list(TECHNICAL_SKILLS.keys()), "soft": list(SOFT_SKILLS.keys())}
        
        for skill in missing_skills[:10]:  # Top 10 missing skills
            skill_lower = skill.lower()
            skill_type = "technical" if skill_lower in skill_categories["hard"] else "soft"
            
            priority = "high" if skill in job_data.get("required_skills", []) else "medium"
            
            recommendations.append({
                "recommendation_type": "missing_skill",
                "title": f"Acquire {skill} skill",
                "description": f"The job requires {skill} expertise. Consider taking courses or working on projects to develop this skill.",
                "priority": priority,
                "skill": skill,
                "skill_type": skill_type,
                "impact": "high" if priority == "high" else "medium",
                "action": f"Learn {skill} through online courses, practice projects, or certifications"
            })
        
        return recommendations[:15]
    
    @staticmethod
    def generate_ats_recommendations(resume_text: str) -> List[Dict]:
        """Generate ATS optimization recommendations"""
        recommendations = []
        
        # Check for important keywords
        text_lower = resume_text.lower()
        missing_keywords = [kw for kw in ATS_KEYWORDS if kw not in text_lower]
        
        if missing_keywords:
            # Group by category
            action_verbs = missing_keywords[:5]
            
            recommendations.append({
                "recommendation_type": "ats_improvement",
                "title": "Enhance with action verbs",
                "description": f"Add action verbs like {', '.join(action_verbs[:3])} to make your resume more impactful for ATS systems.",
                "priority": "medium",
                "impact": "medium",
                "action": f"Replace weak verbs with: {', '.join(action_verbs[:5])}"
            })
        
        # Check formatting
        if len(resume_text) < 500:
            recommendations.append({
                "recommendation_type": "ats_improvement",
                "title": "Expand job descriptions",
                "description": "Your resume appears brief. Add more details about responsibilities and achievements.",
                "priority": "high",
                "impact": "high",
                "action": "Expand each job entry with 3-5 bullet points describing achievements"
            })
        
        # Check for standard sections
        required_sections = ["experience", "skills", "education"]
        text_sections = text_lower.split('\n')
        found_sections = sum(1 for section in required_sections if any(section in line for line in text_sections))
        
        if found_sections < len(required_sections):
            missing_sections = [s for s in required_sections if not any(s in line for line in text_sections)]
            
            recommendations.append({
                "recommendation_type": "ats_improvement",
                "title": "Add missing sections",
                "description": f"Your resume is missing: {', '.join(missing_sections)}",
                "priority": "high",
                "impact": "high",
                "action": f"Add {', '.join(missing_sections)} sections with relevant information"
            })
        
        return recommendations
    
    @staticmethod
    def generate_role_recommendations(
        resume_data: Dict,
        job_data: Dict,
        match_score: float
    ) -> List[Dict]:
        """Generate alternative job role recommendations"""
        recommendations = []
        
        if match_score >= 80:
            recommendations.append({
                "recommendation_type": "role_recommendation",
                "title": "Perfect fit for current role",
                "description": f"Your profile is an excellent match (Score: {match_score:.0f}/100) for the target position.",
                "priority": "high",
                "action": "Apply immediately - high success probability"
            })
        elif match_score >= 60:
            recommendations.append({
                "recommendation_type": "role_recommendation",
                "title": "Consider related roles",
                "description": f"With your current skills (Match Score: {match_score:.0f}/100), consider related roles that value your expertise.",
                "priority": "medium",
                "action": "Explore similar positions with slightly lower requirements"
            })
        else:
            recommendations.append({
                "recommendation_type": "role_recommendation",
                "title": "Develop skills for target role",
                "description": f"Current match score is {match_score:.0f}/100. Focus on skill development for this role.",
                "priority": "high",
                "action": "Create a learning plan to bridge the skill gap"
            })
        
        return recommendations
    
    @staticmethod
    def generate_experience_recommendations(
        resume_data: Dict,
        job_data: Dict
    ) -> List[Dict]:
        """Generate experience-related recommendations"""
        recommendations = []
        
        resume_years = resume_data.get("years_of_experience", 0)
        required_years = job_data.get("years_required", 0)
        
        if required_years and resume_years < required_years:
            gap = required_years - resume_years
            recommendations.append({
                "recommendation_type": "experience_improvement",
                "title": f"Build {gap:.0f} more years of experience",
                "description": f"The role requires {required_years:.0f} years; you have {resume_years:.0f}. Gain more relevant experience.",
                "priority": "high",
                "impact": "high",
                "action": f"Seek opportunities to gain {gap:.0f} more years of relevant experience"
            })
        
        return recommendations
    
    @staticmethod
    def generate_all_recommendations(
        resume_data: Dict,
        job_data: Dict,
        match_scores: Dict
    ) -> List[Dict]:
        """
        Generate all recommendations
        
        Returns:
            List of recommendation dictionaries
        """
        try:
            recommendations = []
            
            # Missing skills recommendations
            missing_skills = match_scores.get("missing_skills", [])
            if missing_skills:
                recommendations.extend(
                    RecommendationService.generate_missing_skill_recommendations(
                        missing_skills,
                        job_data
                    )
                )
            
            # ATS recommendations
            resume_text = resume_data.get("full_text", "")
            if resume_text:
                recommendations.extend(
                    RecommendationService.generate_ats_recommendations(resume_text)
                )
            
            # Role recommendations
            match_score = match_scores.get("match_score", 0)
            recommendations.extend(
                RecommendationService.generate_role_recommendations(
                    resume_data,
                    job_data,
                    match_score
                )
            )
            
            # Experience recommendations
            recommendations.extend(
                RecommendationService.generate_experience_recommendations(
                    resume_data,
                    job_data
                )
            )
            
            # Sort by priority
            priority_order = {"high": 0, "medium": 1, "low": 2}
            recommendations.sort(
                key=lambda r: (priority_order.get(r.get("priority", "low"), 3), -len(r.get("title", "")))
            )
            
            logger.info(f"Generated {len(recommendations)} recommendations")
            return recommendations
            
        except Exception as e:
            logger.error(f"Failed to generate recommendations: {e}", exc_info=True)
            raise
