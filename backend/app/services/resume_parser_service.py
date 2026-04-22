"""
Resume parser service
"""

import re
from typing import Dict, List, Optional, Tuple
from app.utils.logger import setup_logger
from app.utils.constants import RESUME_SECTIONS, EXPERIENCE_LEVELS
import pdfplumber
from docx import Document

logger = setup_logger(__name__)


class ResumeParserService:
    """Parse resume files and extract structured data"""
    
    @staticmethod
    def extract_text_from_pdf(filepath: str) -> Tuple[bool, Optional[str], Optional[str]]:
        """Extract text from PDF file"""
        try:
            text = ""
            with pdfplumber.open(filepath) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
            
            if not text:
                return False, None, "Could not extract text from PDF"
            
            logger.info(f"Successfully extracted text from PDF: {len(text)} chars")
            return True, text, None
            
        except Exception as e:
            error = f"Failed to extract text from PDF: {str(e)}"
            logger.error(error, exc_info=True)
            return False, None, error
    
    @staticmethod
    def extract_text_from_docx(filepath: str) -> Tuple[bool, Optional[str], Optional[str]]:
        """Extract text from DOCX file"""
        try:
            doc = Document(filepath)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            
            if not text:
                return False, None, "Could not extract text from DOCX"
            
            logger.info(f"Successfully extracted text from DOCX: {len(text)} chars")
            return True, text, None
            
        except Exception as e:
            error = f"Failed to extract text from DOCX: {str(e)}"
            logger.error(error, exc_info=True)
            return False, None, error
    
    @staticmethod
    def extract_text_from_txt(filepath: str) -> Tuple[bool, Optional[str], Optional[str]]:
        """Extract text from TXT file"""
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()
            
            if not text:
                return False, None, "Text file is empty"
            
            logger.info(f"Successfully read TXT file: {len(text)} chars")
            return True, text, None
            
        except Exception as e:
            error = f"Failed to read TXT file: {str(e)}"
            logger.error(error, exc_info=True)
            return False, None, error
    
    @staticmethod
    def extract_text(filepath: str) -> Tuple[bool, Optional[str], Optional[str]]:
        """Extract text from file (auto-detect format)"""
        file_ext = filepath.split('.')[-1].lower()
        
        if file_ext == "pdf":
            return ResumeParserService.extract_text_from_pdf(filepath)
        elif file_ext == "docx":
            return ResumeParserService.extract_text_from_docx(filepath)
        elif file_ext == "txt":
            return ResumeParserService.extract_text_from_txt(filepath)
        else:
            return False, None, f"Unsupported file format: {file_ext}"
    
    @staticmethod
    def extract_email(text: str) -> Optional[str]:
        """Extract email address"""
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        matches = re.findall(pattern, text)
        return matches[0] if matches else None
    
    @staticmethod
    def extract_phone(text: str) -> Optional[str]:
        """Extract phone number"""
        pattern = r'(\+?1?)[-.\s]?\(?(\d{3})\)?[-.\s]?(\d{3})[-.\s]?(\d{4})'
        matches = re.findall(pattern, text)
        return ''.join(matches[0]) if matches else None
    
    @staticmethod
    def extract_name(text: str) -> Optional[str]:
        """Extract name (typically first line or near email)"""
        lines = text.split('\n')
        for line in lines[:5]:  # Check first 5 lines
            line = line.strip()
            if line and len(line) < 100 and not any(c.isdigit() for c in line):
                # Likely a name if no digits and reasonable length
                if '@' not in line and 'http' not in line:
                    return line
        return None
    
    @staticmethod
    def detect_sections(text: str) -> Dict[str, str]:
        """Detect resume sections"""
        text_lower = text.lower()
        sections = {}
        
        for section_type, keywords in RESUME_SECTIONS.items():
            for keyword in keywords:
                pattern = rf'{keyword}\s*:?'
                if re.search(pattern, text_lower):
                    sections[section_type] = keyword
                    break
        
        return sections
    
    @staticmethod
    def extract_experience_entries(text: str) -> List[Dict]:
        """Extract work experience entries"""
        entries = []
        
        # Look for patterns like "Job Title at Company" or "Company | Job Title"
        patterns = [
            r'(.+?)\s+at\s+(.+?)(?:\n|$)',
            r'(.+?)\s*\|\s*(.+?)(?:\n|$)',
        ]
        
        for pattern in patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                entry = {
                    "title": match.group(1).strip(),
                    "company": match.group(2).strip(),
                }
                entries.append(entry)
        
        return entries[:10]  # Limit to 10 entries
    
    @staticmethod
    def extract_education_entries(text: str) -> List[Dict]:
        """Extract education entries"""
        entries = []
        
        # Look for degree patterns
        degree_pattern = r'(Bachelor|Master|Ph\.?D|Associate|Diploma|B\.?[AS]|M\.?[A|S]|MBA)'
        matches = re.finditer(degree_pattern, text, re.IGNORECASE)
        
        for match in matches:
            start = max(0, match.start() - 100)
            end = min(len(text), match.end() + 100)
            context = text[start:end]
            
            entries.append({
                "degree": match.group(1),
                "context": context,
            })
        
        return entries[:5]  # Limit to 5 entries
    
    @staticmethod
    def parse_resume(
        filepath: str,
        full_text: Optional[str] = None
    ) -> Tuple[bool, Optional[Dict], Optional[str]]:
        """
        Parse resume and extract structured data
        
        Returns:
            Tuple[success: bool, data: Optional[Dict], error: Optional[str]]
        """
        try:
            # Extract text if not provided
            if not full_text:
                success, full_text, error = ResumeParserService.extract_text(filepath)
                if not success:
                    return False, None, error
            
            # Extract fields
            data = {
                "full_text": full_text,
                "name": ResumeParserService.extract_name(full_text),
                "email": ResumeParserService.extract_email(full_text),
                "phone": ResumeParserService.extract_phone(full_text),
                "sections": ResumeParserService.detect_sections(full_text),
                "experience_entries": ResumeParserService.extract_experience_entries(full_text),
                "education_entries": ResumeParserService.extract_education_entries(full_text),
            }
            
            logger.info(f"Successfully parsed resume")
            return True, data, None
            
        except Exception as e:
            error = f"Failed to parse resume: {str(e)}"
            logger.error(error, exc_info=True)
            return False, None, error
