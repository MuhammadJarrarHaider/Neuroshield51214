# NeuroShield Deployment Checklist

Use this checklist to ensure smooth deployment.

---

## Pre-Deployment

### Files & Repository
- [ ] All code committed to git
- [ ] Model files present (`xgboost_model.pkl`, `scaler.pkl`)
- [ ] `render.yaml` in repository root
- [ ] `vercel.json` in repository root
- [ ] `Neuroshield/.env.production` configured
- [ ] Repository pushed to GitHub

### Accounts & Access
- [ ] GitHub account with repository access
- [ ] Render account created
- [ ] Vercel account created
- [ ] Firebase project created and configured
- [ ] API keys obtained (VirusTotal, Google/Gemini)

### Validation
- [ ] Run `python check_deployment_ready.py` - all checks pass
- [ ] Local backend works: `python web_scanner.py`
- [ ] Local frontend works: `cd Neuroshield && npm run dev`
- [ ] Test file scanning locally

---

## Backend Deployment (Render)

### Setup
- [ ] Go to https://dashboard.render.com/
- [ ] Click "New +" → "Web Service"
- [ ] Connect GitHub repository
- [ ] Verify Render detects `render.yaml`
- [ ] Click "Create Web Service"

### Verification
- [ ] Deployment completes successfully (2-3 minutes)
- [ ] Copy backend URL (e.g., `https://neuroshield-backend-xxxx.onrender.com`)
- [ ] Health check passes: `curl https://your-backend.onrender.com/health`
- [ ] Info endpoint works: `curl https://your-backend.onrender.com/info`
- [ ] Test endpoint responds: `curl https://your-backend.onrender.com/test`

### Troubleshooting (if needed)
- [ ] Check Render logs for errors
- [ ] Verify model files are in repository
- [ ] Check Python version (3.11)
- [ ] Verify all dependencies installed

---

## Frontend Configuration

### Update Environment Variables
- [ ] Edit `Neuroshield/.env.production`
- [ ] Replace `EMBER_API_URL` with your Render backend URL
- [ ] Verify all Firebase variables are correct
- [ ] Verify all API keys are present
- [ ] Commit and push changes

---

## Frontend Deployment (Vercel)

### Setup
- [ ] Go to https://vercel.com/new
- [ ] Import GitHub repository
- [ ] Set Framework Preset: Next.js
- [ ] Set Root Directory: `Neuroshield`
- [ ] Configure environment variables (copy from `.env.production`)

### Environment Variables to Add
- [ ] `EMBER_API_URL` (your Render URL)
- [ ] `NEXT_PUBLIC_FIREBASE_API_KEY`
- [ ] `NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN`
- [ ] `NEXT_PUBLIC_FIREBASE_DATABASE_URL`
- [ ] `NEXT_PUBLIC_FIREBASE_PROJECT_ID`
- [ ] `NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET`
- [ ] `NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID`
- [ ] `NEXT_PUBLIC_FIREBASE_APP_ID`
- [ ] `NEXT_PUBLIC_FIREBASE_MEASUREMENT_ID`
- [ ] `GOOGLE_API_KEY`
- [ ] `VIRUSTOTAL_API_KEY`
- [ ] `DEEPSEEK_API_KEY`
- [ ] `GEMINI_API_KEY`
- [ ] `NEXT_PUBLIC_ADMIN_EMAIL`
- [ ] `ADMIN_GATE_PASSWORD`
- [ ] `FIREBASE_SERVICE_ACCOUNT`

### Deploy
- [ ] Click "Deploy"
- [ ] Wait for deployment (2-3 minutes)
- [ ] Copy frontend URL (e.g., `https://your-app.vercel.app`)

### Verification
- [ ] Frontend loads without errors
- [ ] No console errors in browser
- [ ] Firebase connection works
- [ ] Can access login page

---

## Post-Deployment Testing

### Authentication
- [ ] Sign up with new account
- [ ] Receive verification email
- [ ] Email verification works
- [ ] Can log in after verification
- [ ] Can log out

### File Scanning
- [ ] Upload a test PE file (.exe or .dll)
- [ ] Scan completes successfully
- [ ] Results display correctly
- [ ] Threat severity shown
- [ ] Report can be downloaded

### URL Scanning
- [ ] Enter a test URL
- [ ] Scan completes successfully
- [ ] VirusTotal results display
- [ ] Threat label shown correctly

### Admin Features
- [ ] Access admin gate: `/auth/admin-gate`
- [ ] Enter admin password
- [ ] Can access admin dashboard
- [ ] User list displays
- [ ] Can view reports
- [ ] Admin timeout works (3 minutes)

### Mobile Testing
- [ ] Open on mobile device
- [ ] Bottom navigation works
- [ ] File upload works on mobile
- [ ] All pages responsive

---

## Performance & Monitoring

### Backend (Render)
- [ ] Check Render metrics dashboard
- [ ] Verify CPU usage is normal
- [ ] Verify memory usage is acceptable
- [ ] Check response times
- [ ] Review logs for errors

### Frontend (Vercel)
- [ ] Check Vercel analytics
- [ ] Verify function execution times
- [ ] Check error rates
- [ ] Monitor bandwidth usage

### Firebase
- [ ] Check Firebase usage dashboard
- [ ] Verify auth operations working
- [ ] Check Firestore read/write counts
- [ ] Ensure within quota limits

---

## Security Verification

### Access Control
- [ ] Email verification required for new users
- [ ] Unverified users redirected to verification page
- [ ] Admin gate requires password
- [ ] Rate limiting works on admin gate
- [ ] Admin timeout works after 3 minutes inactivity

### Data Protection
- [ ] All API keys secured in environment variables
- [ ] Firebase service account not exposed
- [ ] HTTPS enforced on all connections
- [ ] CORS configured correctly

### Firestore Rules
- [ ] Users can only read their own data
- [ ] Admins can read all data
- [ ] Security rules tested

---

## Optional Enhancements

### Custom Domain
- [ ] Add custom domain in Vercel
- [ ] Configure DNS records
- [ ] Add custom domain in Render (for API)
- [ ] Update `EMBER_API_URL` if using custom API domain
- [ ] SSL certificate auto-generated

### Monitoring & Alerts
- [ ] Set up uptime monitoring (e.g., UptimeRobot)
- [ ] Configure error alerts
- [ ] Set up Firebase quota alerts
- [ ] Monitor costs

### Backup & Recovery
- [ ] Configure Firebase automated backups
- [ ] Document recovery procedures
- [ ] Test backup restoration

### CI/CD
- [ ] Configure auto-deploy on git push
- [ ] Set up staging environment
- [ ] Configure deployment previews

---

## Documentation

### Update Documentation
- [ ] Update README with production URLs
- [ ] Document any custom configurations
- [ ] Update team on deployment status

### Share Access
- [ ] Share Vercel project access with team
- [ ] Share Render service access with team
- [ ] Share Firebase project access with team
- [ ] Document admin credentials securely

---

## Final Verification

### Smoke Test
- [ ] Visit production URL
- [ ] Sign up as new user
- [ ] Verify email
- [ ] Upload and scan a file
- [ ] Scan a URL
- [ ] Download report
- [ ] Log out and log back in

### Load Test (Optional)
- [ ] Test with multiple concurrent users
- [ ] Verify performance under load
- [ ] Check for memory leaks
- [ ] Monitor response times

### Browser Compatibility
- [ ] Test on Chrome
- [ ] Test on Firefox
- [ ] Test on Safari
- [ ] Test on Edge
- [ ] Test on mobile browsers

---

## Rollback Plan (If Needed)

### If Backend Fails
- [ ] Check Render logs
- [ ] Revert to previous deployment in Render
- [ ] Fix issues locally
- [ ] Redeploy

### If Frontend Fails
- [ ] Check Vercel logs
- [ ] Revert to previous deployment in Vercel
- [ ] Fix issues locally
- [ ] Redeploy

---

## Success Criteria

✅ **Backend**: Health check passes, scans work
✅ **Frontend**: Loads without errors, all features work
✅ **Integration**: Frontend connects to backend successfully
✅ **Authentication**: Sign up, verification, login work
✅ **Scanning**: File and URL scanning work
✅ **Admin**: Admin dashboard accessible and functional
✅ **Mobile**: Responsive design works on mobile
✅ **Security**: All security features active
✅ **Performance**: Response times acceptable

---

## Post-Deployment

### Immediate
- [ ] Announce deployment to team
- [ ] Monitor for first 24 hours
- [ ] Address any issues quickly

### First Week
- [ ] Monitor usage patterns
- [ ] Check for errors in logs
- [ ] Gather user feedback
- [ ] Optimize based on metrics

### Ongoing
- [ ] Regular security updates
- [ ] Monitor costs
- [ ] Scale as needed
- [ ] Backup regularly

---

## Support Contacts

- **Render Support**: https://render.com/docs/support
- **Vercel Support**: https://vercel.com/support
- **Firebase Support**: https://firebase.google.com/support

---

## Notes

Use this space to document any deployment-specific notes:

```
Deployment Date: _______________
Backend URL: _______________
Frontend URL: _______________
Issues Encountered: _______________
Resolution: _______________
```

---

**Status**: Ready for deployment ✅

Follow this checklist step-by-step for a smooth deployment experience!
