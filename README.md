# 🛡️ NeuroShield - AI-Powered Malware Detection Platform

> Enterprise-grade malware detection combining EMBER XGBoost ML model with real-time threat intelligence.

[![Deploy Status](https://img.shields.io/badge/deploy-ready-brightgreen)]()
[![Python](https://img.shields.io/badge/python-3.11-blue)]()
[![Next.js](https://img.shields.io/badge/next.js-14-black)]()
[![License](https://img.shields.io/badge/license-proprietary-red)]()

---

## 🚀 Quick Deploy

**Deploy in 10 minutes!**

```bash
# 1. Check readiness
python check_deployment_ready.py

# 2. Push to GitHub
git push origin main

# 3. Deploy backend to Render (auto-detects render.yaml)
# 4. Deploy frontend to Vercel (auto-detects Next.js)
```

📖 **Full Guide**: See [`QUICK_DEPLOY.md`](QUICK_DEPLOY.md)

---

## ✨ Features

### 🔍 Core Scanning
- **File Scanning**: PE files (.exe, .dll, .sys) analyzed with EMBER XGBoost model
- **URL Scanning**: Real-time phishing/malware detection via VirusTotal
- **Threat Severity**: Critical/High/Medium/Low/Clean classification
- **7% Detection Threshold**: Optimized for accuracy

### 🤖 AI Intelligence
- **Google Gemini**: Threat trend analysis and insights
- **EMBER Model**: 692-feature PE file analysis
- **VirusTotal Integration**: 70+ antivirus engine results
- **Report Generation**: Auto PDF/DOCX with scan results

### 👥 User Management
- **Email Verification**: Required for all signups
- **Role-Based Access**: Admin and user roles
- **Admin Dashboard**: User management, system monitoring
- **Admin Gate**: Password-protected admin access with rate limiting

### 🎨 Modern UI
- **Cosmic Theme**: Futuristic purple-black design with neon accents
- **3D Effects**: Starfield background, particle animations
- **Mobile Responsive**: Bottom nav for mobile, sidebar for desktop
- **Dark Mode**: Optimized for low-light environments

### 🔌 Browser Extension
- **Chrome/Edge**: Real-time file and URL scanning
- **Auto-Scan**: Downloads checked automatically
- **Lightweight**: Minimal performance impact

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Browser                         │
└────────────────────┬────────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         │                       │
┌────────▼────────┐    ┌────────▼────────┐
│   Vercel        │    │   Firebase      │
│   (Frontend)    │◄───┤   Auth/Firestore│
│   Next.js 14    │    │                 │
└────────┬────────┘    └─────────────────┘
         │
         │ HTTPS API Calls
         │
┌────────▼────────┐
│   Render        │
│   (Backend)     │
│   Python Flask  │
│   EMBER Model   │
│   XGBoost       │
└─────────────────┘
```

---

## 📦 Tech Stack

### Frontend
- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **UI**: Radix UI + Shadcn components
- **Animations**: Framer Motion
- **State**: React Context API

### Backend
- **API**: Python Flask with CORS
- **ML Model**: XGBoost (EMBER dataset)
- **Features**: 692 PE file features
- **Deployment**: Render (containerized)

### Database & Auth
- **Firebase Auth**: Email/password authentication
- **Firestore**: User data, scan reports
- **Security Rules**: Role-based access control

### AI & APIs
- **Google Gemini**: Threat intelligence (Genkit)
- **VirusTotal**: URL/file scanning
- **EMBER**: Custom malware detection model

---

## 🚀 Deployment

### Prerequisites
- [x] GitHub account
- [x] Render account (backend)
- [x] Vercel account (frontend)
- [x] Firebase project
- [x] API keys (VirusTotal, Google/Gemini)

### Quick Deploy (10 min)
1. **Backend to Render**: [`QUICK_DEPLOY.md`](QUICK_DEPLOY.md) Step 1
2. **Frontend to Vercel**: [`QUICK_DEPLOY.md`](QUICK_DEPLOY.md) Step 2

### Detailed Guide
See [`DEPLOYMENT_GUIDE.md`](DEPLOYMENT_GUIDE.md) for:
- Step-by-step instructions
- Environment variable setup
- Custom domain configuration
- Troubleshooting
- Monitoring & scaling

---

## 💻 Local Development

### Backend (Python)
```bash
# Install dependencies
pip install -r requirements.txt

# Run Flask API
python web_scanner.py --host 0.0.0.0 --port 5000
```

### Frontend (Next.js)
```bash
cd Neuroshield

# Install dependencies
npm install

# Run dev server
npm run dev
```

Visit: http://localhost:9002

---

## 📁 Project Structure

```
neuroshield/
├── 🐍 Backend (Python)
│   ├── malware_scanner.py          # EMBER model scanner
│   ├── web_scanner.py              # Flask API
│   ├── requirements.txt            # Python dependencies
│   ├── xgboost_model.pkl          # Trained model (692 features)
│   ├── scaler.pkl                 # StandardScaler
│   └── render.yaml                # Render deployment config
│
├── ⚛️  Frontend (Next.js)
│   └── Neuroshield/
│       ├── src/
│       │   ├── app/               # Pages & API routes
│       │   ├── components/        # React components
│       │   ├── contexts/          # Auth context
│       │   ├── lib/               # Firebase, utils
│       │   └── ai/                # Genkit flows
│       ├── public/                # Static assets
│       ├── .env.production        # Production env vars
│       └── package.json
│
├── 📚 Documentation
│   ├── QUICK_DEPLOY.md            # 10-min deploy guide
│   ├── DEPLOYMENT_GUIDE.md        # Detailed deployment
│   ├── README_DEPLOYMENT.md       # Deployment overview
│   └── check_deployment_ready.py  # Pre-deploy checker
│
└── ⚙️  Configuration
    ├── vercel.json                # Vercel config
    ├── render.yaml                # Render config
    └── .gitignore                 # Git ignore rules
```

---

## 🔐 Security Features

- ✅ **Email Verification**: Required for all users
- ✅ **Admin Gate**: Password-protected with rate limiting (5 attempts/min)
- ✅ **HTTPS**: Enforced on all connections
- ✅ **CORS**: Configured for frontend-backend communication
- ✅ **Firestore Rules**: Role-based data access
- ✅ **Environment Variables**: Secrets stored securely
- ✅ **Admin Timeout**: 3-minute inactivity logout

---

## 📊 Model Details

### EMBER XGBoost Model
- **Features**: 692 (histogram, entropy, strings, PE headers, sections)
- **Threshold**: 7% malware probability
- **Accuracy**: Optimized for production use
- **File Types**: PE files (.exe, .dll, .sys, .scr, .com)
- **Max Size**: 100MB

### Threat Severity Levels
- **Critical**: >50% malware probability
- **High**: 35-50% probability
- **Medium**: 20-35% probability
- **Low**: 7-20% probability
- **Clean**: <7% probability

---

## 🧪 Testing

### Pre-Deployment Check
```bash
python check_deployment_ready.py
```

### Backend Health Check
```bash
curl http://localhost:5000/health
curl http://localhost:5000/info
```

### Frontend Testing
```bash
cd Neuroshield
npm run build
npm start
```

---

## 📈 Monitoring

### Render (Backend)
- Dashboard → Service → Metrics
- CPU, Memory, Response time
- Logs for debugging

### Vercel (Frontend)
- Dashboard → Project → Analytics
- Function execution time
- Error rates, bandwidth

### Firebase
- Console → Usage
- Auth, Firestore operations
- Quota monitoring

---

## 💰 Pricing

### Free Tier (Testing)
- **Render**: Free (512MB RAM, spins down after 15 min)
- **Vercel**: Free (100GB bandwidth, 100hrs functions)
- **Firebase**: Spark plan (free)

### Production (Recommended)
- **Render Starter**: $7/month (always on)
- **Vercel Pro**: $20/month (better performance)
- **Firebase Blaze**: Pay-as-you-go

---

## 🆘 Troubleshooting

### Backend Issues
```bash
# Check if backend is running
curl https://your-backend.onrender.com/health

# View Render logs
# Dashboard → Service → Logs
```

### Frontend Issues
```bash
# Verify environment variables
# Vercel Dashboard → Project → Settings → Environment Variables

# Check EMBER_API_URL is set correctly
```

### Common Problems
- **Backend not responding**: Check Render logs, ensure model files present
- **Frontend can't connect**: Verify `EMBER_API_URL` in Vercel
- **Build fails**: Check environment variables, review build logs
- **Slow first request**: Render free tier spins down (upgrade to paid)

---

## 📚 Documentation

- **Quick Deploy**: [`QUICK_DEPLOY.md`](QUICK_DEPLOY.md)
- **Full Deployment**: [`DEPLOYMENT_GUIDE.md`](DEPLOYMENT_GUIDE.md)
- **Frontend Docs**: [`Neuroshield/README.md`](Neuroshield/README.md)
- **Deployment Overview**: [`README_DEPLOYMENT.md`](README_DEPLOYMENT.md)

### External Resources
- [Render Docs](https://render.com/docs)
- [Vercel Docs](https://vercel.com/docs)
- [Firebase Docs](https://firebase.google.com/docs)
- [Next.js Docs](https://nextjs.org/docs)

---

## 🎯 Roadmap

- [ ] Real-time scanning dashboard
- [ ] Advanced threat analytics
- [ ] Multi-file batch scanning
- [ ] API rate limiting improvements
- [ ] Enhanced reporting features
- [ ] Mobile app (React Native)

---

## 📄 License

Proprietary - All rights reserved

---

## 🚀 Get Started

```bash
# 1. Check deployment readiness
python check_deployment_ready.py

# 2. Follow quick deploy guide
cat QUICK_DEPLOY.md

# 3. Deploy and test!
```

**Questions?** See [`DEPLOYMENT_GUIDE.md`](DEPLOYMENT_GUIDE.md) for detailed help.

---

**Built with ❤️ for cybersecurity professionals**
