# EMBER Malware Scanner

A production-ready malware detection system using your pre-trained EMBER XGBoost model.

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Scan a File (Command Line)
```bash
python malware_scanner.py "C:\path\to\file.exe"
```

### 3. Start Web Interface
```bash
python web_scanner.py
```
Then open http://127.0.0.1:5000 in your browser.

## Integration with Neuroshield Website

The EMBER model is integrated with the Neuroshield Next.js website for file scanning.

### Running Both Services

**Terminal 1 - Start EMBER API (Python):**
```bash
python web_scanner.py --host 127.0.0.1 --port 5000
```

**Terminal 2 - Start Neuroshield Website (Next.js):**
```bash
cd Neuroshield
npm run dev
```

### How It Works
1. User uploads a PE file (.exe, .dll, .sys, .scr, .com) on the Neuroshield website
2. Next.js API route sends the file to the EMBER Python API at localhost:5000
3. EMBER model extracts 692 features and predicts malware probability
4. Results are displayed on the website with threat severity

### Threat Severity Levels
- **Critical**: Malware probability ≥ 50%
- **High**: Malware probability ≥ 35%
- **Medium**: Malware probability ≥ 20%
- **Low**: Malware probability ≥ 12%
- **Clean**: Malware probability < 12%

## Usage Examples

### Command Line
```bash
# Scan a file
python malware_scanner.py sample.exe

# Get JSON output
python malware_scanner.py sample.exe --json

# Show model info
python malware_scanner.py --info
```

### Web Interface
```bash
# Start the web server
python web_scanner.py

# Custom port
python web_scanner.py --port 8080
```

## Output Format

```
==================================================
EMBER MALWARE SCAN RESULTS
==================================================
File:     sample.exe
Size:     1,234,567 bytes
SHA256:   abc123...
--------------------------------------------------
VERDICT:  Malicious / Benign
Confidence: 95.50%
Malware Probability: 95.50%
Threat Severity: Critical / High / Medium / Low / None
==================================================
```

## Files

- `malware_scanner.py` - Core scanner with CLI
- `web_scanner.py` - Web interface with file upload (CORS enabled)
- `xgboost_model.pkl` - Your trained model
- `scaler.pkl` - Feature scaler
- `requirements.txt` - Python dependencies

## Features

- ✅ Uses your trained EMBER model (no retraining)
- ✅ Extracts 692 features matching training format
- ✅ Command line and web interface
- ✅ Integrated with Neuroshield Next.js website
- ✅ CORS enabled for cross-origin requests
- ✅ Handles invalid PE files gracefully
- ✅ Returns confidence scores and threat severity
- ✅ 12% malware threshold for classification
