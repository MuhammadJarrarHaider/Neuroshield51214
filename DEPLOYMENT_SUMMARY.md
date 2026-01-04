# Deployment Summary - Quick Reference

## ✅ Code Changes Made

### 1. `web_scanner.py` (Line 237)
**Changed:** Host binding from `127.0.0.1` to `0.0.0.0`
**Why:** Allows external connections from Render

### 2. `render.yaml` (New File)
**Created:** Render deployment configuration
**Purpose:** Automates Python backend deployment

### 3. `Neuroshield/.env` (Updated)
**Added:** Comments for EMBER_API_URL configuration
**Purpose:** Clear instructions for production URL

---

## 🚀 Deployment Steps (30 Minutes Total)

### Step 1: Push Code to GitHub (2 min)
```bash
git add .
git commit -m "Prepare for deployment"
git push origin main
```

### Step 2: Deploy Python Backend to Render (15 min)
1. Sign up at https://render.com
2. New Web Service → Connect GitHub repo
3. Configure:
   - Build: `pip install -r requirements.txt`
   - Start: `python web_scanner.py --host 0.0.0.0 --port $PORT`
4. Deploy and copy URL

### Step 3: Deploy Frontend to Vercel (10 min)
1. Sign up at https://vercel.com
2. Import project → Set Root Directory to `Neuroshield`
3. Add ALL environment variables (see guide)
4. **CRITICAL:** Set `EMBER_API_URL` to your Render URL
5. Deploy

### Step 4: Update Firebase (2 min)
1. Firebase Console → Authentication → Authorized domains
2. Add your Vercel domain

### Step 5: Test (5 min)
1. Visit Vercel URL
2. Login
3. Upload test file
4. Verify scan works

---

## 📝 Environment Variables for Vercel

**Copy these to Vercel Dashboard → Settings → Environment Variables:**

```
NEXT_PUBLIC_FIREBASE_API_KEY=AIzaSyBIOZPT-C6QDjeVHYxQcKBA2VJ4vjQ--10
NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=neuroshield-1f560.firebaseapp.com
NEXT_PUBLIC_FIREBASE_DATABASE_URL=https://neuroshield-1f560-default-rtdb.firebaseio.com
NEXT_PUBLIC_FIREBASE_PROJECT_ID=neuroshield-1f560
NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=neuroshield-1f560.appspot.com
NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=579168981924
NEXT_PUBLIC_FIREBASE_APP_ID=1:579168981924:web:c93dfe74a52637e47f2731
NEXT_PUBLIC_FIREBASE_MEASUREMENT_ID=G-8V22R62ZNG
GOOGLE_API_KEY=AIzaSyCn8kkGvXN9KhGXW4FwyUt7Yy2XSs9k-XI
GEMINI_API_KEY=AIzaSyCn8kkGvXN9KhGXW4FwyUt7Yy2XSs9k-XI
DEEPSEEK_API_KEY=sk-f89f87e882634168993aec2e66cce597
VIRUSTOTAL_API_KEY=f98acea8b4e197c4145ffc686a84a255a5c246f3e54d24850f36b8e54bb24b3b
NEXT_PUBLIC_ADMIN_EMAIL=admin@neuroshield.io
EMBER_API_URL=https://YOUR-RENDER-URL.onrender.com
FIREBASE_SERVICE_ACCOUNT=<Copy from your .env file>
```

⚠️ **Replace `YOUR-RENDER-URL` with actual Render URL!**
⚠️ **Get FIREBASE_SERVICE_ACCOUNT from your local .env file!**

---

## ⚡ Quick Commands

```bash
# Push to GitHub
git add .
git commit -m "Deploy to production"
git push origin main

# Test Render API (after deployment)
curl https://your-render-url.onrender.com/health

# Test local before deploying
python web_scanner.py
cd Neuroshield && npm run dev
```

---

## 🎯 Demo Checklist Tomorrow

- [ ] Wake up Render 5 min before demo (visit URL)
- [ ] Have 2-3 test .exe files ready
- [ ] Test scan beforehand
- [ ] Have backup localhost running
- [ ] Prepare talking points about EMBER model

---

## 📞 Support Links

- **Render Dashboard**: https://dashboard.render.com
- **Vercel Dashboard**: https://vercel.com/dashboard
- **Firebase Console**: https://console.firebase.google.com

---

## 🔥 Important Notes

1. **Render Free Tier**: Sleeps after 15 min → First request takes 60 sec
2. **Vercel**: Unlimited deployments on free tier
3. **File Size**: Max 100MB for EMBER model
4. **Scan Speed**: 2-5 seconds (after Render wakes up)

---

Good luck with your demo! 🚀
