# Quick Deploy to Vercel

## Method 1: Deploy via Vercel CLI (Fastest)

### Install Vercel CLI
```bash
npm install -g vercel
```

### Login to Vercel
```bash
vercel login
```

### Deploy from Neuroshield folder
```bash
cd Neuroshield
vercel
```

Follow the prompts:
- Set up and deploy? **Y**
- Which scope? Select your account
- Link to existing project? **N** (first time) or **Y** (subsequent deploys)
- What's your project's name? **neuroshield** (or your preferred name)
- In which directory is your code located? **./** (current directory)
- Want to override settings? **N**

### Add Environment Variables
```bash
vercel env add NEXT_PUBLIC_FIREBASE_API_KEY
vercel env add NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN
vercel env add NEXT_PUBLIC_FIREBASE_PROJECT_ID
vercel env add NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET
vercel env add NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID
vercel env add NEXT_PUBLIC_FIREBASE_APP_ID
vercel env add GOOGLE_API_KEY
vercel env add VIRUSTOTAL_API_KEY
vercel env add GEMINI_API_KEY
vercel env add FIREBASE_SERVICE_ACCOUNT
vercel env add EMBER_API_URL
```

### Deploy to Production
```bash
vercel --prod
```

---

## Method 2: Deploy via Vercel Dashboard (Easiest)

1. Go to https://vercel.com/new
2. Import your Git repository
3. Set root directory to `Neuroshield`
4. Add environment variables (see VERCEL_DEPLOYMENT_GUIDE.md)
5. Click Deploy

---

## Method 3: Deploy via GitHub Integration (Recommended for CI/CD)

1. Push your code to GitHub
2. Connect repository to Vercel
3. Every push to `main` branch will auto-deploy
4. Pull requests get preview deployments

---

## After Deployment

1. **Get your URL**: `https://your-project.vercel.app`
2. **Update Firebase**: Add domain to authorized domains
3. **Deploy Python Backend**: See VERCEL_DEPLOYMENT_GUIDE.md Part 2
4. **Update EMBER_API_URL**: Add backend URL to Vercel env vars
5. **Redeploy**: `vercel --prod` or push to trigger auto-deploy

---

## Quick Commands

```bash
# Deploy to preview
vercel

# Deploy to production
vercel --prod

# View logs
vercel logs

# List deployments
vercel ls

# Remove deployment
vercel rm [deployment-url]

# Open project in browser
vercel open
```

---

## Troubleshooting

### Build fails?
```bash
# Test build locally first
npm run build
```

### Environment variables not working?
```bash
# List all env vars
vercel env ls

# Pull env vars to local
vercel env pull
```

### Need to redeploy?
```bash
# Redeploy latest
vercel --prod --force
```

---

That's it! Your app should be live in minutes. 🚀
