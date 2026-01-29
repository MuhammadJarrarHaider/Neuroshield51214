# Complete File Scan Flow - EMBER Integration

## Overview
This document describes the complete file scanning flow from upload to PDF report generation using the EMBER AI malware detection model.

## Flow Diagram

```
User Upload File
    ↓
FileUploader Component (Neuroshield/src/components/scan/FileUploader.tsx)
    ↓
FileScanPage Component (Neuroshield/src/app/scan/file/page.tsx)
    ↓ [Convert file to Base64 DataURI]
    ↓
Next.js API Route (/api/scan/file)
    ↓
Scan File Flow (Neuroshield/src/ai/flows/scan-file-flow.ts)
    ↓ [Validate file type & size]
    ↓
EMBER Python API (http://localhost:5000/scan)
    ↓
Malware Scanner (malware_scanner.py)
    ↓ [Extract 692 EMBER features]
    ↓
XGBoost Model Prediction
    ↓ [Return verdict, probability, severity]
    ↓
Convert to UI Format
    ↓
Display Results + Auto-Generate PDF Report
    ↓
Save to Firestore (optional)
```

## Detailed Flow Steps

### 1. File Upload (Frontend)
**File:** `Neuroshield/src/components/scan/FileUploader.tsx`

- User drags/drops or selects a file
- Validates file type (.exe, .dll, .sys, .scr, .com)
- Validates file size (max 100MB)
- Triggers `onFileUpload` callback

**Key Features:**
- Drag & drop support
- File type validation
- Size limit enforcement
- Visual feedback

### 2. File Processing (Page Component)
**File:** `Neuroshield/src/app/scan/file/page.tsx`

**Process:**
1. Receives file from FileUploader
2. Checks user authentication
3. Converts file to Base64 DataURI using FileReader
4. Logs file size and encoding time
5. Calls API endpoint `/api/scan/file`
6. Displays loading state
7. Receives scan results
8. **Auto-generates PDF report** (NEW!)
9. Saves report to Firestore
10. Displays results to user

**Timing Logs:**
- File read time
- Base64 data size
- API response time
- Total scan time

### 3. API Route Handler
**File:** `Neuroshield/src/app/api/scan/file/route.ts`

**Configuration:**
```typescript
export const maxDuration = 300; // 5 minutes timeout
```

**Process:**
1. Receives POST request with fileDataUri and fileName
2. Validates input parameters
3. Logs request timing
4. Calls scanFile flow
5. Returns scan results as JSON

**Error Handling:**
- 400: Invalid input
- 502: EMBER API failure
- 500: Unexpected error

### 4. Scan File Flow
**File:** `Neuroshield/src/ai/flows/scan-file-flow.ts`

**Validation:**
- File size limit: 100MB
- Allowed extensions: .exe, .dll, .sys, .scr, .com

**Process:**
1. Convert DataURI to Buffer
2. Validate file type and size
3. Create FormData with file
4. Call EMBER API at `http://localhost:5000/scan`
5. Parse EMBER response
6. Convert to UI-compatible format
7. Return structured result

**EMBER Result Conversion:**
```typescript
{
  analysisId: "ember_<timestamp>",
  status: "completed",
  scanDate: <unix_timestamp>,
  stats: {
    harmless: 0-1,
    malicious: 0-8,
    suspicious: 0-3,
    timeout: 0,
    undetected: 0
  },
  results: {
    'EMBER_AI_Model': {
      category: "malicious" | "undetected",
      result: "Critical (85.5%)" | "clean",
      method: "machine_learning",
      engine_name: "EMBER_XGBoost"
    }
  },
  fileInfo: {
    name: "file.exe",
    size: 1234567,
    sha256: "abc123..."
  },
  threatLabel: "Critical" | "High" | "Medium" | "Low" | "Clean",
  permalink: "data:application/json;base64,..."
}
```

**Threat Severity Mapping:**
- **Critical** (≥50%): malicious=8, harmless=0
- **High** (≥35%): malicious=5, harmless=0
- **Medium** (≥20%): suspicious=3, harmless=0
- **Low** (≥12%): suspicious=1, harmless=0
- **Clean** (<12%): harmless=1

### 5. EMBER Python API
**File:** `web_scanner.py`

**Endpoints:**
- `POST /scan` - Scan a file
- `GET /health` - Health check
- `GET /info` - Scanner info
- `GET /test` - Quick test

**Process:**
1. Receives file upload
2. Validates file extension
3. Saves to temp file (short name to avoid path issues)
4. Calls MalwareScanner.scan()
5. Deletes temp file
6. Returns JSON result

**CORS:** Enabled for all routes (Next.js integration)

### 6. Malware Scanner
**File:** `malware_scanner.py`

**Process:**
1. Read file bytes
2. Calculate SHA256 hash
3. Extract 692 EMBER features:
   - 256 byte histogram features
   - 256 byte entropy features
   - 104 string features
   - 10 general PE features
   - 12 header features
   - 24 section features
   - 30 data directory features
4. Apply StandardScaler normalization
5. Run XGBoost model prediction
6. Apply 12% threshold
7. Determine threat severity
8. Return structured result

**Threshold:** 12% (0.12) malware probability

**Severity Levels:**
- Critical: ≥50%
- High: ≥35%
- Medium: ≥20%
- Low: ≥12%
- None: <12%

### 7. Result Display & PDF Generation
**File:** `Neuroshield/src/app/scan/file/page.tsx`

**Display:**
- Threat badge with color coding
- Detection statistics
- File hashes
- Scan date
- Download report buttons

**Auto PDF Generation:**
After successful scan:
1. Automatically calls `generateScanReportPdf()`
2. Downloads PDF to user's computer
3. Shows toast notification
4. User can also manually download DOCX/PDF

### 8. Report Generation
**File:** `Neuroshield/src/lib/report-generator.ts`

**PDF Report Contents:**
1. **Title:** NeuroShield Scan Report
2. **Overall Scan Summary:**
   - Scan Type: File Scan
   - Target: filename.exe
   - Scan Date: timestamp
   - Overall Threat Assessment: Critical/High/Medium/Low/Clean
   - Analysis ID: ember_timestamp
3. **EMBER AI Malware Analysis:**
   - Detection Summary (malicious, suspicious, harmless counts)
   - EMBER AI Model Results (engine, method, category, result)
4. **File Information:**
   - File Name
   - File Size
5. **File Hashes:**
   - MD5 (if available)
   - SHA1 (if available)
   - SHA256
6. **Footer:** Generated by NeuroShield

**File Naming:** `NeuroShield_Report_<filename>.pdf`

## Configuration Files

### Next.js Config
**File:** `Neuroshield/next.config.js`

```javascript
experimental: {
  serverActions: {
    bodySizeLimit: '100mb',
  },
}
```

### Python Requirements
**File:** `requirements.txt`

- lief (PE parsing)
- numpy (feature extraction)
- pandas (data handling)
- scikit-learn (StandardScaler)
- xgboost (model)
- joblib (model loading)
- flask (web server)
- flask-cors (CORS support)

## Error Handling

### Frontend Errors:
- User not logged in
- File too large
- Invalid file type
- Network errors
- API errors

### Backend Errors:
- EMBER API not running
- Invalid PE file
- Feature extraction failure
- Model prediction error
- Timeout errors

## Performance Benchmarks

### Expected Times:
- **Small files (<5MB):** 2-4 seconds total
- **Medium files (5-20MB):** 3-6 seconds total
- **Large files (20-100MB):** 6-20 seconds total

### Breakdown:
- File read & Base64 encoding: 100-2000ms
- Network transfer: 200-1000ms
- EMBER feature extraction: 500-2000ms
- Model prediction: 100-500ms
- Result formatting: 50-200ms
- PDF generation: 200-500ms

## Testing

### Test Python API:
```bash
python test_api_speed.py C:\Windows\System32\notepad.exe
```

### Test Website:
1. Start Python API: `python web_scanner.py`
2. Start Next.js: `cd Neuroshield && npm run dev`
3. Open http://localhost:9002
4. Upload a test file
5. Check browser console for timing logs
6. Verify PDF auto-downloads

## Troubleshooting

### Issue: No PDF Generated
**Solution:** Check browser console for errors, verify scan completed successfully

### Issue: Slow Scanning
**Solution:** See TROUBLESHOOTING.md and PERFORMANCE_FIXES.md

### Issue: CORS Errors
**Solution:** Verify Python API is running with CORS enabled

### Issue: File Upload Fails
**Solution:** Check file size (<100MB) and type (.exe, .dll, .sys, .scr, .com)

## Files Modified for PDF Auto-Generation

1. ✅ `Neuroshield/src/lib/report-generator.ts`
   - Updated to show EMBER AI results instead of VirusTotal
   - Added EMBER model details section
   - Updated file naming

2. ✅ `Neuroshield/src/app/scan/file/page.tsx`
   - Added automatic PDF generation after successful scan
   - Added toast notification for PDF generation
   - Error handling for PDF generation failures

## Summary

The complete flow is now:
1. ✅ User uploads file
2. ✅ File validated and converted to Base64
3. ✅ Sent to Next.js API route
4. ✅ Forwarded to scan flow
5. ✅ Validated and sent to EMBER Python API
6. ✅ EMBER extracts features and predicts
7. ✅ Results converted to UI format
8. ✅ Results displayed on screen
9. ✅ **PDF report auto-generated and downloaded**
10. ✅ Report saved to Firestore
11. ✅ User can manually download DOCX/PDF

All components are working correctly with proper error handling, logging, and performance optimization.
