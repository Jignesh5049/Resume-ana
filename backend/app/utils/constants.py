"""
Global constants
"""

# Resume sections
RESUME_SECTIONS = {
    "contact": ["contact", "email", "phone", "address", "linkedin"],
    "summary": ["summary", "objective", "professional summary", "about"],
    "experience": ["experience", "work experience", "employment", "professional experience"],
    "education": ["education", "academic", "degree", "university", "college"],
    "skills": ["skills", "technical skills", "competencies", "technical competencies"],
    "certifications": ["certifications", "certificates", "licenses", "credentials"],
    "projects": ["projects", "personal projects", "portfolio"],
    "languages": ["languages", "language", "fluent in"],
}

# Common technical skills database
TECHNICAL_SKILLS = {
    "python": ["python", "py"],
    "javascript": ["javascript", "js", "node.js", "nodejs"],
    "typescript": ["typescript", "ts"],
    "java": ["java"],
    "csharp": ["c#", "csharp", ".net"],
    "cpp": ["c++", "cpp"],
    "sql": ["sql", "mysql", "postgresql", "postgres"],
    "react": ["react", "react.js"],
    "vue": ["vue", "vue.js"],
    "angular": ["angular"],
    "fastapi": ["fastapi", "fast api"],
    "django": ["django"],
    "flask": ["flask"],
    "aws": ["aws", "amazon web services"],
    "azure": ["azure", "microsoft azure"],
    "gcp": ["gcp", "google cloud"],
    "docker": ["docker"],
    "kubernetes": ["kubernetes", "k8s"],
    "git": ["git", "github", "gitlab"],
    "ci/cd": ["ci/cd", "cicd", "continuous integration"],
    "machine learning": ["machine learning", "ml", "deep learning"],
    "nlp": ["nlp", "natural language processing"],
    "data science": ["data science"],
    "tensorflow": ["tensorflow"],
    "pytorch": ["pytorch", "torch"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "mongodb": ["mongodb", "mongo"],
    "redis": ["redis"],
    "elasticsearch": ["elasticsearch"],
    "rest api": ["rest api", "restful api", "rest"],
    "graphql": ["graphql"],
    "websockets": ["websockets", "websocket"],
    "html": ["html", "html5"],
    "css": ["css", "css3"],
    "sass": ["sass", "scss"],
    "webpack": ["webpack"],
    "testing": ["testing", "unit testing", "integration testing"],
    "agile": ["agile", "scrum", "kanban"],
    "linux": ["linux", "unix"],
    "windows": ["windows"],
    "macos": ["macos", "mac os", "osx"],
}

# Soft skills
SOFT_SKILLS = {
    "communication": ["communication", "presenting", "presentation"],
    "leadership": ["leadership", "leading teams", "team lead"],
    "teamwork": ["teamwork", "team player", "collaboration", "collaborating"],
    "problem-solving": ["problem-solving", "problem solving", "analytical"],
    "critical thinking": ["critical thinking", "critical thinker"],
    "time management": ["time management", "deadline management"],
    "adaptability": ["adaptability", "adaptable", "flexible"],
    "attention to detail": ["attention to detail", "detail-oriented"],
    "project management": ["project management", "project manager"],
    "negotiation": ["negotiation", "negotiating"],
    "customer service": ["customer service", "customer facing"],
    "mentoring": ["mentoring", "mentor"],
}

# Experience level mapping
EXPERIENCE_LEVELS = {
    "entry": ["entry", "junior", "intern", "graduate"],
    "mid": ["mid", "intermediate", "senior", "experienced"],
    "senior": ["senior", "lead", "principal", "architect"],
    "executive": ["executive", "ceo", "cto", "vp", "director"],
}

# ATS keywords (important to include in resumes)
ATS_KEYWORDS = [
    "developed",
    "implemented",
    "designed",
    "led",
    "managed",
    "improved",
    "increased",
    "reduced",
    "optimized",
    "enhanced",
    "created",
    "built",
    "deployed",
    "architected",
    "automated",
    "integrated",
    "collaborated",
    "coordinated",
    "communicated",
    "mentored",
    "trained",
]

# Score interpretation
SCORE_RANGES = {
    "excellent": (85, 100),
    "good": (70, 84),
    "fair": (50, 69),
    "poor": (0, 49),
}

SCORE_LABELS = {
    "excellent": "🟢 Excellent Match",
    "good": "🟡 Good Match",
    "fair": "🟠 Fair Match",
    "poor": "🔴 Poor Match",
}
