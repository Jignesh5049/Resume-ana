"""
Job description parser service
"""

import re
from typing import Dict, List, Optional, Tuple
from app.utils.logger import setup_logger

logger = setup_logger(__name__)


class JobDescParserService:
    """Parse job descriptions and extract structured data"""
    
    @staticmethod
    def extract_text_from_file(filepath: str) -> Tuple[bool, Optional[str], Optional[str]]:
        """Extract text from job description file"""
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()
            
            if not text:
                return False, None, "File is empty"
            
            logger.info(f"Successfully read job description: {len(text)} chars")
            return True, text, None
            
        except Exception as e:
            error = f"Failed to read job description file: {str(e)}"
            logger.error(error, exc_info=True)
            return False, None, error
    
    @staticmethod
    def extract_job_title(text: str) -> Optional[str]:
        """Extract job title"""
        lines = text.split('\n')
        for line in lines[:5]:
            line = line.strip()
            if line and len(line) < 100:
                # Job title is typically first non-empty line
                if not any(keyword in line.lower() for keyword in ['description', 'requirements']):
                    return line
        return None
    
    @staticmethod
    def extract_company_name(text: str) -> Optional[str]:
        """Extract company name"""
        patterns = [
            r'(?:at|Company)\s*:?\s*(.+?)(?:\n|$)',
            r'company\s*:?\s*(.+?)(?:\n|$)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return None
    
    @staticmethod
    def extract_job_level(text: str) -> Optional[str]:
        """Extract job level (entry, mid, senior)"""
        text_lower = text.lower()
        
        if any(word in text_lower for word in ['entry', 'junior', 'intern', 'graduate']):
            return "entry"
        elif any(word in text_lower for word in ['senior', 'lead', 'principal', 'architect']):
            return "senior"
        elif any(word in text_lower for word in ['mid', 'intermediate', 'experienced']):
            return "mid"
        
        return "mid"  # Default
    
    @staticmethod
    def extract_skills_from_text(text: str) -> Tuple[List[str], List[str]]:
        """
        Extract required and preferred skills
        
        Returns:
            Tuple[required_skills, preferred_skills]
        """
        required_skills = []
        preferred_skills = []
        
        # Common technical skills to look for
        TECH_SKILLS = [
            'python', 'javascript', 'java', 'c\\+\\+', 'csharp', 'c#',
            'react', 'vue', 'angular', 'nodejs', 'node.js',
            'fastapi', 'django', 'flask', 'express',
            'sql', 'postgresql', 'mysql', 'mongodb',
            'docker', 'kubernetes', 'aws', 'azure', 'gcp',
            'git', 'ci/cd', 'rest api', 'graphql',
            'html', 'css', 'sass', 'typescript',
            'machine learning', 'nlp', 'data science',
            'tensorflow', 'pytorch', 'pandas', 'numpy',
            'linux', 'windows', 'unix',
        ]
        
        text_lower = text.lower()
        
        for skill in TECH_SKILLS:
            if re.search(rf'\b{skill}\b', text_lower):
                # Determine if it's required or preferred
                # Simple heuristic: check context
                match = re.search(rf'(required|mandatory|must have|essential|proficiency|expertise|experience).*?\b{skill}\b', text_lower)
                if match:
                    required_skills.append(skill)
                else:
                    preferred_skills.append(skill)
        
        return required_skills, preferred_skills
    
    @staticmethod
    def extract_years_required(text: str) -> Optional[float]:
        """Extract years of experience required"""
        pattern = r'(\d+)\+?\s*(?:years?|yrs?)\s+(?:of\s+)?(?:experience|exp)'
        matches = re.findall(pattern, text, re.IGNORECASE)
        
        if matches:
            return float(matches[0])
        
        return None
    
    @staticmethod
    def extract_responsibilities(text: str) -> List[str]:
        """Extract job responsibilities"""
        responsibilities = []
        
        # Look for bullet points or numbered items
        lines = text.split('\n')
        for line in lines:
            line = line.strip()
            if line and (line.startswith('•') or line.startswith('-') or 
                        line.startswith('*') or re.match(r'^\d+\.|^\d+\)', line)):
                # Clean up bullet/numbering
                cleaned = re.sub(r'^[•\-*]+\s*|\d+[\.\)]\s*', '', line).strip()
                if cleaned and len(cleaned) > 10:
                    responsibilities.append(cleaned)
        
        return responsibilities[:15]  # Limit to 15
    
    @staticmethod
    def extract_qualifications(text: str) -> List[str]:
        """Extract required qualifications"""
        qualifications = []
        
        # Look for sections like "Qualifications", "Requirements"
        sections = re.split(r'(?:qualifications|requirements|education)\s*:?', text, flags=re.IGNORECASE)
        
        if len(sections) > 1:
            qualification_text = sections[1]
            lines = qualification_text.split('\n')
            
            for line in lines[:20]:  # Limit parsing
                line = line.strip()
                if line and len(line) > 5:
                    # Remove bullets/numbering
                    cleaned = re.sub(r'^[•\-*]+\s*|\d+[\.\)]\s*', '', line).strip()
                    if cleaned and len(cleaned) > 10:
                        qualifications.append(cleaned)
        
        return qualifications[:10]  # Limit to 10
    
    @staticmethod
    def parse_job_description(
        filepath: str,
        full_text: Optional[str] = None
    ) -> Tuple[bool, Optional[Dict], Optional[str]]:
        """
        Parse job description and extract structured data
        
        Returns:
            Tuple[success: bool, data: Optional[Dict], error: Optional[str]]
        """
        try:
            # Extract text if not provided
            if not full_text:
                success, full_text, error = JobDescParserService.extract_text_from_file(filepath)
                if not success:
                    return False, None, error
            
            # Extract fields
            required_skills, preferred_skills = JobDescParserService.extract_skills_from_text(full_text)
            
            data = {
                "full_text": full_text,
                "title": JobDescParserService.extract_job_title(full_text),
                "company": JobDescParserService.extract_company_name(full_text),
                "level": JobDescParserService.extract_job_level(full_text),
                "required_skills": required_skills,
                "preferred_skills": preferred_skills,
                "years_required": JobDescParserService.extract_years_required(full_text),
                "responsibilities": JobDescParserService.extract_responsibilities(full_text),
                "qualifications": JobDescParserService.extract_qualifications(full_text),
            }
            
            logger.info(f"Successfully parsed job description")
            return True, data, None
            
        except Exception as e:
            error = f"Failed to parse job description: {str(e)}"
            logger.error(error, exc_info=True)
            return False, None, error
