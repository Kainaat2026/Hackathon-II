# Deployment Guide

This guide walks you through deploying the Evolution of Todo application to production using Vercel (frontend) and your choice of backend hosting.

## Prerequisites

- [Vercel](https://vercel.com) account
- [Neon](https://neon.tech) PostgreSQL database (already configured from Phase II)
- [Groq](https://console.groq.com) API key (already configured from Phase III)
- Git repository (GitHub, GitLab, or Bitbucket)

## Architecture Overview

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│                 │     │                 │     │                 │
│  Vercel         │────▶│  Backend API    │────▶│  Neon Postgres  │
│  (Frontend)     │     │  (FastAPI)      │     │  (Database)     │
│                 │     │                 │     │                 │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                               │
                               ▼
                        ┌─────────────────┐
                        │                 │
                        │  Groq API       │
                        │  (AI/LLM)       │
                        │                 │
                        └─────────────────┘
```

## Step 1: Deploy Backend

### Option A: Railway (Recommended)

1. **Create Railway account** at [railway.app](https://railway.app)

2. **Create new project** and select "Deploy from GitHub repo"

3. **Configure service**:
   - Root directory: `backend`
   - Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

4. **Set environment variables**:
   ```
   DATABASE_URL=postgresql://user:pass@host/db
   JWT_SECRET=your-production-secret-min-32-chars
   JWT_ALGORITHM=HS256
   JWT_EXPIRY_HOURS=24
   FRONTEND_URL=https://your-app.vercel.app
   GROQ_API_KEY=gsk_your-groq-api-key
   GROQ_MODEL=llama-3.3-70b-versatile
   ```

5. **Deploy** and note the generated URL (e.g., `https://your-backend.railway.app`)

### Option B: Render

1. **Create Render account** at [render.com](https://render.com)

2. **New Web Service** → Connect your repo

3. **Configure**:
   - Root directory: `backend`
   - Build command: `pip install uv && uv sync`
   - Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

4. **Add environment variables** (same as Railway)

5. **Deploy**

### Option C: Fly.io

1. **Install Fly CLI**: `curl -L https://fly.io/install.sh | sh`

2. **Create Dockerfile** in `backend/`:
   ```dockerfile
   FROM python:3.13-slim

   WORKDIR /app

   # Install uv
   RUN pip install uv

   # Copy project files
   COPY pyproject.toml uv.lock ./
   RUN uv sync --frozen

   COPY . .

   EXPOSE 8000
   CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
   ```

3. **Deploy**:
   ```bash
   cd backend
   fly launch
   fly secrets set DATABASE_URL="..." JWT_SECRET="..." ...
   fly deploy
   ```

## Step 2: Deploy Frontend to Vercel

1. **Push code to GitHub** (if not already):
   ```bash
   git remote add origin https://github.com/your-username/evolution-of-todo.git
   git push -u origin main
   ```

2. **Import project in Vercel**:
   - Go to [vercel.com/new](https://vercel.com/new)
   - Import your repository
   - Configure:
     - Framework Preset: Next.js
     - Root Directory: `frontend`

3. **Set environment variables**:
   ```
   NEXT_PUBLIC_API_URL=https://your-backend-url.railway.app
   ```

4. **Deploy**

## Step 3: Configure CORS

Update your backend's `FRONTEND_URL` environment variable to match your Vercel deployment URL:

```
FRONTEND_URL=https://your-app.vercel.app
```

Redeploy the backend after updating.

## Step 4: Verify Deployment

1. **Health check**: Visit `https://your-backend/health`
2. **Frontend**: Visit `https://your-app.vercel.app`
3. **Register a new user** and test the todo functionality
4. **Test the AI chatbot** to ensure Groq integration works

## Production Checklist

### Security
- [ ] JWT_SECRET is a strong, unique value (32+ characters)
- [ ] DATABASE_URL uses SSL (`?sslmode=require`)
- [ ] CORS is properly configured (only your frontend domain)
- [ ] No sensitive data in git history

### Performance
- [ ] Database has appropriate indexes
- [ ] Frontend uses production build (`npm run build`)
- [ ] Static assets are cached properly

### Monitoring
- [ ] Error tracking configured (e.g., Sentry)
- [ ] Uptime monitoring (e.g., UptimeRobot)
- [ ] Log aggregation (platform-provided or external)

## Environment Variables Reference

### Backend

| Variable | Description | Example |
|----------|-------------|---------|
| `DATABASE_URL` | Neon PostgreSQL connection string | `postgresql://user:pass@host/db?sslmode=require` |
| `JWT_SECRET` | Secret key for JWT tokens | Random 32+ character string |
| `JWT_ALGORITHM` | JWT signing algorithm | `HS256` |
| `JWT_EXPIRY_HOURS` | Token expiration time | `24` |
| `FRONTEND_URL` | Allowed CORS origin | `https://your-app.vercel.app` |
| `GROQ_API_KEY` | Groq API key | `gsk_...` |
| `GROQ_MODEL` | Groq model to use | `llama-3.3-70b-versatile` |

### Frontend

| Variable | Description | Example |
|----------|-------------|---------|
| `NEXT_PUBLIC_API_URL` | Backend API URL | `https://your-backend.railway.app` |

## Troubleshooting

### CORS Errors
- Ensure `FRONTEND_URL` exactly matches your Vercel domain (including `https://`)
- Check for trailing slashes - they should match

### Database Connection Issues
- Verify Neon database is active (free tier pauses after inactivity)
- Check SSL mode is enabled in connection string
- Verify IP allowlist in Neon (if configured)

### AI Chatbot Not Working
- Verify `GROQ_API_KEY` is set correctly
- Check Groq API quotas at console.groq.com
- Review backend logs for error details

## Costs

### Free Tier Options
- **Vercel**: Free for hobby projects
- **Railway**: $5 free credit/month
- **Render**: Free tier with sleep after 15 min inactivity
- **Neon**: Free tier with 0.5GB storage
- **Groq**: Free tier with rate limits

### Estimated Monthly Costs (Low Traffic)
- Frontend: $0 (Vercel free tier)
- Backend: $0-5 (Railway/Render)
- Database: $0 (Neon free tier)
- AI: $0 (Groq free tier)

**Total**: $0-5/month for a small production deployment
