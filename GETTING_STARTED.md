# 🚀 Getting Started - AI Resume Analyzer

Welcome! This guide will get you up and running in 5 minutes.

## ⚡ Quick Start (Docker - Recommended)

### Prerequisites
- Docker & Docker Compose installed
- 4GB free disk space
- Port 3000 & 8000 available

### Steps

1. **Navigate to project directory**
```bash
cd "C:\Users\user\Desktop\jignesh\Resume Analyzer"
```

2. **Start all services**
```bash
docker-compose -f docker/docker-compose.yml up --build
```

3. **Wait for services to start** (~2-3 minutes)
```
✓ Database ready
✓ Backend API ready
✓ Frontend ready
```

4. **Open in browser**
- **Frontend:** http://localhost:3000
- **API Docs:** http://localhost:8000/docs
- **API Health:** http://localhost:8000/health

### That's it! 🎉

---

## 📖 Full Documentation

| Document | Purpose |
|----------|---------|
| **README.md** | Complete guide (installation, usage, deployment) |
| **ARCHITECTURE.md** | System design and technical specs |
| **docs/API.md** | API endpoint reference |
| **PROJECT_SUMMARY.md** | Executive summary |
| **IMPLEMENTATION_CHECKLIST.md** | Feature verification |

---

## 💡 Using the Application

### Step 1: Upload Files
1. Go to **📤 Upload** tab
2. Upload your resume (PDF, DOCX, or TXT)
3. Upload job description (TXT or PDF)
4. Optionally enter target job title
5. Click **Analyze Resume**

### Step 2: View Results
1. Click **📈 Results** tab
2. Wait for analysis to complete (real-time polling)
3. View:
   - Overall match score (0-100)
   - Component breakdown
   - Matched skills
   - Missing skills
   - Improvement recommendations
   - Interactive charts

### Step 3: Interpret Score
- 🟢 **85-100:** Excellent match - Apply now!
- 🟡 **70-84:** Good match - Competitive candidate
- 🟠 **50-69:** Fair match - Work on skills
- 🔴 **0-49:** Poor match - Significant gap

---

## 🏗️ Manual Setup (If Not Using Docker)

### Backend Setup (Python)

```bash
# Navigate to project root
cd "C:\Users\user\Desktop\jignesh\Resume Analyzer"

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download NLP models
python -m spacy download en_core_web_sm

# Start server
cd backend
uvicorn main:app --reload
```

**Backend available at:** http://localhost:8000

### Frontend Setup (Node.js)

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

**Frontend available at:** http://localhost:5173 (or http://localhost:3000)

---

## 🧪 Testing the API

### Using cURL

```bash
# 1. Health check
curl http://localhost:8000/health

# 2. Upload files
curl -X POST http://localhost:8000/api/v1/upload \
  -F "resume=@path/to/resume.pdf" \
  -F "job_description=@path/to/job.txt"

# 3. Get results (use analysis_id from response)
curl http://localhost:8000/api/v1/results/{analysis_id}

# 4. Get recommendations
curl http://localhost:8000/api/v1/recommendations/{analysis_id}
```

### Using Python

```python
import requests

# Upload
files = {
    'resume': open('resume.pdf', 'rb'),
    'job_description': open('job.txt', 'rb')
}
resp = requests.post('http://localhost:8000/api/v1/upload', files=files)
analysis_id = resp.json()['analysis_id']

# Get results
results = requests.get(f'http://localhost:8000/api/v1/results/{analysis_id}')
print(f"Match Score: {results.json()['match_score']}")
```

---

## 📊 Understanding Scores

### The 4 Scoring Components

```
Match Score = 
  30% × Skill Overlap Score +
  40% × Experience Relevance Score +
  20% × Semantic Similarity Score +
  10% × ATS Keyword Score
```

**Example:**
```
Skill Overlap: 85 × 0.30 = 25.5
Experience: 70 × 0.40 = 28.0
Semantic: 80 × 0.20 = 16.0
ATS: 75 × 0.10 = 7.5
─────────────────────────
Total Score: 77.0 (Good Match 🟡)
```

---

## 🐛 Common Issues & Solutions

### Issue: "Cannot connect to Docker"
**Solution:** Ensure Docker Desktop is running

### Issue: "Port 3000 already in use"
**Solution:** 
```bash
# Kill process using port 3000
lsof -ti:3000 | xargs kill -9  # macOS/Linux
netstat -ano | findstr :3000   # Windows
```

### Issue: "File upload fails"
**Solution:** Check file format (PDF/DOCX/TXT) and size (<50MB)

### Issue: "Analysis takes too long"
**Solution:** Be patient! NLP processing takes 2-5 seconds. Check backend logs.

### Issue: "No matches in recommendations"
**Solution:** Low match score may mean few relevant skills match. Review missing skills section.

---

## 📈 Next Steps

1. **Explore the API**
   - Visit http://localhost:8000/docs
   - Try different endpoints
   - Check response formats

2. **Review Documentation**
   - Read ARCHITECTURE.md for system design
   - Check API.md for endpoint details
   - See README.md for full guide

3. **Customize**
   - Modify scoring weights in `backend/app/utils/config.py`
   - Add more skills to database
   - Customize UI styling

4. **Deploy**
   - Set environment variables in `.env`
   - Configure database (PostgreSQL recommended)
   - Deploy using Docker or cloud platform

---

## 🔗 Quick Links

- 📚 **Full README:** `README.md`
- 🏗️ **Architecture:** `ARCHITECTURE.md`
- 📡 **API Docs:** `docs/API.md`
- ✅ **Checklist:** `IMPLEMENTATION_CHECKLIST.md`
- 📝 **Summary:** `PROJECT_SUMMARY.md`
- ⚙️ **Config:** `.env.example`

---

## 🎯 Architecture Overview

```
┌─────────────────────────────┐
│   React Frontend (3000)      │
│  - Upload interface         │
│  - Results dashboard        │
│  - Charts & recommendations │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│  FastAPI Backend (8000)     │
│  - File upload API          │
│  - Analysis pipeline        │
│  - Recommendation engine    │
└──────────────┬──────────────┘
               │
┌──────────────┴──────────────┐
▼              ▼              ▼
NLP         Skill          Scoring
Pipeline    Database       Engine
```

---

## 💾 Data Location

- **Uploaded files:** `./uploads/`
- **Logs:** `./logs/`
- **Database:** `./resume_analyzer.db` (SQLite, dev mode)
- **Frontend build:** `frontend/dist/`

---

## 🔐 Security Notes

- Change `.env` secrets in production
- Use HTTPS in production
- Enable CORS only for your domain
- Set strong database passwords
- Implement rate limiting

---

## 📞 Need Help?

1. **Check logs**
   ```bash
   docker-compose -f docker/docker-compose.yml logs -f
   ```

2. **Review troubleshooting**
   - See README.md "Troubleshooting" section
   - Check docs/API.md for API issues

3. **Verify setup**
   ```bash
   # Test backend
   curl http://localhost:8000/health
   
   # Test frontend
   curl http://localhost:3000
   ```

---

## ✨ Key Features

- ✅ Multi-format resume ingestion (PDF, DOCX, TXT)
- ✅ Intelligent NLP-based analysis
- ✅ 4-component scoring algorithm
- ✅ AI-powered recommendations
- ✅ Beautiful React UI
- ✅ Real-time analysis
- ✅ Interactive visualizations
- ✅ Docker deployment
- ✅ Production-ready code
- ✅ Comprehensive documentation

---

## 🚀 You're All Set!

Start analyzing resumes and get intelligent job match scores. Happy analyzing! 🎉

**Questions?** Check the full documentation files.  
**Found a bug?** Review the logs and troubleshooting guide.  
**Want to extend?** See development guide in README.md.

---

**Version:** 1.0.0  
**Status:** ✅ Production Ready  
**Updated:** December 2024  
