"""
Resume section detection component
"""

import re
import logging
from typing import Dict, List

logger = logging.getLogger(__name__)


class SectionDetector:
    """Detect and extract resume sections"""
    
    SECTION_KEYWORDS = {
        "contact": ["contact", "personal info", "header"],
        "summary": ["summary", "objective", "professional summary", "about"],
        "experience": ["experience", "work experience", "employment", "professional experience"],
        "education": ["education", "academic", "degree", "university", "college"],
        "skills": ["skills", "technical skills", "competencies", "expertise"],
        "certifications": ["certifications", "certificates", "licenses", "credentials"],
        "projects": ["projects", "personal projects", "portfolio"],
        "languages": ["languages", "language"],
    }
    
    def detect(self, text: str) -> Dict[str, List[str]]:
        """
        Detect sections in resume text
        
        Args:
            text: Full resume text
        
        Returns:
            Dict mapping section names to content
        """
        sections = {}
        text_lines = text.split('\n')
        
        for section_name, keywords in self.SECTION_KEYWORDS.items():
            for i, line in enumerate(text_lines):
                line_lower = line.lower()
                for keyword in keywords:
                    if re.search(rf'\b{keyword}\b', line_lower):
                        # Extract content after this header
                        section_content = self._extract_section_content(text_lines, i)
                        sections[section_name] = section_content
                        break
        
        return sections
    
    @staticmethod
    def _extract_section_content(lines: List[str], start_idx: int, max_lines: int = 50) -> List[str]:
        """Extract content following a section header"""
        content = []
        for i in range(start_idx + 1, min(start_idx + max_lines + 1, len(lines))):
            line = lines[i].strip()
            # Stop at next header (line with keywords indicating a new section)
            if any(keyword in line.lower() for section_kw in ["contact", "summary", "experience", "education", "skills", "certifications", "projects", "languages"]):
                break
            if line:
                content.append(line)
        
        return content
