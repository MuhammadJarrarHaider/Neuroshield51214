# Troubleshooting: Slow Website Scanning

## Problem
The EMBER scanner works fast locally (CLI/web interface) but is slow when integrated with the Neuroshield Next.js website.

## Diagnostic Steps

### 1. Test Python API Speed
First, verify the Python API is responding quickly:

```bash
# Start the Python API server
python web_scanner.py

# In another terminal, test with a system file
python test_api_speed.py C:\Windows\System32\notepad.exe
```

**Expected result:** Scan should complete in under 2 seconds.

### 2. Check API Connectivity
Open your browser and test these endpoints:
- http://localhost:5000/test - Should respond instantly
- http://localhost:5000/health - Should show scanner status
- http://localhost:5000/info - Should show model info

### 3. Check Browser Console
1. Open Neuroshield website (http://localhost:9002)
2. Open browser DevTools (F12)
3. Go to Console tab
4. Upload a file
5. Look for these log messages:
   - `[API /api/scan/file] Request received`
   - `[scanFileFlow] Calling EMBER API...`
   - `[scanFileFlow] EMBER API responded in X ms`

### 4. Check Network Tab
1. Open DevTools → Network tab
2. Upload a file
3. Find the `/api/scan/file` request
4. Check:
   - **Status**: Should be 200
   - **Time**: How long did it take?
   - **Size**: How large is the request/response?

## Common Issues & Solutions

### Issue 1: Request Timeout
**Symptoms:** Request hangs, no response after 30-60 seconds

**Solutions:**
- ✅ Added `maxDuration = 300` to API route (5 minute timeout)
- ✅ Added body size limit increase in `next.config.js`
- Restart Next.js dev server: `npm run dev`

### Issue 2: CORS Error
**Symptoms:** Console shows CORS policy error

**Solutions:**
- ✅ CORS is already enabled in `web_scanner.py`
- Verify Python API is running on port 5000
- Check if firewall is blocking localhost connections

### Issue 3: Large File Size
**Symptoms:** Works with small files, fails with large files

**Solutions:**
- Check file size limit (100MB max)
- Base64 encoding increases size by ~33%
- Monitor browser memory usage

### Issue 4: Python API Not Running
**Symptoms:** "Failed to fetch" or connection refused errors

**Solutions:**
```bash
# Make sure Python API is running
python web_scanner.py

# Should see:
# 🌐 Open your browser to: http://127.0.0.1:5000
```

### Issue 5: Slow Feature Extraction
**Symptoms:** Python API is slow even for small files

**Solutions:**
- Check if antivirus is scanning the temp files
- Verify LIEF library is installed correctly
- Check system resources (CPU/RAM)

### Issue 6: Next.js Development Mode Slowness
**Symptoms:** Everything is slow in development

**Solutions:**
- Development mode has overhead
- Try production build:
  ```bash
  cd Neuroshield
  npm run build
  npm start
  ```

## Performance Benchmarks

### Expected Times:
- **Python API (direct):** 0.5-2 seconds
- **Website upload:** 2-5 seconds (includes network + encoding)
- **Large files (50MB+):** 5-10 seconds

### If Slower Than Expected:
1. Check Python API speed directly (test_api_speed.py)
2. If Python is fast but website is slow → Network/Next.js issue
3. If Python is slow → Model/feature extraction issue

## Debug Mode

### Enable Detailed Logging:

**Python API:**
```bash
python web_scanner.py --debug
```

**Next.js:**
Check browser console for detailed timing logs (already added)

## Quick Fix Checklist

- [ ] Python API is running on port 5000
- [ ] Next.js dev server restarted after config changes
- [ ] Browser console shows no errors
- [ ] Network tab shows request completing
- [ ] Python API responds quickly to direct tests
- [ ] File size is under 100MB
- [ ] File type is supported (.exe, .dll, .sys, .scr, .com)

## Still Having Issues?

1. **Check the logs:** Look at both Python terminal and browser console
2. **Test isolation:** Does direct Python API work fast?
3. **Network inspection:** Use browser DevTools Network tab
4. **File size:** Try with a small file (< 1MB) first
5. **Restart everything:** Stop both servers and restart

## Contact Information

If issues persist, provide:
- Browser console logs
- Python API terminal output
- File size being tested
- Time taken for each step
- Network tab screenshot
