# AI Resume Analyzer & Job Match Score Generator - System Architecture

## System Overview

The AI Resume Analyzer & Job Match Score Generator is a production-ready system that:
- Ingests resumes (PDF, DOCX, TXT) and job descriptions
- Extracts skills and experience using NLP
- Computes a semantic job-match score (0–100)
- Generates targeted improvement recommendations
- Provides visual reporting and ATS compliance suggestions

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                         FRONTEND (React)                            │
│  ┌─────────────────┐  ┌──────────────────┐  ┌─────────────────┐   │
│  │ Upload Resume   │  │ Upload Job Desc  │  │ View Results    │   │
│  │ & Job Desc      │  │ & Select Target  │  │ & Reports       │   │
│  └────────┬────────┘  └────────┬─────────┘  └────────┬────────┘   │
│           │                    │                     │              │
└───────────┼────────────────────┼─────────────────────┼──────────────┘
            │                    │                     │
     API Call / Upload Files     │                Get Results
            │                    │                     │
┌───────────┴────────────────────┴─────────────────────┴──────────────┐
│                      FastAPI Backend Server                          │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                      API Routes                              │  │
│  │  POST /api/upload         - Upload resume & job desc        │  │
│  │  POST /api/analyze        - Trigger analysis pipeline       │  │
│  │  GET  /api/results/{id}   - Get match score & details      │  │
│  │  GET  /api/report/{id}    - Generate PDF report            │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                   Core Services                              │  │
│  │  • FileUploadService  - Handle file uploads & validation   │  │
│  │  • ResumeParserService - Extract text from PDFs/DOCX/TXT   │  │
│  │  • JobDescParserService - Parse job descriptions           │  │
│  │  • MatchingService - Compute job match scores              │  │
│  │  • RecommendationService - Generate improvement tips       │  │
│  │  • ReportService - Generate PDF reports                    │  │
│  └──────────────────────────────────────────────────────────────┘  │
└───────────┬────────────────────────────────────────────────────────┘
            │
            │ calls
            │
┌───────────┴────────────────────────────────────────────────────────┐
│                    NLP Pipeline (Python)                            │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                  Preprocessing                               │  │
│  │  • Text normalization (lowercase, punctuation removal)       │  │
│  │  • Tokenization (spaCy)                                      │  │
│  │  • Stop word removal                                         │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                    ▼                                 │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │              Section Detection & Extraction                  │  │
│  │  • Skills section detection (regex + NER)                   │  │
│  │  • Experience section parsing (chronological)                │  │
│  │  • Education extraction                                      │  │
│  │  • Certifications & projects                                 │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                    ▼                                 │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │              Skill Extraction & Normalization                │  │
│  │  • Named Entity Recognition (spaCy)                          │  │
│  │  • Skill matching against database                           │  │
│  │  • Skill normalization (synonyms, aliases)                   │  │
│  │  • Skill categorization (technical, soft, domain-specific)   │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                    ▼                                 │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │           Semantic Embeddings & Similarity                   │  │
│  │  • SentenceTransformers (sentence-level embeddings)          │  │
│  │  • Cosine similarity matching                                │  │
│  │  • Job requirement vs resume capability mapping              │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                    ▼                                 │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │              Match Score Computation                         │  │
│  │  • Skill overlap score (30%)                                 │  │
│  │  • Experience relevance score (40%)                          │  │
│  │  • Semantic similarity score (20%)                           │  │
│  │  • ATS keyword density (10%)                                 │  │
│  │  Final Score = weighted sum (0-100)                          │  │
│  └──────────────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────────┐
│              Database (PostgreSQL)                                  │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ Tables:                                                      │  │
│  │ • analyses - Stores analysis requests & results             │  │
│  │ • resumes - Extracted resume data                           │  │
│  │ • skills - Skill inventory & mappings                       │  │
│  │ • job_descriptions - Parsed job requirements                │  │
│  │ • recommendations - Generated improvement suggestions       │  │
│  └──────────────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────────────┘
```

## Technology Stack

### Backend
- **Framework**: FastAPI (Python 3.9+)
- **Database**: PostgreSQL (for production), SQLite (for development)
- **ORM**: SQLAlchemy
- **Async**: asyncio, aiofiles

### NLP & ML
- **spaCy**: Tokenization, NER, linguistic processing
- **SentenceTransformers**: Semantic embeddings (all-MiniLM-L6-v2)
- **scikit-learn**: Similarity metrics, scoring algorithms
- **NLTK**: Stop words, lemmatization fallback
- **pdfplumber/pypdf2**: PDF text extraction
- **python-docx**: DOCX file parsing

### Frontend
- **Framework**: React (TypeScript)
- **UI Library**: Material-UI (MUI)
- **Charts**: Chart.js / Recharts
- **File Upload**: react-dropzone
- **HTTP Client**: axios

### DevOps
- **Containerization**: Docker
- **Orchestration**: Docker Compose
- **CI/CD Ready**: GitHub Actions compatible

## Data Flow

### Resume Upload & Analysis Flow
1. User uploads resume (PDF/DOCX/TXT) and job description via React frontend
2. FastAPI receives files, validates format/size
3. Backend extracts text using pdfplumber/python-docx
4. Text sent to NLP pipeline for processing:
   - Preprocessing & tokenization
   - Section detection (skills, experience, education)
   - Skill extraction & normalization
5. Job description parsed similarly
6. Matching engine computes:
   - Skill overlap score
   - Experience relevance
   - Semantic similarity
   - Final match score (0-100)
7. Recommendations engine generates:
   - Missing skills to acquire
   - ATS keyword suggestions
   - Similar job role recommendations
8. Results stored in database
9. Frontend displays score breakdown, recommendations, and visual charts
10. PDF report generated on demand

## Module Breakdown

### Backend Modules

#### `/backend/app/api/`
- `routes.py` - Main FastAPI route handlers
- `dependencies.py` - Dependency injection, authentication
- `schemas.py` - Pydantic models for requests/responses

#### `/backend/app/services/`
- `file_service.py` - File upload, storage, retrieval
- `resume_parser_service.py` - Resume text extraction & processing
- `job_parser_service.py` - Job description parsing
- `matching_service.py` - Match score computation
- `recommendation_service.py` - Generate recommendations
- `report_service.py` - PDF report generation

#### `/backend/app/models/`
- `database.py` - SQLAlchemy models
- `schemas.py` - Pydantic schemas for API

#### `/backend/app/utils/`
- `config.py` - Configuration management
- `logger.py` - Logging setup
- `file_handlers.py` - File I/O helpers
- `constants.py` - Global constants

### NLP Pipeline Modules

#### `/nlp_pipeline/processors/`
- `preprocessor.py` - Text normalization, tokenization
- `section_detector.py` - Identify resume sections
- `skill_extractor.py` - Extract & normalize skills
- `embedding_generator.py` - Generate semantic embeddings
- `scorer.py` - Compute match scores
- `recommender.py` - Generate recommendations

#### `/nlp_pipeline/models/`
- `embeddings.py` - Load & cache SentenceTransformers
- `skill_database.py` - Skill inventory & synonyms
- `scoring_rules.py` - Scoring algorithms

### Frontend Modules

#### `/frontend/src/pages/`
- `AnalysisPage.tsx` - Main analysis interface
- `ResultsPage.tsx` - Results & score display
- `ReportPage.tsx` - PDF report view

#### `/frontend/src/components/`
- `ResumeUpload.tsx` - Resume upload component
- `JobDescUpload.tsx` - Job description upload
- `ScoreVisualization.tsx` - Score breakdown charts
- `RecommendationsList.tsx` - Recommendations display
- `Header.tsx`, `Footer.tsx` - Layout components

## Database Schema

### Analyses Table
```sql
CREATE TABLE analyses (
  id UUID PRIMARY KEY,
  user_id VARCHAR(255),
  status VARCHAR(50),
  resume_text TEXT,
  job_description_text TEXT,
  match_score FLOAT,
  skill_overlap_score FLOAT,
  experience_relevance_score FLOAT,
  semantic_similarity_score FLOAT,
  ats_keyword_score FLOAT,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
);
```

### Recommendations Table
```sql
CREATE TABLE recommendations (
  id UUID PRIMARY KEY,
  analysis_id UUID FOREIGN KEY,
  recommendation_type VARCHAR(100),
  recommendation_text TEXT,
  priority INT,
  created_at TIMESTAMP
);
```

### Skills Table
```sql
CREATE TABLE skills (
  id UUID PRIMARY KEY,
  skill_name VARCHAR(255) UNIQUE,
  skill_category VARCHAR(100),
  synonyms TEXT[],
  created_at TIMESTAMP
);
```

## API Specification

### Endpoints

#### 1. Upload Files
```
POST /api/v1/upload
Content-Type: multipart/form-data

Request:
  - resume (file): PDF/DOCX/TXT resume
  - job_description (file): Text file with job description
  - job_title (string): Optional job title

Response:
  {
    "analysis_id": "uuid",
    "status": "processing",
    "message": "Files uploaded successfully"
  }
```

#### 2. Get Analysis Results
```
GET /api/v1/results/{analysis_id}

Response:
  {
    "analysis_id": "uuid",
    "match_score": 78,
    "score_breakdown": {
      "skill_overlap": 80,
      "experience_relevance": 75,
      "semantic_similarity": 72,
      "ats_keywords": 85
    },
    "matched_skills": ["Python", "FastAPI", "NLP"],
    "missing_skills": ["Kubernetes", "AWS"],
    "recommendations": [...]
  }
```

#### 3. Get Recommendations
```
GET /api/v1/recommendations/{analysis_id}

Response:
  {
    "missing_skills": [
      {"skill": "Kubernetes", "priority": "high", "reason": "..."},
      ...
    ],
    "ats_improvements": [
      {"suggestion": "Add 'Full Stack Developer' keyword", "impact": "medium"},
      ...
    ],
    "role_recommendations": [
      {"role": "Backend Engineer", "match_score": 82, "company": "..."},
      ...
    ]
  }
```

#### 4. Generate Report
```
GET /api/v1/report/{analysis_id}?format=pdf

Response: PDF binary (Content-Type: application/pdf)
```

## Scoring Algorithm

The match score is computed as a weighted combination:

```
Final Score = (
  0.30 * Skill_Overlap_Score +
  0.40 * Experience_Relevance_Score +
  0.20 * Semantic_Similarity_Score +
  0.10 * ATS_Keyword_Score
) * 100
```

### Skill Overlap Score
- Exact matches: 100% weight
- Synonym matches: 80% weight
- Related skills: 60% weight
- Score = matched_weight / total_required * 100

### Experience Relevance Score
- Years of experience matching job requirements
- Role alignment (similar titles/levels)
- Industry relevance
- Score = (matched_experience / required_experience) * 100 (capped at 100)

### Semantic Similarity Score
- Embed resume and job description
- Compute cosine similarity between sections
- Score = similarity * 100

### ATS Keyword Score
- Count important keywords found in resume
- Check formatting compatibility
- Score = (found_keywords / important_keywords) * 100

## Deployment

### Docker Deployment
```bash
docker-compose up --build
```

### Environment Variables
```
DATABASE_URL=postgresql://user:password@localhost/resume_analyzer
UPLOAD_DIR=/tmp/uploads
MAX_FILE_SIZE=50MB
CORS_ORIGINS=http://localhost:3000
ENVIRONMENT=production
```

## Testing Strategy

### Unit Tests
- Resume text extraction accuracy (>85%)
- Skill extraction validation
- Score computation correctness
- Recommendation generation logic

### Integration Tests
- End-to-end analysis flow
- Database operations
- API endpoint functionality
- File handling edge cases

### E2E Tests
- Full user workflow (upload, analyze, view results)
- Report generation
- Frontend interactions

## Performance Targets

- Resume parsing: <3 seconds
- Analysis computation: <5 seconds
- Report generation: <2 seconds
- API response time: <500ms (cached results)
- UI responsiveness: 60 FPS

## Security Considerations

- File upload validation (type, size, content scanning)
- CORS security headers
- Input sanitization
- Database connection pooling
- Rate limiting on API endpoints
- Secure file storage (encrypted at rest)

## Monitoring & Logging

- Structured logging (JSON format)
- Error tracking (Sentry compatible)
- Performance metrics (response times, processing duration)
- Database query monitoring
- Alert thresholds for failures

## Future Enhancements

- Multi-language support
- LinkedIn profile integration
- Real-time job market data
- ML model fine-tuning based on placements
- Browser extension for direct job portal integration
- Mobile app (React Native)
- Advanced ATS optimization
- Salary prediction based on skills/experience
