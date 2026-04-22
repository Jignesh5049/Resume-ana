"""
Skill extraction component
"""

import re
import logging
from typing import List, Dict
from app.utils.constants import TECHNICAL_SKILLS, SOFT_SKILLS

logger = logging.getLogger(__name__)


class SkillExtractor:
    """Extract and normalize skills from text"""
    
    def __init__(self):
        """Initialize skill extractor"""
        self.technical_skills = TECHNICAL_SKILLS
        self.soft_skills = SOFT_SKILLS
        self.all_skills = {**self.technical_skills, **self.soft_skills}
    
    def extract(self, text: str) -> List[Dict]:
        """
        Extract skills from text
        
        Args:
            text: Text to extract skills from
        
        Returns:
            List of extracted skills with metadata
        """
        skills = []
        text_lower = text.lower()
        
        for skill_name, aliases in self.all_skills.items():
            for alias in aliases:
                pattern = rf'\b{re.escape(alias)}\b'
                if re.search(pattern, text_lower):
                    # Determine skill type
                    skill_type = "technical" if skill_name in self.technical_skills else "soft"
                    
                    skills.append({
                        "skill": skill_name,
                        "type": skill_type,
                        "alias_found": alias,
                        "confidence": 0.9
                    })
                    break  # Don't count same skill multiple times
        
        return skills
    
    def extract_and_normalize(self, text: str) -> List[str]:
        """
        Extract and normalize skills, returning unique normalized names
        
        Args:
            text: Text to extract from
        
        Returns:
            List of normalized skill names
        """
        extracted = self.extract(text)
        return list(set(skill["skill"] for skill in extracted))
