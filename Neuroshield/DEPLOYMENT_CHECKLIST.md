# NeuroShield Deployment Checklist

## Pre-Deployment

### Code Preparation
- [ ] All code changes committed
- [ ] No console.log statements in production code (or minimal)
- [ ] All TypeScript errors resolved
- [ ] Build succeeds locally: `npm run build`
- [ ] App runs locally: `npm run dev`
- [ ] All features tested locally

### Environment Variables Ready
- [ ] Firebase API Key
- [ ] Firebase Auth Domain
- [ ] Firebase Project ID
- [ ] Firebase Storage Bucket
- [ ] Firebase Messaging Sender ID
- [ ] Firebase App ID
- [ ] Google/Gemini API Key
- [ ] VirusTotal API Key
- [ ] Firebase Service Account JSON
- [ ] Admin Email configured

### Repository Setup
- [ ] Code pushed to GitHub/GitLab/Bitbucket
- [ ] `.env.local` NOT committed (check .gitignore)
- [ ] `vercel.json` added
- [ ] README updated

---

## Vercel Deployment

### Initial Setup
- [ ] Vercel account created
- [ ] Repository connected to Vercel
- [ ] Root directory set to `Neuroshield`
- [ ] Framework detected as Next.js

### Environment Variables in Vercel
- [ ] All NEXT_PUBLIC_* variables added
- [ ] GOOGLE_API_KEY added
- [ ] VIRUSTOTAL_API_KEY added
- [ ] GEMINI_API_KEY added
- [ ] FIREBASE_SERVICE_ACCOUNT added
- [ ] NEXT_PUBLIC_ADMIN_EMAIL added
- [ ] EMBER_API_URL added (placeholder initially)

### First Deployment
- [ ] Deployment triggered
- [ ] Build completed successfully
- [ ] No build errors
- [ ] Deployment URL received
- [ ] Site loads in browser

---

## Python Backend Deployment

### Choose Platform
- [ ] Platform selected (Render/Railway/Cloud Run)
- [ ] Account created
- [ ] Repository connected

### Backend Configuration
- [ ] Python version specified (3.9+)
- [ ] requirements.txt present
- [ ] Start command configured
- [ ] Port configuration correct
- [ ] Environment variables added (if any)

### Backend Deployment
- [ ] Backend deployed successfully
- [ ] Backend URL obtained
- [ ] Backend accessible via URL
- [ ] API endpoints responding

### Connect Backend to Frontend
- [ ] EMBER_API_URL updated in Vercel
- [ ] Vercel app redeployed
- [ ] Frontend can reach backend
- [ ] CORS configured correctly

---

## Firebase Configuration

### Authentication
- [ ] Vercel domain added to authorized domains
- [ ] Custom domain added (if applicable)
- [ ] Email/Password auth enabled
- [ ] Google auth enabled (if using)

### Firestore
- [ ] Security rules configured
- [ ] Indexes created (if needed)
- [ ] Collections structure verified

### Storage
- [ ] Storage rules configured
- [ ] CORS configured for storage

---

## Testing Production Deployment

### Authentication Tests
- [ ] Sign up works
- [ ] Login works
- [ ] Logout works
- [ ] Password reset works
- [ ] Protected routes work

### File Scanning Tests
- [ ] File upload works
- [ ] File scanning completes
- [ ] Results display correctly
- [ ] Report generation works (PDF)
- [ ] Report generation works (DOCX)
- [ ] Report saves to database

### URL Scanning Tests
- [ ] URL input works
- [ ] URL scanning completes
- [ ] Results display correctly
- [ ] First scan shows proper stats
- [ ] Report generation works
- [ ] Report saves to database

### Dashboard Tests
- [ ] Dashboard loads
- [ ] Recent scans display
- [ ] Threat trends show
- [ ] Statistics accurate
- [ ] Report center works

### Performance Tests
- [ ] Page load times acceptable
- [ ] API response times good
- [ ] No console errors
- [ ] Mobile responsive
- [ ] Cross-browser compatible

---

## Post-Deployment

### Monitoring Setup
- [ ] Vercel analytics enabled
- [ ] Error tracking configured
- [ ] Firebase usage monitoring
- [ ] Backend monitoring setup

### Documentation
- [ ] Deployment documented
- [ ] Environment variables documented
- [ ] API endpoints documented
- [ ] Known issues documented

### Security
- [ ] API keys secured
- [ ] No secrets in code
- [ ] HTTPS enforced
- [ ] CORS properly configured
- [ ] Rate limiting considered

### Custom Domain (Optional)
- [ ] Domain purchased
- [ ] DNS configured
- [ ] Domain added to Vercel
- [ ] SSL certificate active
- [ ] Domain added to Firebase

---

## Maintenance

### Regular Tasks
- [ ] Monitor error logs weekly
- [ ] Check API usage monthly
- [ ] Update dependencies monthly
- [ ] Review security quarterly
- [ ] Backup database regularly

### Updates
- [ ] Test updates locally first
- [ ] Deploy to preview first
- [ ] Test preview deployment
- [ ] Deploy to production
- [ ] Verify production works

---

## Rollback Plan

### If Deployment Fails
1. Check Vercel build logs
2. Check browser console errors
3. Verify environment variables
4. Test locally with production build
5. Rollback to previous deployment if needed

### Rollback Commands
```bash
# List deployments
vercel ls

# Promote previous deployment
vercel promote [deployment-url]

# Or redeploy previous commit
git revert HEAD
git push
```

---

## Support Contacts

- **Vercel Support**: https://vercel.com/support
- **Firebase Support**: https://firebase.google.com/support
- **VirusTotal API**: https://support.virustotal.com

---

## Success Criteria

✅ Frontend deployed and accessible
✅ Backend deployed and responding
✅ Authentication working
✅ File scanning working
✅ URL scanning working
✅ Reports generating correctly
✅ Database saving data
✅ No critical errors
✅ Performance acceptable
✅ Mobile responsive

---

**Deployment Date**: _____________
**Deployed By**: _____________
**Production URL**: _____________
**Backend URL**: _____________

---

🎉 **Congratulations! Your NeuroShield app is live!** 🎉
