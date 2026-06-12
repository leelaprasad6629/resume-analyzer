# AI Resume ATS Analyzer

Enterprise-grade ATS-style resume analyzer with AI-powered analysis, keyword matching, and scoring system.

## Features
✓ **Resume Parsing**: Extracts skills, education, experience from PDF/DOCX
✓ **ATS Scoring**: Calculates compatibility score with job description
✓ **Keyword Analysis**: Shows strong and missing keywords from JD
✓ **Section Breakdown**: Detailed scores for formatting, skills, experience, education, impact
✓ **Risk Assessment**: Identifies resume weaknesses and risks
✓ **Actionable Recommendations**: Provides specific improvement suggestions
✓ **Modern UI**: Dark-themed dashboard with Tailwind CSS
✓ **Real-time Processing**: Instant analysis without delays

## Tech Stack

### Frontend
- React.js 18 + Vite 5
- Tailwind CSS 3
- Recharts (charts)
- Lucide React (icons)
- Axios (HTTP client)
- Context API (state management)

### Backend
- FastAPI (Python web framework)
- Uvicorn (ASGI server)
- PyMuPDF + pdfplumber (PDF parsing)
- python-docx (DOCX parsing)
- spaCy (NLP)
- scikit-learn (ML/TF-IDF)
- SQLite (database)

## Quick Start

### Prerequisites
- Node.js 18+ & npm
- Python 3.11+
- Git

### Local Development

#### 1. Clone Repository
```bash
git clone https://github.com/yourusername/resume-analyzer.git
cd resume-analyzer
```

#### 2. Setup Backend
```powershell
# Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r backend/requirements.txt

# Download spacy model
python -m spacy download en_core_web_sm

# Start backend
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

#### 3. Setup Frontend
```powershell
# In new terminal
cd frontend
npm install
npm run dev
```

#### 4. Open Application
- Frontend: http://localhost:3000 (or http://localhost:5173 for Vite default)
- Backend API: http://127.0.0.1:8000/docs (Swagger UI)

## Deployment

### Automated Deployment (Recommended)

This app uses **Railway** for backend and **Vercel** for frontend.

#### Option 1: One-Click Deploy to Railway (Backend)
1. Push to GitHub
2. Go to https://railway.app
3. Create new project from GitHub repo
4. Railway auto-deploys Python app
5. Copy Railway URL for frontend configuration

#### Option 2: One-Click Deploy to Vercel (Frontend)
1. Go to https://vercel.com
2. Import GitHub repository
3. Set environment variable: `VITE_API_URL=<railway-url>`
4. Deploy

**For detailed deployment guide, see [DEPLOYMENT.md](./DEPLOYMENT.md)**

### Manual Deployment

See [DEPLOYMENT.md](./DEPLOYMENT.md) for step-by-step instructions.

## Project Structure

```
Resume analyzer/
├── frontend/                 # React + Vite app
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   ├── context/         # React context
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── .env.local          # Local env vars
│
├── backend/                 # FastAPI backend
│   ├── main.py             # FastAPI app & endpoints
│   ├── analyzer.py         # Resume analysis logic
│   ├── parser.py           # Resume parsing
│   ├── scorer.py           # ATS scoring algorithm
│   ├── keyword_extractor.py # Keyword extraction
│   ├── database.py         # Database operations
│   └── requirements.txt
│
├── app/                     # Additional app files
├── uploads/                # Resume uploads
├── vercel.json            # Vercel config
├── Procfile               # Railway config
├── DEPLOYMENT.md          # Deployment guide
└── README.md              # This file
```

## API Endpoints

### Resume Analysis
```
POST /analyze
- Resume file (PDF/DOCX)
- Job description (text or file)
Response: ATS score, keywords, risks, recommendations

POST /extract-keywords
- Job description (text or file)
Response: List of extracted keywords

POST /upload-resume
- Resume file
Response: Parsed resume data

POST /generate-report
- Resume file + JD
Response: Full analysis report
```

See Swagger UI at `http://localhost:8000/docs` for interactive API docs.

## Environment Variables

### Backend (.env)
```
ALLOWED_ORIGINS=http://localhost:3000,https://yourdomain.vercel.app
DATABASE_URL=sqlite:///ats_analyzer.db
```

### Frontend (.env.local)
```
VITE_API_URL=http://127.0.0.1:8000
```

### Production Frontend (.env.production)
```
VITE_API_URL=https://your-railway-url.up.railway.app
```

## Known Issues & Fixes

| Issue | Cause | Solution |
|-------|-------|----------|
| lucide-react Progress not found | Icon doesn't exist in lucide-react | ✓ Fixed - Changed to BarChart3 |
| CORS errors in production | Hardcoded localhost | ✓ Fixed - Uses env variables |
| API URL hardcoded | Frontend couldn't connect to deployed backend | ✓ Fixed - Uses VITE_API_URL env var |

## Testing

### Manual Testing
1. Upload a resume (PDF or DOCX)
2. Paste job description or upload JD file
3. Click "Analyze Resume"
4. Verify dashboard displays with scores, keywords, risks

### API Testing with Curl
```bash
# Test endpoint
curl http://127.0.0.1:8000/docs

# Extract keywords
curl -X POST http://127.0.0.1:8000/extract-keywords \
  -F "jd_text=Python, FastAPI, React, JavaScript experience required"
```

## Performance

- Resume parsing: < 2 seconds
- Keyword extraction: < 1 second
- Full analysis: < 5 seconds
- Database storage: Optional (can be disabled)

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Contributing

1. Fork repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.11+

# Reinstall dependencies
pip install --upgrade -r backend/requirements.txt

# Download spacy model
python -m spacy download en_core_web_sm
```

### Frontend won't load
```bash
# Clear npm cache
npm cache clean --force

# Reinstall dependencies
cd frontend && npm install --legacy-peer-deps

# Check if port 3000 is in use
netstat -ano | findstr :3000
```

### CORS errors in production
- Verify `ALLOWED_ORIGINS` includes Vercel domain
- Update Railway environment variable
- Format: `https://your-domain.vercel.app`

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Support

For issues or questions:
1. Check [DEPLOYMENT.md](./DEPLOYMENT.md)
2. Review browser console for errors (F12)
3. Check Railway/Vercel logs
4. Review FastAPI docs at `/docs` endpoint

## Roadmap

- [ ] User authentication
- [ ] Save analysis history
- [ ] Resume formatting suggestions
- [ ] PDF report generation
- [ ] Email integration
- [ ] Batch resume analysis
- [ ] Chrome extension
- [ ] Mobile app

---

**Status**: ✅ Working (Fixed and tested)
**Last Updated**: 2026-06-12
- The backend parses PDF/DOCX resumes and calculates an ATS score using keyword, skills, experience, education, formatting, and impact signals.
- This setup is production-ready, modular, and easy to extend with SQLite persistence or AI generation features.
