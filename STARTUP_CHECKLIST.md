# Startup Checklist - Before Scanning Files

## ✅ Pre-Flight Checklist

Follow these steps **in order** before attempting to scan files:

### Step 1: Verify Python Dependencies
```bash
pip install -r requirements.txt
```

**Expected:** All packages install successfully

---

### Step 2: Start Python EMBER API
```bash
python web_scanner.py
```

**Expected Output:**
```
==================================================
EMBER Malware Scanner - Web Interface
==================================================
Loading model...
Scanner ready! Features: 692

🌐 Open your browser to: http://127.0.0.1:5000
Press Ctrl+C to stop
```

**✅ Checkpoint:** You should see "Scanner ready! Features: 692"

**❌ If you see errors:**
- Check if port 5000 is already in use
- Verify model files exist: `xgboost_model.pkl`, `scaler.pkl`
- Check Python version (3.8+)
- Reinstall dependencies

---

### Step 3: Test Python API
Open a **new terminal** and run:
```bash
python test_api_speed.py C:\Windows\System32\notepad.exe
```

**Expected Output:**
```
Testing API with file: C:\Windows\System32\notepad.exe

1. Testing health endpoint...
   Health check: 15.23ms - {'status': 'healthy', 'scanner': True}

2. Testing file scan...
   Scan completed: 1234.56ms
   Verdict: Benign
   Malware probability: 2.3%
   Threat severity: None

✓ Total time: 1234.56ms
✓ Scan speed is good!
```

**✅ Checkpoint:** Scan completes in under 5 seconds

**❌ If you see errors:**
- "Connection refused" → Python API not running
- "File not found" → Use a valid file path
- Slow (>5 seconds) → Check system resources

---

### Step 4: Verify Python API Health
Open browser: http://localhost:5000/health

**Expected Response:**
```json
{
  "status": "healthy",
  "scanner": true
}
```

**✅ Checkpoint:** Status is "healthy" and scanner is true

---

### Step 5: Start Next.js Development Server
Open a **new terminal**:
```bash
cd Neuroshield
npm run dev
```

**Expected Output:**
```
- ready started server on 0.0.0.0:9002, url: http://localhost:9002
- Local:        http://localhost:9002
- Environments: .env.local
```

**✅ Checkpoint:** Server starts on port 9002

**❌ If you see errors:**
- Port 9002 in use → Kill the process or use different port
- Module not found → Run `npm install`
- Build errors → Check for TypeScript errors

---

### Step 6: Verify Website Loads
Open browser: http://localhost:9002

**Expected:** Website loads successfully

**✅ Checkpoint:** You can see the homepage

---

### Step 7: Login to Website
1. Click "Login" button
2. Enter your credentials
3. Verify you're logged in

**✅ Checkpoint:** You see your username/profile

**❌ If login fails:**
- Check Firebase configuration
- Verify `.env.local` has correct Firebase keys
- Check browser console for errors

---

### Step 8: Navigate to File Scan
Click "File Scan" in the navigation menu

**Expected:** File upload page loads

**✅ Checkpoint:** You see the file upload area

---

### Step 9: Test File Upload (Small File First)
1. Upload a small system file (e.g., notepad.exe)
2. Click "Initiate Scan"
3. Wait for results

**Expected:**
- Scan completes in 2-5 seconds
- Results display on screen
- PDF automatically downloads
- Toast notification appears

**✅ Checkpoint:** All of the above happen successfully

---

### Step 10: Verify PDF Report
1. Check your browser's downloads folder
2. Find file: `NeuroShield_Report_<filename>.pdf`
3. Open the PDF

**Expected PDF Contents:**
- Title: NeuroShield Scan Report
- Scan summary
- EMBER AI analysis
- File information
- File hashes

**✅ Checkpoint:** PDF looks professional and complete

---

## 🎯 Final Verification

All systems are GO if:
- ✅ Python API running on port 5000
- ✅ Python API health check passes
- ✅ Test scan completes successfully
- ✅ Next.js running on port 9002
- ✅ Website loads correctly
- ✅ User can login
- ✅ File upload works
- ✅ Scan completes and shows results
- ✅ PDF auto-downloads
- ✅ Manual download buttons work

---

## 🚨 Common Startup Issues

### Issue 1: Python API Won't Start
**Symptoms:**
- "Address already in use"
- "Port 5000 is already allocated"

**Solution:**
```bash
# Windows: Find and kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Then restart
python web_scanner.py
```

---

### Issue 2: Model Files Missing
**Symptoms:**
- "FileNotFoundError: xgboost_model.pkl"
- "FileNotFoundError: scaler.pkl"

**Solution:**
- Verify files exist in project root
- Check file names are correct
- Re-download model files if needed

---

### Issue 3: Next.js Won't Start
**Symptoms:**
- "Port 9002 is already in use"
- "Module not found"

**Solution:**
```bash
# Kill process on port 9002 (Windows)
netstat -ano | findstr :9002
taskkill /PID <PID> /F

# Reinstall dependencies
cd Neuroshield
npm install

# Try again
npm run dev
```

---

### Issue 4: CORS Errors
**Symptoms:**
- "CORS policy: No 'Access-Control-Allow-Origin' header"

**Solution:**
- Verify Python API has CORS enabled (it should by default)
- Check `web_scanner.py` has `CORS(app)`
- Restart Python API

---

### Issue 5: Login Fails
**Symptoms:**
- "Firebase: Error (auth/...)"
- Cannot login to website

**Solution:**
- Check `Neuroshield/.env.local` has Firebase config
- Verify Firebase project is active
- Check browser console for specific error

---

## 📋 Quick Reference

### Terminal 1: Python API
```bash
python web_scanner.py
# Keep this running
```

### Terminal 2: Next.js
```bash
cd Neuroshield
npm run dev
# Keep this running
```

### Terminal 3: Testing (Optional)
```bash
python test_api_speed.py <file_path>
```

### Browser URLs
- Python API: http://localhost:5000
- Python Health: http://localhost:5000/health
- Website: http://localhost:9002

---

## 🔄 Restart Procedure

If something goes wrong:

1. **Stop everything:**
   - Press Ctrl+C in Python terminal
   - Press Ctrl+C in Next.js terminal
   - Close browser tabs

2. **Wait 5 seconds**

3. **Start Python API first:**
   ```bash
   python web_scanner.py
   ```
   Wait for "Scanner ready!"

4. **Start Next.js second:**
   ```bash
   cd Neuroshield
   npm run dev
   ```
   Wait for "ready started server"

5. **Open browser:**
   http://localhost:9002

6. **Try again**

---

## 📞 Need Help?

If you've followed all steps and still have issues:

1. **Check logs:**
   - Python terminal output
   - Next.js terminal output
   - Browser console (F12)

2. **Read documentation:**
   - ERROR_MESSAGES.md
   - TROUBLESHOOTING.md
   - QUICK_START.md

3. **Verify setup:**
   - All files present
   - Dependencies installed
   - Ports not in use
   - No firewall blocking

4. **Test components:**
   - Python API independently
   - Website independently
   - Then together

---

## ✅ Success Indicators

You know everything is working when:
1. Python terminal shows "Scanner ready! Features: 692"
2. http://localhost:5000/health returns healthy status
3. Next.js terminal shows "ready started server"
4. Website loads at http://localhost:9002
5. You can login successfully
6. File upload page loads
7. Test scan completes in 2-5 seconds
8. Results display correctly
9. PDF auto-downloads
10. No errors in any console

**If all 10 are true, you're ready to scan files! 🚀**
