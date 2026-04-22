"""
SQLAlchemy database models
"""

from sqlalchemy import Column, String, Float, DateTime, Text, JSON, ForeignKey, Integer, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

Base = declarative_base()


class Analysis(Base):
    """Analysis records"""
    __tablename__ = "analyses"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(255), nullable=True)
    status = Column(String(50), default="pending")
    
    # File paths
    resume_file_path = Column(String(500), nullable=True)
    job_desc_file_path = Column(String(500), nullable=True)
    
    # Extracted data
    resume_text = Column(Text, nullable=True)
    job_description_text = Column(Text, nullable=True)
    
    # Scores
    match_score = Column(Float, nullable=True)
    skill_overlap_score = Column(Float, nullable=True)
    experience_relevance_score = Column(Float, nullable=True)
    semantic_similarity_score = Column(Float, nullable=True)
    ats_keyword_score = Column(Float, nullable=True)
    ats_score = Column(Float, nullable=True)
    
    # Extracted information
    job_title = Column(String(255), nullable=True)
    job_level = Column(String(100), nullable=True)
    experience_level = Column(String(100), nullable=True)
    years_of_experience = Column(Float, nullable=True)
    
    # Data
    matched_skills = Column(JSON, nullable=True)
    missing_skills = Column(JSON, nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    recommendations = relationship("Recommendation", back_populates="analysis", cascade="all, delete-orphan")


class Resume(Base):
    """Resume data storage"""
    __tablename__ = "resumes"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    analysis_id = Column(String(36), ForeignKey("analyses.id"), nullable=False)
    
    full_text = Column(Text)
    name = Column(String(255), nullable=True)
    email = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    summary = Column(Text, nullable=True)
    
    experience_entries = Column(JSON, nullable=True)
    education_entries = Column(JSON, nullable=True)
    skills = Column(JSON, nullable=True)
    certifications = Column(JSON, nullable=True)
    languages = Column(JSON, nullable=True)
    projects = Column(JSON, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)


class JobDescription(Base):
    """Job description data storage"""
    __tablename__ = "job_descriptions"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    analysis_id = Column(String(36), ForeignKey("analyses.id"), nullable=False)
    
    full_text = Column(Text)
    title = Column(String(255), nullable=True)
    company = Column(String(255), nullable=True)
    level = Column(String(100), nullable=True)
    
    required_skills = Column(JSON, nullable=True)
    preferred_skills = Column(JSON, nullable=True)
    years_required = Column(Float, nullable=True)
    responsibilities = Column(JSON, nullable=True)
    qualifications = Column(JSON, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)


class Skill(Base):
    """Skill inventory"""
    __tablename__ = "skills"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    skill_name = Column(String(255), unique=True, nullable=False)
    skill_category = Column(String(100), nullable=True)
    synonyms = Column(JSON, nullable=True)
    is_technical = Column(Boolean, default=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)


class Recommendation(Base):
    """Recommendations"""
    __tablename__ = "recommendations"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    analysis_id = Column(String(36), ForeignKey("analyses.id"), nullable=False)
    
    recommendation_type = Column(String(100), nullable=False)  # missing_skill, ats_improvement, role_recommendation
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=False)
    priority = Column(String(50), nullable=False)  # high, medium, low
    impact = Column(String(100), nullable=True)
    action = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    analysis = relationship("Analysis", back_populates="recommendations")


class Report(Base):
    """Generated reports"""
    __tablename__ = "reports"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    analysis_id = Column(String(36), ForeignKey("analyses.id"), nullable=False)
    
    file_path = Column(String(500), nullable=True)
    file_format = Column(String(20), nullable=False)  # pdf, html
    file_size = Column(Integer, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
