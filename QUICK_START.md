# Quick Start Guide - File Scanning with Auto PDF Reports

## Start the System

### 1. Start Python EMBER API
```bash
python web_scanner.py
```
**Expected output:**
```
EMBER Malware Scanner - Web Interface
Loading model...
Scanner ready! Features: 692
🌐 Open your browser to: http://127.0.0.1:5000
```

### 2. Start Next.js Website
```bash
cd Neuroshield
npm run dev
```
**Expected output:**
```
- ready started server on 0.0.0.0:9002
- Local: http://localhost:9002
```

## Use the System

### 3. Open Website
Open browser: http://localhost:9002

### 4. Login
Use your credentials to login

### 5. Navigate to File Scan
Click "File Scan" in the navigation menu

### 6. Upload File
- Drag & drop a file, or
- Click to browse and select a file
- Supported: .exe, .dll, .sys, .scr, .com
- Max size: 100MB

### 7. Scan
Click "Initiate Scan" button

### 8. Wait for Results
- Progress indicator shows scanning status
- Typically takes 2-5 seconds

### 9. View Results
Results display on screen showing:
- Threat level (Critical/High/Medium/Low/Clean)
- Detection statistics
- File information
- File hashes

### 10. PDF Report
**Automatically downloads!** 🎉
- PDF downloads to your browser's download folder
- Toast notification confirms: "Report Generated"
- File name: `NeuroShield_Report_<filename>.pdf`

### 11. Manual Download (Optional)
If needed, you can also:
- Click "Download Report" button
- Choose PDF or DOCX format

## Quick Test

Test with a system file:
```
C:\Windows\System32\notepad.exe
```

Expected result:
- ✅ Verdict: Benign
- ✅ Threat: Clean
- ✅ PDF auto-downloads
- ✅ Results display correctly

## Troubleshooting

### Python API not starting?
```bash
# Install dependencies
pip install -r requirements.txt

# Try again
python web_scanner.py
```

### Next.js not starting?
```bash
cd Neuroshield
npm install
npm run dev
```

### PDF not downloading?
- Check browser console (F12) for errors
- Check browser download settings
- Try manual download button
- Verify scan completed successfully

### Scan taking too long?
- Check Python API is running
- Check browser console for errors
- See TROUBLESHOOTING.md for details

## File Locations

### Python Files:
- `web_scanner.py` - API server
- `malware_scanner.py` - Core scanner
- `xgboost_model.pkl` - Trained model
- `scaler.pkl` - Feature scaler

### Website Files:
- `Neuroshield/src/app/scan/file/page.tsx` - Scan page
- `Neuroshield/src/ai/flows/scan-file-flow.ts` - Scan logic
- `Neuroshield/src/lib/report-generator.ts` - PDF generator

### Documentation:
- `IMPLEMENTATION_SUMMARY.md` - Complete summary
- `FILE_SCAN_FLOW_COMPLETE.md` - Detailed flow
- `TROUBLESHOOTING.md` - Troubleshooting guide
- `PERFORMANCE_FIXES.md` - Performance info

## Key Features

✅ **Fast Scanning** - 2-5 seconds per file
✅ **Auto PDF Reports** - Downloads automatically
✅ **Professional Reports** - Complete scan details
✅ **Manual Downloads** - PDF and DOCX formats
✅ **Error Handling** - Graceful failures
✅ **Performance Logging** - Detailed timing info
✅ **Firestore Integration** - Report history saved

## Support

Need help?
1. Check browser console (F12)
2. Check Python terminal output
3. Read TROUBLESHOOTING.md
4. Review error messages
5. Check file type and size

## That's It!

You're ready to scan files and generate reports! 🚀
