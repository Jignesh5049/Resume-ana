"""
API Routes - Main endpoint definitions
"""

from fastapi import APIRouter, UploadFile, File, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse, JSONResponse
import uuid
import os
from datetime import datetime
from typing import Optional

from app.models.schemas import (
    UploadResponse, AnalysisResult, RecommendationResponse,
    StatusEnum, ScoreBreakdown
)
from app.services.file_service import FileUploadService
from app.services.resume_parser_service import ResumeParserService
from app.services.job_parser_service import JobDescParserService
from app.services.matching_service import MatchingService
from app.services.recommendation_service import RecommendationService
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

router = APIRouter()

# In-memory storage (replace with database in production)
analyses_db = {}


@router.post("/upload", response_model=UploadResponse)
async def upload_files(
    resume: UploadFile = File(...),
    job_description: UploadFile = File(...),
    job_title: Optional[str] = None,
):
    """
    Upload resume and job description files for analysis
    
    Returns:
        Analysis ID and status
    """
    try:
        # Validate file uploads
        if not resume or not job_description:
            raise HTTPException(status_code=400, detail="Both resume and job description are required")
        
        # Initialize file service
        FileUploadService.initialize()
        
        # Read file contents
        resume_content = await resume.read()
        job_desc_content = await job_description.read()
        
        # Save files
        resume_success, resume_path, resume_error = await FileUploadService.save_file(
            resume_content, resume.filename
        )
        if not resume_success:
            raise HTTPException(status_code=400, detail=resume_error)
        
        job_desc_success, job_desc_path, job_desc_error = await FileUploadService.save_file(
            job_desc_content, job_description.filename
        )
        if not job_desc_success:
            raise HTTPException(status_code=400, detail=job_desc_error)
        
        # Create analysis record
        analysis_id = str(uuid.uuid4())
        
        analyses_db[analysis_id] = {
            "id": analysis_id,
            "status": StatusEnum.PENDING,
            "resume_file_path": resume_path,
            "job_description_file_path": job_desc_path,
            "job_title": job_title,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        }
        
        logger.info(f"Analysis created: {analysis_id}")
        
        return UploadResponse(
            analysis_id=analysis_id,
            status=StatusEnum.PENDING,
            message="Files uploaded successfully. Processing will start shortly.",
            created_at=datetime.utcnow()
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"File upload error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@router.post("/analyze/{analysis_id}")
async def analyze(
    analysis_id: str,
    background_tasks: BackgroundTasks
):
    """
    Trigger analysis for uploaded files
    
    Returns:
        Analysis status
    """
    try:
        if analysis_id not in analyses_db:
            raise HTTPException(status_code=404, detail="Analysis not found")
        
        analysis = analyses_db[analysis_id]
        
        # Mark as processing
        analysis["status"] = StatusEnum.PROCESSING
        analysis["updated_at"] = datetime.utcnow()
        
        # Start processing in background
        background_tasks.add_task(_perform_analysis, analysis_id)
        
        return {
            "analysis_id": analysis_id,
            "status": StatusEnum.PROCESSING,
            "message": "Analysis started"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Analysis trigger error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/results/{analysis_id}", response_model=AnalysisResult)
async def get_results(analysis_id: str):
    """
    Get analysis results
    
    Returns:
        Complete analysis results with scores
    """
    try:
        if analysis_id not in analyses_db:
            raise HTTPException(status_code=404, detail="Analysis not found")
        
        analysis = analyses_db[analysis_id]
        
        if analysis["status"] == StatusEnum.PENDING or analysis["status"] == StatusEnum.PROCESSING:
            raise HTTPException(status_code=202, detail="Analysis still processing")
        
        if analysis["status"] == StatusEnum.FAILED:
            raise HTTPException(status_code=400, detail=f"Analysis failed: {analysis.get('error')}")
        
        # Build response
        return AnalysisResult(
            analysis_id=analysis_id,
            status=analysis["status"],
            match_score=analysis.get("match_score", 0),
            score_breakdown=ScoreBreakdown(
                skill_overlap_score=analysis.get("skill_overlap_score", 0),
                experience_relevance_score=analysis.get("experience_relevance_score", 0),
                semantic_similarity_score=analysis.get("semantic_similarity_score", 0),
                ats_keyword_score=analysis.get("ats_keyword_score", 0),
            ),
            matched_skills=analysis.get("matched_skills", []),
            missing_skills=analysis.get("missing_skills", []),
            years_of_experience=analysis.get("years_of_experience"),
            experience_level=analysis.get("experience_level"),
            ats_score=analysis.get("ats_score", 0),
            created_at=analysis["created_at"],
            updated_at=analysis["updated_at"],
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Result retrieval error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/recommendations/{analysis_id}", response_model=RecommendationResponse)
async def get_recommendations(analysis_id: str):
    """
    Get improvement recommendations for analysis
    
    Returns:
        List of recommendations
    """
    try:
        if analysis_id not in analyses_db:
            raise HTTPException(status_code=404, detail="Analysis not found")
        
        analysis = analyses_db[analysis_id]
        
        if analysis["status"] != StatusEnum.COMPLETED:
            raise HTTPException(status_code=202, detail="Analysis not yet completed")
        
        recommendations = analysis.get("recommendations", [])
        
        return RecommendationResponse(
            analysis_id=analysis_id,
            recommendations=recommendations,
            total_recommendations=len(recommendations)
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Recommendation retrieval error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/list")
async def list_analyses():
    """
    List all analyses
    
    Returns:
        List of analysis summaries
    """
    try:
        analyses = []
        for analysis_id, analysis in analyses_db.items():
            analyses.append({
                "analysis_id": analysis_id,
                "status": analysis["status"],
                "job_title": analysis.get("job_title"),
                "match_score": analysis.get("match_score"),
                "created_at": analysis["created_at"],
            })
        
        return {
            "analyses": analyses,
            "total": len(analyses),
        }
        
    except Exception as e:
        logger.error(f"List error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{analysis_id}")
async def delete_analysis(analysis_id: str):
    """
    Delete analysis and associated files
    
    Returns:
        Deletion status
    """
    try:
        if analysis_id not in analyses_db:
            raise HTTPException(status_code=404, detail="Analysis not found")
        
        analysis = analyses_db[analysis_id]
        
        # Delete files
        if resume_path := analysis.get("resume_file_path"):
            FileUploadService.delete_file(resume_path)
        
        if job_desc_path := analysis.get("job_description_file_path"):
            FileUploadService.delete_file(job_desc_path)
        
        # Delete from database
        del analyses_db[analysis_id]
        
        logger.info(f"Analysis deleted: {analysis_id}")
        
        return {
            "message": "Analysis deleted successfully",
            "analysis_id": analysis_id
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Delete error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


async def _perform_analysis(analysis_id: str):
    """
    Background task: Perform complete analysis
    """
    try:
        analysis = analyses_db[analysis_id]
        
        logger.info(f"Starting analysis: {analysis_id}")
        
        # Parse resume
        resume_success, resume_data, resume_error = ResumeParserService.parse_resume(
            analysis["resume_file_path"]
        )
        if not resume_success:
            raise Exception(f"Resume parsing failed: {resume_error}")
        
        # Parse job description
        job_success, job_data, job_error = JobDescParserService.parse_job_description(
            analysis["job_description_file_path"]
        )
        if not job_success:
            raise Exception(f"Job description parsing failed: {job_error}")
        
        # Extract additional metrics
        resume_text = resume_data.get("full_text", "")
        from app.services.nlp_service import NLPService
        resume_skills = NLPService.extract_skills(resume_text) if hasattr(NLPService, 'extract_skills') else []
        resume_skills = [s["skill"] if isinstance(s, dict) else s for s in resume_skills]
        
        # Compute match scores
        match_scores = MatchingService.compute_match_score(
            {**resume_data, "skills": resume_skills},
            job_data
        )
        
        # Generate recommendations
        recommendations = RecommendationService.generate_all_recommendations(
            {**resume_data, "skills": resume_skills},
            job_data,
            match_scores
        )
        
        # Update analysis record
        analysis["status"] = StatusEnum.COMPLETED
        analysis["match_score"] = match_scores["match_score"]
        analysis["skill_overlap_score"] = match_scores["skill_overlap_score"]
        analysis["experience_relevance_score"] = match_scores["experience_relevance_score"]
        analysis["semantic_similarity_score"] = match_scores["semantic_similarity_score"]
        analysis["ats_keyword_score"] = match_scores["ats_keyword_score"]
        analysis["ats_score"] = match_scores.get("ats_keyword_score", 0)
        analysis["matched_skills"] = match_scores.get("matched_skills", [])
        analysis["missing_skills"] = match_scores.get("missing_skills", [])
        analysis["recommendations"] = recommendations
        analysis["resume_data"] = resume_data
        analysis["job_data"] = job_data
        analysis["updated_at"] = datetime.utcnow()
        
        logger.info(f"Analysis completed: {analysis_id} with score {match_scores['match_score']}")
        
    except Exception as e:
        logger.error(f"Analysis error for {analysis_id}: {e}", exc_info=True)
        analysis["status"] = StatusEnum.FAILED
        analysis["error"] = str(e)
        analysis["updated_at"] = datetime.utcnow()
