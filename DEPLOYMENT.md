# Deployment Guide for Resume ATS Analyzer

This application has two parts:
- **Frontend**: React + Vite (deployed to Vercel)
- **Backend**: FastAPI Python (deployed to Railway or similar)

## Quick Start Deployment

### Step 1: Deploy Backend to Railway

#### 1.1 Create Railway Account
- Go to https://railway.app
- Sign up with GitHub account
- Authorize Railway to access your GitHub repositories

#### 1.2 Create New Project
1. Click "New Project"
2. Select "Deploy from GitHub"
3. Find and select your repository
4. Railway will automatically detect it's a Python project

#### 1.3 Add Environment Variables
In Railway dashboard, go to Variables and add:
```
ALLOWED_ORIGINS=https://your-vercel-domain.vercel.app
DATABASE_URL=sqlite:///ats_analyzer.db
```

#### 1.4 Deploy
- Railway auto-deploys from main branch
- Once deployed, copy your Railway URL (e.g., `https://resume-analyzer-api-production.up.railway.app`)
- This is your `VITE_API_URL`

**Note**: Railway will start the FastAPI app with the start command in Procfile or detect uvicorn automatically.

---

### Step 2: Deploy Frontend to Vercel

#### 2.1 Create Vercel Account
- Go to https://vercel.com
- Sign up with GitHub
- Authorize Vercel

#### 2.2 Import Project
1. Click "New Project"
2. Import from Git → Select your repository
3. Select "Resume analyzer" root directory
4. Vercel should auto-detect Vite settings

#### 2.3 Configure Environment Variables
In Vercel project settings → Environment Variables:
```
VITE_API_URL = https://your-railway-url-here
```
Example: `https://resume-analyzer-api-production.up.railway.app`

#### 2.4 Deploy
- Click "Deploy"
- Vercel will build the React app and deploy to CDN
- Once complete, you'll get a public URL

---

## Troubleshooting

### CORS Errors
**Error**: "Access to XMLHttpRequest blocked by CORS"
- **Solution**: Update `ALLOWED_ORIGINS` on Railway to match Vercel domain
- Make sure URL includes https://

### Backend Not Responding
**Error**: "Failed to connect to backend"
- **Check**: Is Railway app running? Check railway logs
- **Check**: Is `VITE_API_URL` set correctly in Vercel?
- **Check**: Does the URL include protocol (https://)?

### Build Fails on Vercel
**Error**: "npm ERR! Build failed"
- **Solution**: Check if node_modules/ is in .gitignore (it should be)
- **Solution**: Try clearing Vercel cache and redeploying

### Python Errors on Railway
**Error**: "ModuleNotFoundError" or "No module named..."
- **Solution**: Check requirements.txt includes all dependencies
- **Solution**: Try redeploying Railway

---

## Local Testing

### Start Backend
```powershell
cd "c:\path\to\Resume analyzer"
"C:\Users\repra\AppData\Local\Python\pythoncore-3.14-64\python.exe" -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

### Start Frontend
```powershell
cd "c:\path\to\Resume analyzer\frontend"
npm run dev
# Runs on http://localhost:3000
```

### Test Endpoints
```bash
# Test health check
curl http://127.0.0.1:8000/docs

# Test with Postman or similar tool
POST http://127.0.0.1:8000/analyze
```

---

## Production URLs

After deployment, you'll have:
- **Frontend**: `https://your-app.vercel.app`
- **Backend**: `https://resume-analyzer-api-production.up.railway.app`

Update `VITE_API_URL` environment variable in Vercel if needed.

---

## Files Modified for Deployment

✓ `.env.example` - Configuration template
✓ `.env.local` - Local development config
✓ `.env.production` - Production config template  
✓ `.gitignore` - Excludes sensitive files
✓ `.vercelignore` - Tells Vercel to ignore backend/Python files
✓ `vercel.json` - Vercel build configuration
✓ `backend/main.py` - Updated CORS for production
✓ `frontend/src/context/ResumeContext.jsx` - Uses environment variable for API URL
✓ `frontend/src/components/SectionScores.jsx` - Fixed missing import

---

## Monitoring & Logs

### Railway Logs
- Dashboard → Your Project → View Logs
- Check for Python errors or connection issues

### Vercel Logs
- Project Settings → Deployments
- Click deployment to see build logs
- Check for React/build errors

---

## Support & Resources

- Railway Docs: https://docs.railway.app/
- Vercel Docs: https://vercel.com/docs
- FastAPI Docs: https://fastapi.tiangolo.com/
- Vite Docs: https://vitejs.dev/
