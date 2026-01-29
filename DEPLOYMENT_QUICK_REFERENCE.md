# 🚀 NeuroShield Deployment - Quick Reference Card

**Print this or keep it open while deploying!**

---

## 📋 Pre-Deployment Checklist

```bash
# 1. Check readiness
python check_deployment_ready.py

# 2. Initialize git (if not done)
git init
git add .
git commit -m "Initial commit"

# 3. Create GitHub repo and push
git remote add origin https://github.com/YOUR-USERNAME/neuroshield.git
git push -u origin main
```

---

## 🔧 Part 1: Deploy Backend (Render)

### Steps:
1. Go to https://render.com → Sign up with GitHub
2. Click "New +" → "Web Service"
3. Connect your `neuroshield` repository
4. Verify settings (auto-filled from `render.yaml`):
   - Name: `neuroshield-backend`
   - Environment: Python
   - Build: `pip install -r requirements.txt`
   - Start: `python web_scanner.py --host 0.0.0.0 --port $PORT`
5. Choose "Free" plan
6. Click "Create Web Service"
7. Wait 2-5 minutes
8. **COPY YOUR BACKEND URL**: `https://neuroshield-backend-xxxx.onrender.com`

### Test Backend:
```bash
curl https://your-backend-url.onrender.com/health
# Should return: {"status": "healthy", "scanner": true}
```

---

## 📝 Part 2: Update Frontend Config

### Edit File: `Neuroshield/.env.production`

Find and replace:
```env
# BEFORE:
EMBER_API_URL=https://your-render-backend-url.onrender.com

# AFTER (use your actual URL):
EMBER_API_URL=https://neuroshield-backend-xxxx.onrender.com
```

### Push Update:
```bash
git add Neuroshield/.env.production
git commit -m "Update backend URL"
git push
```

---

## ⚛️ Part 3: Deploy Frontend (Vercel)

### Steps:
1. Go to https://vercel.com → Sign up with GitHub
2. Click "Add New..." → "Project"
3. Import your `neuroshield` repository
4. Configure:
   - Framework: Next.js (auto-detected)
   - Root Directory: `Neuroshield` ⚠️ IMPORTANT
   - Build Command: `npm run build` (default)
5. Add Environment Variables (see table below)
6. Click "Deploy"
7. Wait 3-5 minutes
8. **COPY YOUR FRONTEND URL**: `https://neuroshield-xxxx.vercel.app`

---

## 🔑 Environment Variables for Vercel

**Copy these from `Neuroshield/.env.production`:**

| Variable Name | Where to Find |
|---------------|---------------|
| `EMBER_API_URL` | Your Render backend URL |
| `NEXT_PUBLIC_FIREBASE_API_KEY` | From .env.production |
| `NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN` | From .env.production |
| `NEXT_PUBLIC_FIREBASE_DATABASE_URL` | From .env.production |
| `NEXT_PUBLIC_FIREBASE_PROJECT_ID` | From .env.production |
| `NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET` | From .env.production |
| `NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID` | From .env.production |
| `NEXT_PUBLIC_FIREBASE_APP_ID` | From .env.production |
| `NEXT_PUBLIC_FIREBASE_MEASUREMENT_ID` | From .env.production |
| `GOOGLE_API_KEY` | From .env.production |
| `VIRUSTOTAL_API_KEY` | From .env.production |
| `DEEPSEEK_API_KEY` | From .env.production |
| `GEMINI_API_KEY` | From .env.production |
| `NEXT_PUBLIC_ADMIN_EMAIL` | From .env.production |
| `ADMIN_GATE_PASSWORD` | From .env.production |
| `FIREBASE_SERVICE_ACCOUNT` | From .env.production (long JSON) |

**Total: 17 variables** - Add them one by one in Vercel

---

## ✅ Testing Checklist

### Backend Test:
```bash
# Health check
curl https://your-backend.onrender.com/health

# Scanner info
curl https://your-backend.onrender.com/info
```

### Frontend Test:
1. Visit `https://your-frontend.vercel.app`
2. Sign up with email
3. Verify email
4. Upload test file
5. Check scan results

---

## 🔄 How to Update

### Any Code Changes:
```bash
git add .
git commit -m "Your changes"
git push
```

**Both Render and Vercel auto-deploy on push!**

---

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Backend not responding | Check Render logs, wait 60s for spin-up |
| Frontend can't connect | Verify `EMBER_API_URL` in Vercel env vars |
| Build fails | Check environment variables, review logs |
| Firebase errors | Verify all Firebase env vars are set |
| Slow first request | Normal for free tier (30-60s spin-up) |

---

## 📊 Dashboard Links

- **Render Dashboard**: https://dashboard.render.com
- **Vercel Dashboard**: https://vercel.com/dashboard
- **Firebase Console**: https://console.firebase.google.com
- **GitHub Repo**: https://github.com/YOUR-USERNAME/neuroshield

---

## 💰 Costs

**Free Tier (Current):**
- Render: $0 (512MB RAM, spins down)
- Vercel: $0 (100GB bandwidth)
- Firebase: $0 (Spark plan)

**Upgrade Options:**
- Render Starter: $7/month (always on)
- Vercel Pro: $20/month (better performance)

---

## 📞 Support

- **Beginner Guide**: `BEGINNER_DEPLOYMENT_GUIDE.md`
- **Detailed Guide**: `DEPLOYMENT_GUIDE.md`
- **Checklist**: `DEPLOYMENT_CHECKLIST.md`

---

## 🎯 Your URLs

After deployment, write them here:

```
Frontend: https://_________________________.vercel.app
Backend:  https://_________________________.onrender.com
GitHub:   https://github.com/_____________/neuroshield
```

---

## ⏱️ Time Estimate

- **Backend Deploy**: 5-10 minutes
- **Frontend Deploy**: 10-15 minutes
- **Testing**: 5 minutes
- **Total**: 20-30 minutes

---

**🚀 You've got this!**

Follow the steps, take your time, and you'll have a live app in 30 minutes!
