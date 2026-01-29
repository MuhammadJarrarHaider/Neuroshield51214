# Quick Deploy Guide - NeuroShield

Deploy in 10 minutes! 🚀

## Step 1: Deploy Backend to Render (5 min)

1. **Push to GitHub**:
   ```bash
   git add .
   git commit -m "Ready for deployment"
   git push origin main
   ```

2. **Create Render Service**:
   - Go to https://dashboard.render.com/
   - Click "New +" → "Web Service"
   - Connect your GitHub repo
   - Render auto-detects `render.yaml`
   - Click "Create Web Service"

3. **Copy Backend URL**:
   - Wait for deployment (2-3 minutes)
   - Copy URL: `https://neuroshield-backend-XXXX.onrender.com`

## Step 2: Deploy Frontend to Vercel (5 min)

1. **Update Backend URL**:
   - Edit `Neuroshield/.env.production`
   - Replace `EMBER_API_URL` with your Render URL

2. **Deploy to Vercel**:
   - Go to https://vercel.com/new
   - Import your GitHub repo
   - Set Root Directory: `Neuroshield`
   - Add environment variables from `.env.production`
   - Click "Deploy"

3. **Done!** 🎉
   - Frontend: `https://your-app.vercel.app`
   - Backend: `https://your-backend.onrender.com`

## Step 3: Test (1 min)

```bash
# Test backend
curl https://your-backend.onrender.com/health

# Test frontend
# Visit your Vercel URL and try file scanning
```

## Troubleshooting

**Backend not responding?**
- Check Render logs in dashboard
- Ensure model files are in repo

**Frontend can't connect?**
- Verify `EMBER_API_URL` in Vercel environment variables
- Redeploy after updating env vars

**Need help?**
- See full guide: `DEPLOYMENT_GUIDE.md`
