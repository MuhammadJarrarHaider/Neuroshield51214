# Quick Diagnosis Guide

## The Problem
Scanner is fast locally but slow on website.

## Quick Checks (Do These Now)

### 1. Is Python API Running?
Open http://localhost:5000/test in your browser.

**Expected:** Should see `{"status": "ok", "message": "EMBER API is running"}`

**If not working:** 
```bash
python web_scanner.py
```

### 2. Is Python API Fast?
```bash
python test_api_speed.py C:\Windows\Syste