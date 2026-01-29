# Python Backend Deployment Guide

Your Python backend (EMBER API) needs to be deployed separately from the Next.js frontend.

## Files to Deploy
- `malware_scanner.py` - Main Flask API for file scanning
- `web_scanner.py` - Alternative scanner (if using)
- `requirements.txt` - Python dependencies
- `xgboost_model.pkl` - Trained ML model
- `scaler.pkl` - Data scaler

---

## Option 1: Deploy to Render.com (Recommended)

### Why Render?
- Free tier available
- Easy Python deployment
- Auto-scaling
- Built-in SSL
- Good for APIs

### Steps:

1. **Sign up at https://render.com**

2. **Create a New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository

3. **Configure Service**
   ```
   Name: neuroshield-api
   Region: Choose closest to your users
   Branch: main
   Root Directory: . (or leave empty)
   Runtime: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: python malware_scanner.py
   ```

4. **Set Environment Variables** (if needed)
   ```
   PORT=5000
   FLASK_ENV=production
   ```

5. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment (2-5 minutes)
   - Get your URL: `https://neuroshield-api.onrender.com`

6. **Update Frontend**
   - Go to Vercel → Settings → Environment Variables
   - Update `EMBER_API_URL` to your Render URL
   - Redeploy Vercel app

### Render Configuration File (Optional)
Create `render.yaml` in your root:
```yaml
services:
  - type: web
    name: neuroshield-api
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: python malware_scanner.py
    envVars:
      - key: PORT
        value: 5000
```

---

## Option 2: Deploy to Railway.app

### Steps:

1. **Sign up at https://railway.app**

2. **Create New Project**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

3. **Configure**
   - Railway auto-detects Python
   - It will use `requirements.txt` automatically
   - Set start command: `python malware_scanner.py`

4. **Add Environment Variables** (if needed)

5. **Deploy**
   - Railway deploys automatically
   - Get your URL from the dashboard

6. **Update Frontend**
   - Update `EMBER_API_URL` in Vercel

---

## Option 3: Deploy to Google Cloud Run

### Prerequisites:
- Google Cloud account
- gcloud CLI installed

### Steps:

1. **Create Dockerfile**
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "malware_scanner.py"]
```

2. **Build and Deploy**
```bash
# Authenticate
gcloud auth login

# Set project
gcloud config set project YOUR_PROJECT_ID

# Build container
gcloud builds 