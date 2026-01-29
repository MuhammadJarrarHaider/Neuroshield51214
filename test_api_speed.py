#!/usr/bin/env python3
"""
Quick test to verify EMBER API speed
"""
import time
import requests
import sys

def test_api_speed(file_path):
    """Test the API response time"""
    print(f"Testing API with file: {file_path}")
    
    # Test 1: Health check
    print("\n1. Testing health endpoint...")
    start = time.time()
    response = requests.get('http://localhost:5000/health')
    health_time = time.time() - start
    print(f"   Health check: {health_time*1000:.2f}ms - {response.json()}")
    
    # Test 2: File scan
    print("\n2. Testing file scan...")
    start = time.time()
    with open(file_path, 'rb') as f:
        files = {'file': (file_path, f)}
        response = requests.post('http://localhost:5000/scan', files=files)
    scan_time = time.time() - start
    
    if response.ok:
        result = response.json()
        print(f"   Scan completed: {scan_time*1000:.2f}ms")
        print(f"   Verdict: {result.get('verdict')}")
        print(f"   Malware probability: {result.get('malware_probability', 0)*100:.1f}%")
        print(f"   Threat severity: {result.get('threat_severity')}")
    else:
        print(f"   ERROR: {response.status_code} - {response.text}")
    
    print(f"\n✓ Total time: {scan_time*1000:.2f}ms")
    
    if scan_time > 5:
        print("⚠ WARNING: Scan took more than 5 seconds!")
    elif scan_time > 2:
        print("⚠ Note: Scan took more than 2 seconds")
    else:
        print("✓ Scan speed is good!")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python test_api_speed.py <path_to_exe_file>")
        print("Example: python test_api_speed.py C:\\Windows\\System32\\notepad.exe")
        sys.exit(1)
    
    test_api_speed(sys.argv[1])
