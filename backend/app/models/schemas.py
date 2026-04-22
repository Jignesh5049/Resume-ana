"""
Pydantic schemas for API requests and responses
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


class StatusEnum(str, Enum):
    """Analysis status"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class UploadRequest(BaseModel):
    """File upload request"""
    job_title: Optional[str] = Field(None, description="Target job title")
    job_level: Optional[str] = Field(None, description="Target job level (entry, mid, senior)")


class UploadResponse(BaseModel):
    """File upload response"""
    analysis_id: str
    status: StatusEnum
    message: str
    created_at: datetime


class ScoreBreakdown(BaseModel):
    """Score breakdown details"""
    skill_overlap_score: float = Field(..., ge=0, le=100, description="Skill overlap score (0-100)")
    experience_relevance_score: float = Field(..., ge=0, le=100, description="Experience relevance score (0-100)")
    semantic_similarity_score: float = Field(..., ge=0, le=100, description="Semantic similarity score (0-100)")
    ats_keyword_score: float = Field(..., ge=0, le=100, description="ATS keyword score (0-100)")


class SkillMatch(BaseModel):
    """Matched skill with confidence"""
    skill: str
    category: str
    confidence: float = Field(..., ge=0, le=1)
    found_in_resume: bool
    years_of_experience: Optional[float] = None


class AnalysisResult(BaseModel):
    """Complete analysis result"""
    analysis_id: str
    status: StatusEnum
    match_score: float = Field(..., ge=0, le=100, description="Final match score")
    score_breakdown: ScoreBreakdown
    matched_skills: List[str]
    missing_skills: List[str]
    years_of_experience: Optional[float] = None
    experience_level: Optional[str] = None
    ats_score: float = Field(..., ge=0, le=100, description="ATS compatibility score")
    created_at: datetime
    updated_at: datetime


class Recommendation(BaseModel):
    """Individual recommendation"""
    recommendation_type: str  # "missing_skill", "ats_improvement", "role_recommendation"
    title: str
    description: str
    priority: str = Field(..., regex="^(high|medium|low)$")
    impact: str  # Estimated impact on score
    action: Optional[str] = None  # Actionable step


class RecommendationResponse(BaseModel):
    """Recommendations response"""
    analysis_id: str
    recommendations: List[Recommendation]
    total_recommendations: int


class JobRoleRecommendation(BaseModel):
    """Recommended job role"""
    role_title: str
    match_score: float
    reason: str
    required_improvements: List[str]


class ReportGenerationRequest(BaseModel):
    """Report generation request"""
    analysis_id: str
    format: str = Field("pdf", regex="^(pdf|html)$")
    include_recommendations: bool = True


class ErrorResponse(BaseModel):
    """Error response"""
    error: str
    detail: Optional[str] = None
    code: int = Field(..., ge=400, le=599)


class AnalysisListResponse(BaseModel):
    """List of analyses"""
    analyses: List[AnalysisResult]
    total: int
    page: int
    page_size: int


class ResumeData(BaseModel):
    """Extracted resume data"""
    full_text: str
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    summary: Optional[str] = None
    experience_entries: List[Dict[str, Any]] = []
    education_entries: List[Dict[str, Any]] = []
    skills: List[str] = []
    certifications: List[str] = []
    languages: List[str] = []
    projects: List[Dict[str, Any]] = []


class JobDescriptionData(BaseModel):
    """Extracted job description data"""
    full_text: str
    title: Optional[str] = None
    company: Optional[str] = None
    level: Optional[str] = None
    required_skills: List[str] = []
    preferred_skills: List[str] = []
    years_required: Optional[float] = None
    description: Optional[str] = []
    responsibilities: List[str] = []
    qualifications: List[str] = []
