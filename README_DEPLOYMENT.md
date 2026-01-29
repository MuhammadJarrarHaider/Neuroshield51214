# NeuroShield - Deployment Ready

## 🚀 Quick Links

- **Quick Deploy**: See `QUICK_DEPLOY.md` (10 minutes)
- **Full Guide**: See `DEPLOYMENT_GUIDE.md` (detailed)
- **Local Development**: See below

---

## 📦 What's Included

### Backend (Python Flask)
- `malware_scanner.py` - EMBER XGBoost malware detection
- `web_scanner.py` - Flask API with CORS
- `requirements.txt` - Python dependencies
- `render.yaml` - Render deployment config
- Model files: `xgboost_model.pkl`, `scaler.pkl`

### Frontend (Next.js)
- `Neuroshield/` - Complete Next.js application
- `Neuroshield/.env.production` - Production environment variables
- `vercel.json` - Vercel deployment config

---

## 🏗️ Architecture

```
┌─────────────────┐
│   Vercel        │
│   (Frontend)    │
│   Next.js 14    │
└────────┬────────┘
         │
         │ HTTPS
         │
┌────────▼────────┐
│   Render        │
│   (Backend)     │
│   Python Flask  │
│   EMBER Model   │
└─────────────────┘
```

---

## 🔧 Local Development

### Backend
```bash
# Install dependencies
pip install -r requirements.txt

# Run server
python web_scanner.py --host 0.0.0.0 --port 5000
```

### Frontend
```bash
cd Neuroshield

# Install dependencies
npm install

# Run development server
npm run dev
```

Visit: http://localhost:9002

---

## 🌐 Deployment

### Option 1: Quick Deploy (Recommended)
Follow `QUICK_DEPLOY.md` - takes 10 minutes

### Option 2: Manual Deploy
Follow `DEPLOYMENT_GUIDE.md` - detailed step-by-step

---

## 📋 Pre-Deployment Checklist

- [ ] Model files present (`xgboost_model.pkl`, `scaler.pkl`)
- [ ] GitHub repository created and pushed
- [ ] Render account created
- [ ] Vercel account created
- [ ] Firebase project configured
- [ ] API keys ready (VirusTotal, Google/Gemini)

---

## 🔑 Environment Variables

### Required for Backend (Render)
- `PORT` - Auto-set by Render
- `PYTHON_VERSION` - Set in `render.yaml`

### Required for Frontend (Vercel)
- `EMBER_API_URL` - **CRITICAL**: Your Render backend URL
- `NEXT_PUBLIC_FIREBASE_*` - Firebase config (8 variables)
- `GOOGLE_API_KEY` - For Gemini AI
- `VIRUSTOTAL_API_KEY` - For URL scanning
- `GEMINI_API_KEY` - For threat trends
- `FIREBASE_SERVICE_ACCOUNT` - For admin operations
- `ADMIN_GATE_PASSWORD` - Admin access

See `Neuroshield/.env.production` for complete list.

---

## 🧪 Testing

### Test Backend
```bash
# Health check
curl https://your-backend.onrender.com/health

# Scanner info
curl https://your-backend.onrender.com/info

# Quick test
curl https://your-backend.onrender.com/test
```

### Test Frontend
1. Visit your Vercel URL
2. Sign up / Log in
3. Upload test file
4. Verify scan results

---

## 📊 Monitoring

### Render (Backend)
- Dashboard → Service → Metrics
- View logs, CPU, memory usage

### Vercel (Frontend)
- Dashboard → Project → Analytics
- Monitor function execution, errors

### Firebase
- Console → Usage
- Check auth, Firestore operations

---

## 💰 Costs

### Free Tier (Good for testing)
- **Render**: Free (512MB RAM, spins down after 15 min)
- **Vercel**: Free (100GB bandwidth, 100hrs functions)
- **Firebase**: Free (Spark plan)

### Production (Recommended)
- **Render Starter**: $7/month (always on, 512MB RAM)
- **Vercel Pro**: $20/month (better performance)
- **Firebase Blaze**: Pay-as-you-go

---

## 🔒 Security

- ✅ HTTPS enabled (automatic)
- ✅ Environment variables secured
- ✅ CORS configured
- ✅ Rate limiting on admin endpoints
- ✅ Firebase security rules active
- ✅ Admin gate password protected

---

## 🆘 Support

**Issues?**
1. Check `DEPLOYMENT_GUIDE.md` troubleshooting section
2. Review Render/Vercel logs
3. Verify environment variables

**Common Issues**:
- Backend not responding → Check Render logs
- Frontend errors → Verify `EMBER_API_URL`
- Build fails → Check environment variables

---

## 📝 Project Structure

```
neuroshield/
├── malware_scanner.py          # EMBER model scanner
├── web_scanner.py              # Flask API
├── requirements.txt            # Python deps
├── render.yaml                 # Render config
├── xgboost_model.pkl          # Trained model
├── scaler.pkl                 # Feature scaler
├── vercel.json                # Vercel config
├── DEPLOYMENT_GUIDE.md        # Full deployment guide
├── QUICK_DEPLOY.md            # Quick start guide
└── Neuroshield/               # Next.js frontend
    ├── src/                   # Source code
    ├── public/                # Static assets
    ├── .env.production        # Production env vars
    ├── package.json           # Node deps
    └── next.config.js         # Next.js config
```

---

## 🎯 Next Steps After Deployment

1. **Custom Domain**: Add your domain in Vercel/Render
2. **Monitoring**: Set up alerts for errors
3. **Backup**: Configure Firebase backups
4. **Scale**: Upgrade plans as needed
5. **CI/CD**: Set up automated deployments

---

## 📚 Documentation

- [Render Docs](https://render.com/docs)
- [Vercel Docs](https://vercel.com/docs)
- [Firebase Docs](https://firebase.google.com/docs)
- [Next.js Docs](https://nextjs.org/docs)

---

**Ready to deploy?** Start with `QUICK_DEPLOY.md` 🚀
