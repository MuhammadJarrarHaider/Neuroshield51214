# Common Error Messages and Solutions

## Error: "Cannot connect to EMBER scanner API"

**Full Message:**
```
Cannot connect to EMBER scanner API. Please ensure the Python API is running: python web_scanner.py
```

**Cause:** The Python EMBER API server is not running on port 5000.

**Solution:**
1. Open a new terminal/command prompt
2. Navigate to your project directory
3. Run: `python web_scanner.py`
4. Wait for message: "🌐 Open your browser to: http://127.0.0.1:5000"
5. Try scanning again in the website

---

## Error: "Scan not initiated"

**Cause:** The scan flow encountered an error before starting the scan.

**Solution:**
1. Check if Python API is running
2. Check browser console (F12) for detailed error
3. Verify file type is supported (.exe, .dll, .sys, .scr, .com)
4. Verify file size is under 100MB

---

## Error: "File type not supported"

**Full Message:**
```
File type .txt not supported. Only PE files (.exe, .dll, .sys, .scr, .com) are supported.
```

**Cause:** You're trying to scan a non-executable file.

**Solution:**
Only Windows executable files can be scanned:
- .exe (Executable)
- .dll (Dynamic Link Library)
- .sys (System file)
- .scr (Screen saver)
- .com (Command file)

---

## Error: "File size exceeds limit"

**Full Message:**
```
File size (150.25MB) exceeds EMBER model limit of 100MB.
```

**Cause:** The file is too large.

**Solution:**
- Maximum file size: 100MB
- Try with a smaller file
- Large files may not be suitable for quick scanning

---

## Error: "Failed to extract features"

**Cause:** The file is corrupted or not a valid PE file.

**Solution:**
1. Verify the file is a valid Windows executable
2. Try with a different file
3. Check if the file is corrupted

---

## Error: "You must be logged in to scan files"

**Cause:** User is not authenticated.

**Solution:**
1. Click "Login" button
2. Enter your credentials
3. Try scanning again

---

## Error: "PDF Generation Failed"

**Full Message:**
```
Could not auto-generate PDF report. You can download it manually.
```

**Cause:** PDF generation encountered an error (rare).

**Solution:**
1. Scan results are still displayed
2. Use manual "Download Report" button
3. Choose PDF or DOCX format
4. Check browser console for details

---

## How to Check Python API Status

### Method 1: Terminal
Look for this message in the terminal where you ran `python web_scanner.py`:
```
EMBER Malware Scanner - Web Interface
Loading model...
Scanner ready! Features: 692
🌐 Open your browser to: http://127.0.0.1:5000
```

### Method 2: Browser
Open: http://localhost:5000/health

Should show:
```json
{
  "status": "healthy",
  "scanner": true
}
```

### Method 3: Test Script
```bash
python test_api_speed.py C:\Windows\System32\notepad.exe
```

---

## Debugging Steps

### 1. Check Python API
```bash
# Terminal 1
python web_scanner.py
```

### 2. Check Next.js Server
```bash
# Terminal 2
cd Neuroshield
npm run dev
```

### 3. Check Browser Console
1. Open website: http://localhost:9002
2. Press F12 to open DevTools
3. Go to Console tab
4. Look for error messages

### 4. Check Network Tab
1. Open DevTools (F12)
2. Go to Network tab
3. Upload a file
4. Look for failed requests (red)
5. Click on failed request to see details

---

## Quick Fixes

### Python API Won't Start
```bash
# Install dependencies
pip install -r requirements.txt

# Try again
python web_scanner.py
```

### Next.js Won't Start
```bash
cd Neuroshield
npm install
npm run dev
```

### Port Already in Use
```bash
# Python API (port 5000)
# Find and kill process using port 5000
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Then restart
python web_scanner.py
```

### Clear Browser Cache
1. Press Ctrl+Shift+Delete
2. Clear cached images and files
3. Refresh page (Ctrl+F5)

---

## Still Having Issues?

1. **Read the logs:**
   - Python terminal output
   - Browser console (F12)
   - Network tab in DevTools

2. **Check the documentation:**
   - TROUBLESHOOTING.md
   - QUICK_START.md
   - FILE_SCAN_FLOW_COMPLETE.md

3. **Verify setup:**
   - Python API running on port 5000
   - Next.js running on port 9002
   - Both terminals show no errors
   - Browser can access both URLs

4. **Test components individually:**
   - Test Python API: `python test_api_speed.py <file>`
   - Test health endpoint: http://localhost:5000/health
   - Test website: http://localhost:9002

---

## Error Message Reference

| Error | Cause | Solution |
|-------|-------|----------|
| Cannot connect to EMBER scanner | Python API not running | Run `python web_scanner.py` |
| Scan not initiated | General scan error | Check Python API and console |
| File type not supported | Wrong file type | Use .exe, .dll, .sys, .scr, .com |
| File size exceeds limit | File too large | Use files under 100MB |
| You must be logged in | Not authenticated | Login to website |
| PDF Generation Failed | PDF error | Use manual download button |
| Failed to fetch | Network error | Check both servers running |
| CORS error | Cross-origin issue | Verify Python API has CORS enabled |

---

## Prevention Tips

1. **Always start Python API first**
   ```bash
   python web_scanner.py
   ```

2. **Wait for "Scanner ready" message**
   ```
   Scanner ready! Features: 692
   ```

3. **Then start Next.js**
   ```bash
   cd Neuroshield
   npm run dev
   ```

4. **Verify both are running**
   - Python: http://localhost:5000/health
   - Next.js: http://localhost:9002

5. **Use supported file types**
   - Only Windows executables
   - Under 100MB

6. **Check browser console**
   - Open DevTools (F12)
   - Watch for errors
   - Check timing logs
