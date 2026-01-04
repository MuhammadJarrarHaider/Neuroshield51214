# 🚀 DEPLOY NOW - Step-by-Step Checklist

## ✅ CODE CHANGES (ALREADY DONE)

- [x] Updated `web_scanner.py` - host changed to `0.0.0.0`
- [x] Created `render.yaml` - Render configuration
- [x] Updated `Neuroshield/.env` - Added comments

**Next: Push to GitHub**

---

## 📤 STEP 1: PUSH TO GITHUB (2 minutes)

```bash
git add .
git commit -m "Prepare for production deployment"
git push origin main
```

**Status:** ⬜ Not Started | ⏳ In Progress | ✅ Complete

---

## 🐍 STEP 2: DEPLOY PYTHON BACKEND TO RENDER (15 minutes)

### 2.1 Sign Up
- [ ] Go to https://render.com
- [ ] Click "Get Started for Free"
- [ ] Sign up with GitHub
- [ ] Authorize Render

### 2.2 Create Web Service
- [ ] Click "New +" → "Web Service"
- [ ] Connect your GitHub repository
- [ ] Select your repository

### 2.3 Configure Service
Fill in these EXACT settings:

**Name:** `neuroshield-ember-api`

**Region:** Oregon (or closest to you)

**Branch:** `main`

**Root Directory:** (leave empty)

**Runtime:** Python 3

**Build Command:** 
```
pip install -r requirements.txt
```

**Start Command:**
```
python web_scanner.py --host 0.0.0.0 --port $PORT
```

**Plan:** Free

### 2.4 Deploy
- [ ] Click "Create Web Service"
- [ ] Wait 3-5 minutes
- [ ] Watch logs for "Scanner ready! Features: 692"

### 2.5 Get URL
- [ ] Copy your Render URL (e.g., `https://neuroshield-ember-api.onrender.com`)
- [ ] Test it: Visit `https://YOUR-URL.onrender.com/health`
- [ ] Should see: `{"status": "healthy", "scanner": true}`

**Your Render URL:** ________________________________

---

## 🌐 STEP 3: DEPLOY FRONTEND TO VERCEL (10 minutes)

### 3.1 Sign Up
- [ ] Go to https://vercel.com
- [ ] Click "Sign Up"
- [ ] Sign up with GitHub
- [ ] Authorize Vercel

### 3.2 Import Project
- [ ] Click "Add New..." → "Project"
- [ ] Select your repository
- [ ] **IMPORTANT:** Set Root Directory to `Neuroshield`
- [ ] Click "Continue"

### 3.3 Verify Build Settings
- [ ] Framework Preset: Next.js ✓
- [ ] Build Command: `npm run build` ✓
- [ ] Output Directory: `.next` ✓

### 3.4 Add Environment Variables
Click "Environment Variables" and add these ONE BY ONE:

**Firebase (8 variables):**
- [ ] `NEXT_PUBLIC_FIREBASE_API_KEY` = `AIzaSyBIOZPT-C6QDjeVHYxQcKBA2VJ4vjQ--10`
- [ ] `NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN` = `neuroshield-1f560.firebaseapp.com`
- [ ] `NEXT_PUBLIC_FIREBASE_DATABASE_URL` = `https://neuroshield-1f560-default-rtdb.firebaseio.com`
- [ ] `NEXT_PUBLIC_FIREBASE_PROJECT_ID` = `neuroshield-1f560`
- [ ] `NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET` = `neuroshield-1f560.appspot.com`
- [ ] `NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID` = `579168981924`
- [ ] `NEXT_PUBLIC_FIREBASE_APP_ID` = `1:579168981924:web:c93dfe74a52637e47f2731`
- [ ] `NEXT_PUBLIC_FIREBASE_MEASUREMENT_ID` = `G-8V22R62ZNG`

**API Keys (5 variables):**
- [ ] `GOOGLE_API_KEY` = `AIzaSyCn8kkGvXN9KhGXW4FwyUt7Yy2XSs9k-XI`
- [ ] `GEMINI_API_KEY` = `AIzaSyCn8kkGvXN9KhGXW4FwyUt7Yy2XSs9k-XI`
- [ ] `DEEPSEEK_API_KEY` = `sk-f89f87e882634168993aec2e66cce597`
- [ ] `VIRUSTOTAL_API_KEY` = `f98acea8b4e197c4145ffc686a84a255a5c246f3e54d24850f36b8e54bb24b3b`
- [ ] `NEXT_PUBLIC_ADMIN_EMAIL` = `admin@neuroshield.io`

**EMBER API (1 variable - CRITICAL!):**
- [ ] `EMBER_API_URL` = `https://YOUR-RENDER-URL.onrender.com` ⚠️ USE YOUR ACTUAL RENDER URL!

**Firebase Service Account (1 variable):**
- [ ] `FIREBASE_SERVICE_ACCOUNT` = (Copy entire JSON from DEPLOYMENT_SUMMARY.md)

### 3.5 Deploy
- [ ] Click "Deploy"
- [ ] Wait 3-5 minutes
- [ ] Get your Vercel URL (e.g., `https://neuroshield-xyz123.vercel.app`)

**Your Vercel URL:** ________________________________

---

## 🔥 STEP 4: UPDATE FIREBASE (2 minutes)

- [ ] Go to https://console.firebase.google.com
- [ ] Select project: `neuroshield-1f560`
- [ ] Go to **Authentication** → **Settings**
- [ ] Scroll to **Authorized domains**
- [ ] Click "Add domain"
- [ ] Paste your Vercel domain (without https://)
- [ ] Click "Add"

---

## 🧪 STEP 5: TEST DEPLOYMENT (5 minutes)

### Test 1: Site Loads
- [ ] Visit your Vercel URL
- [ ] Site loads without errors

### Test 2: Authentication
- [ ] Click "Sign Up"
- [ ] Create test account
- [ ] Successfully logs in

### Test 3: File Scanning (MOST IMPORTANT!)
- [ ] Navigate to File Scan page
- [ ] Upload a test .exe file
- [ ] **Wait 60 seconds** (Render waking up - first time only)
- [ ] Scan completes successfully
- [ ] Results display
- [ ] PDF downloads

### Test 4: Second Scan (Should be fast)
- [ ] Upload another file
- [ ] Should complete in 2-5 seconds
- [ ] Confirms Render is awake

---

## 🎉 DEPLOYMENT COMPLETE!

**Your Live URLs:**
- Frontend: ________________________________
- Backend: ________________________________

---

## 📋 DEMO PREPARATION (For Tomorrow)

### Before Demo:
- [ ] Wake up Render (visit backend URL 5 min before)
- [ ] Prepare 2-3 test .exe files
- [ ] Test scan once to verify working
- [ ] Have localhost backup running

### During Demo:
- [ ] Show file upload
- [ ] Explain "Scanning with EMBER AI model..."
- [ ] Show results (verdict, confidence, threat level)
- [ ] Show auto-downloaded PDF report
- [ ] Explain: "692 features, XGBoost model, 2-5 second scans"

### Talking Points:
1. "Frontend deployed on Vercel (Next.js)"
2. "Backend on Render (Python + Flask)"
3. "EMBER XGBoost model with 692 features"
4. "Real-time malware detection in 2-5 seconds"
5. "Auto-generates professional PDF reports"

---

## 🆘 TROUBLESHOOTING

### "Cannot connect to EMBER scanner API"
→ Visit backend URL to wake it up, wait 60 seconds

### Build fails on Vercel
→ Check Root Directory is set to `Neuroshield`

### Firebase auth not working
→ Verify Vercel domain in Firebase authorized domains

### Slow first scan
→ Normal! Render free tier wakes up in 60 seconds

---

## 📞 SUPPORT LINKS

- Render Dashboard: https://dashboard.render.com
- Vercel Dashboard: https://vercel.com/dashboard
- Firebase Console: https://console.firebase.google.com

---

**Total Time:** ~30 minutes
**Difficulty:** Easy (just follow steps!)
**Cost:** $0 (both free tiers)

🚀 **YOU GOT THIS!** 🚀
