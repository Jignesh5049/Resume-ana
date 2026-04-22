# API Documentation

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

Currently, the API does not require authentication. Authentication/JWT can be added in future versions.

## Response Format

All responses are JSON. Successful responses follow this format:

```json
{
  "data": {},
  "status": "success",
  "message": "Operation completed successfully"
}
```

Error responses:

```json
{
  "error": "Error message",
  "detail": "Detailed error information",
  "code": 400
}
```

## Endpoints

### 1. Health Check

**Endpoint:** `GET /health`

**Description:** Check API health status

**Response:** `200 OK`
```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```

---

### 2. Root Endpoint

**Endpoint:** `GET /`

**Description:** Get API information

**Response:** `200 OK`
```json
{
  "message": "AI Resume Analyzer & Job Match Score Generator",
  "version": "1.0.0",
  "docs": "/docs"
}
```

---

### 3. Upload Files

**Endpoint:** `POST /upload`

**Description:** Upload resume and job description files for analysis

**Headers:**
```
Content-Type: multipart/form-data
```

**Parameters:**

| Name | Type | Required | Description |
|------|------|----------|-------------|
| resume | File | Yes | Resume file (PDF, DOCX, or TXT) |
| job_description | File | Yes | Job description file (TXT or PDF) |
| job_title | String | No | Target job title for reference |

**Example cURL:**
```bash
curl -X POST http://localhost:8000/api/v1/upload \
  -F "resume=@resume.pdf" \
  -F "job_description=@job.txt" \
  -F "job_title=Senior Python Developer"
```

**Response:** `200 OK`
```json
{
  "analysis_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "pending",
  "message": "Files uploaded successfully. Processing will start shortly.",
  "created_at": "2024-01-01T12:00:00"
}
```

**Errors:**
- `400 Bad Request` - Invalid file format or missing required files
- `413 Payload Too Large` - File exceeds 50MB limit
- `500 Internal Server Error` - Server processing error

---

### 4. Trigger Analysis

**Endpoint:** `POST /analyze/{analysis_id}`

**Description:** Manually trigger analysis (normally happens automatically)

**Parameters:**

| Name | Type | Required | Description |
|------|------|----------|-------------|
| analysis_id | String (UUID) | Yes | Analysis ID from upload response |

**Example cURL:**
```bash
curl -X POST http://localhost:8000/api/v1/analyze/550e8400-e29b-41d4-a716-446655440000
```

**Response:** `200 OK`
```json
{
  "analysis_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "processing",
  "message": "Analysis started"
}
```

**Errors:**
- `404 Not Found` - Analysis not found
- `500 Internal Server Error` - Processing error

---

### 5. Get Analysis Results

**Endpoint:** `GET /results/{analysis_id}`

**Description:** Get analysis results and match scores

**Parameters:**

| Name | Type | Required | Description |
|------|------|----------|-------------|
| analysis_id | String (UUID) | Yes | Analysis ID |

**Example cURL:**
```bash
curl http://localhost:8000/api/v1/results/550e8400-e29b-41d4-a716-446655440000
```

**Response:** `200 OK`
```json
{
  "analysis_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "completed",
  "match_score": 78.5,
  "score_breakdown": {
    "skill_overlap_score": 80.0,
    "experience_relevance_score": 75.0,
    "semantic_similarity_score": 72.5,
    "ats_keyword_score": 85.0
  },
  "matched_skills": ["Python", "FastAPI", "PostgreSQL", "Docker"],
  "missing_skills": ["Kubernetes", "AWS", "gRPC"],
  "years_of_experience": 5.0,
  "experience_level": "senior",
  "ats_score": 82.5,
  "created_at": "2024-01-01T12:00:00",
  "updated_at": "2024-01-01T12:05:00"
}
```

**Errors:**
- `202 Accepted` - Analysis still processing
- `404 Not Found` - Analysis not found
- `400 Bad Request` - Analysis failed (error in message)
- `500 Internal Server Error` - Server error

---

### 6. Get Recommendations

**Endpoint:** `GET /recommendations/{analysis_id}`

**Description:** Get personalized improvement recommendations

**Parameters:**

| Name | Type | Required | Description |
|------|------|----------|-------------|
| analysis_id | String (UUID) | Yes | Analysis ID |

**Example cURL:**
```bash
curl http://localhost:8000/api/v1/recommendations/550e8400-e29b-41d4-a716-446655440000
```

**Response:** `200 OK`
```json
{
  "analysis_id": "550e8400-e29b-41d4-a716-446655440000",
  "recommendations": [
    {
      "recommendation_type": "missing_skill",
      "title": "Acquire Kubernetes skill",
      "description": "The job requires Kubernetes expertise. Consider taking courses or working on projects to develop this skill.",
      "priority": "high",
      "skill": "Kubernetes",
      "skill_type": "technical",
      "impact": "high",
      "action": "Learn Kubernetes through online courses, practice projects, or certifications"
    },
    {
      "recommendation_type": "ats_improvement",
      "title": "Enhance with action verbs",
      "description": "Add action verbs like developed, implemented, designed to make your resume more impactful for ATS systems.",
      "priority": "medium",
      "impact": "medium",
      "action": "Replace weak verbs with: developed, implemented, designed, led, managed"
    },
    {
      "recommendation_type": "role_recommendation",
      "title": "Perfect fit for current role",
      "description": "Your profile is an excellent match (Score: 79/100) for the target position.",
      "priority": "high",
      "action": "Apply immediately - high success probability"
    }
  ],
  "total_recommendations": 8
}
```

**Errors:**
- `202 Accepted` - Analysis still processing
- `404 Not Found` - Analysis not found
- `500 Internal Server Error` - Server error

---

### 7. List All Analyses

**Endpoint:** `GET /list`

**Description:** List all uploaded analyses

**Query Parameters:** None

**Example cURL:**
```bash
curl http://localhost:8000/api/v1/list
```

**Response:** `200 OK`
```json
{
  "analyses": [
    {
      "analysis_id": "550e8400-e29b-41d4-a716-446655440000",
      "status": "completed",
      "job_title": "Senior Python Developer",
      "match_score": 78.5,
      "created_at": "2024-01-01T12:00:00"
    },
    {
      "analysis_id": "660e8400-e29b-41d4-a716-446655440001",
      "status": "processing",
      "job_title": "Frontend Engineer",
      "match_score": null,
      "created_at": "2024-01-01T13:00:00"
    }
  ],
  "total": 2
}
```

---

### 8. Delete Analysis

**Endpoint:** `DELETE /{analysis_id}`

**Description:** Delete analysis and associated files

**Parameters:**

| Name | Type | Required | Description |
|------|------|----------|-------------|
| analysis_id | String (UUID) | Yes | Analysis ID |

**Example cURL:**
```bash
curl -X DELETE http://localhost:8000/api/v1/550e8400-e29b-41d4-a716-446655440000
```

**Response:** `200 OK`
```json
{
  "message": "Analysis deleted successfully",
  "analysis_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

**Errors:**
- `404 Not Found` - Analysis not found
- `500 Internal Server Error` - Deletion error

---

## Data Models

### ScoreBreakdown
```json
{
  "skill_overlap_score": 0.0,          // 0-100
  "experience_relevance_score": 0.0,  // 0-100
  "semantic_similarity_score": 0.0,   // 0-100
  "ats_keyword_score": 0.0             // 0-100
}
```

### Recommendation
```json
{
  "recommendation_type": "string",  // "missing_skill", "ats_improvement", "role_recommendation"
  "title": "string",
  "description": "string",
  "priority": "string",              // "high", "medium", "low"
  "impact": "string",
  "action": "string"
}
```

### AnalysisStatus
Values: `pending`, `processing`, `completed`, `failed`

---

## Status Codes

| Code | Meaning | Usage |
|------|---------|-------|
| 200 | OK | Successful request |
| 202 | Accepted | Request accepted, still processing |
| 400 | Bad Request | Invalid input or failed operation |
| 404 | Not Found | Resource not found |
| 413 | Payload Too Large | File exceeds size limit |
| 422 | Unprocessable Entity | Validation error |
| 500 | Internal Server Error | Server error |

---

## Rate Limiting

Currently no rate limiting is implemented. Future versions will include:
- 100 requests per minute for anonymous users
- 1000 requests per minute for authenticated users

---

## WebSocket (Future Feature)

Real-time analysis progress updates via WebSocket:
```
ws://localhost:8000/ws/analysis/{analysis_id}
```

---

## Webhooks (Future Feature)

Configure webhooks to receive notifications when analysis completes:
```
POST /api/v1/webhooks/register
{
  "url": "https://your-domain.com/webhook",
  "events": ["analysis.completed", "analysis.failed"]
}
```

---

## Pagination (Future Feature)

Future versions will support pagination:
```
GET /api/v1/list?page=1&page_size=20
```

---

## Version History

### v1.0.0 (Current)
- Initial release
- File upload and analysis
- Match score computation
- Recommendation generation
- Basic API endpoints

### v2.0.0 (Planned)
- Database persistence
- User authentication
- Advanced analytics
- Batch processing
- API rate limiting

---

## SDK Examples

### Python
```python
import requests

# Upload files
files = {
    'resume': open('resume.pdf', 'rb'),
    'job_description': open('job.txt', 'rb')
}
response = requests.post(
    'http://localhost:8000/api/v1/upload',
    files=files,
    data={'job_title': 'Senior Developer'}
)
analysis_id = response.json()['analysis_id']

# Get results
results = requests.get(
    f'http://localhost:8000/api/v1/results/{analysis_id}'
)
print(results.json()['match_score'])

# Get recommendations
recs = requests.get(
    f'http://localhost:8000/api/v1/recommendations/{analysis_id}'
)
for rec in recs.json()['recommendations']:
    print(f"{rec['title']}: {rec['description']}")
```

### JavaScript
```javascript
// Upload files
const formData = new FormData();
formData.append('resume', resumeFile);
formData.append('job_description', jobFile);
formData.append('job_title', 'Senior Developer');

const uploadResponse = await fetch(
  'http://localhost:8000/api/v1/upload',
  { method: 'POST', body: formData }
);
const analysisId = (await uploadResponse.json()).analysis_id;

// Get results
const resultsResponse = await fetch(
  `http://localhost:8000/api/v1/results/${analysisId}`
);
const results = await resultsResponse.json();
console.log(`Match Score: ${results.match_score}`);

// Get recommendations
const recsResponse = await fetch(
  `http://localhost:8000/api/v1/recommendations/${analysisId}`
);
const recommendations = await recsResponse.json();
recommendations.recommendations.forEach(rec => {
  console.log(`${rec.title}: ${rec.description}`);
});
```

### cURL
```bash
#!/bin/bash

# Upload files
RESPONSE=$(curl -X POST http://localhost:8000/api/v1/upload \
  -F "resume=@resume.pdf" \
  -F "job_description=@job.txt" \
  -F "job_title=Senior Developer")

ANALYSIS_ID=$(echo $RESPONSE | jq -r '.analysis_id')
echo "Analysis ID: $ANALYSIS_ID"

# Wait for processing
sleep 2

# Get results
curl http://localhost:8000/api/v1/results/$ANALYSIS_ID | jq .

# Get recommendations
curl http://localhost:8000/api/v1/recommendations/$ANALYSIS_ID | jq .
```

---

## Troubleshooting API Issues

### Issue: 422 Validation Error
**Cause:** Missing required fields
**Solution:** Ensure all required parameters are provided with correct types

### Issue: 413 File Too Large
**Cause:** File exceeds 50MB limit
**Solution:** Compress or split resume files

### Issue: 202 Still Processing
**Cause:** Analysis takes longer than expected
**Solution:** Wait a few more seconds and retry

### Issue: 500 Internal Server Error
**Cause:** Server error during processing
**Solution:** Check server logs, retry request

---

For more information, visit the interactive API documentation at `http://localhost:8000/docs`
