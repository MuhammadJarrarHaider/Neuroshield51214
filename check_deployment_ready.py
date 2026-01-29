#!/usr/bin/env python3
"""
Deployment Readiness Checker for NeuroShield
Verifies all required files and configurations are present.
"""

import os
import sys
import json

def check_file(filepath, description):
    """Check if a file exists."""
    exists = os.path.exists(filepath)
    status = "✅" if exists else "❌"
    print(f"{status} {description}: {filepath}")
    return exists

def check_env_file(filepath):
    """Check environment file and list variables."""
    if not os.path.exists(filepath):
        print(f"❌ Environment file not found: {filepath}")
        return False
    
    print(f"✅ Environment file found: {filepath}")
    
    # Read and check for critical variables
    with open(filepath, 'r') as f:
        content = f.read()
    
    critical_vars = [
        'EMBER_API_URL',
        'NEXT_PUBLIC_FIREBASE_API_KEY',
        'VIRUSTOTAL_API_KEY',
        'GOOGLE_API_KEY',
        'FIREBASE_SERVICE_ACCOUNT'
    ]
    
    missing = []
    for var in critical_vars:
        if var not in content:
            missing.append(var)
    
    if missing:
        print(f"   ⚠️  Missing variables: {', '.join(missing)}")
        return False
    else:
        print(f"   ✅ All critical variables present")
        return True

def check_model_files():
    """Check if model files exist and are valid."""
    print("\n📦 Checking Model Files...")
    
    model_ok = check_file("xgboost_model.pkl", "XGBoost Model")
    scaler_ok = check_file("scaler.pkl", "Feature Scaler")
    
    if model_ok and scaler_ok:
        # Check file sizes
        model_size = os.path.getsize("xgboost_model.pkl") / (1024 * 1024)
        scaler_size = os.path.getsize("scaler.pkl") / 1024
        print(f"   Model size: {model_size:.2f} MB")
        print(f"   Scaler size: {scaler_size:.2f} KB")
        
        if model_size < 0.1:
            print("   ⚠️  Model file seems too small")
            return False
    
    return model_ok and scaler_ok

def check_backend_files():
    """Check backend Python files."""
    print("\n🐍 Checking Backend Files...")
    
    scanner_ok = check_file("malware_scanner.py", "Malware Scanner")
    web_ok = check_file("web_scanner.py", "Web API")
    req_ok = check_file("requirements.txt", "Requirements")
    render_ok = check_file("render.yaml", "Render Config")
    
    return all([scanner_ok, web_ok, req_ok, render_ok])

def check_frontend_files():
    """Check frontend Next.js files."""
    print("\n⚛️  Checking Frontend Files...")
    
    package_ok = check_file("Neuroshield/package.json", "Package.json")
    next_config_ok = check_file("Neuroshield/next.config.js", "Next Config")
    env_prod_ok = check_file("Neuroshield/.env.production", "Production Env")
    vercel_ok = check_file("vercel.json", "Vercel Config")
    
    return all([package_ok, next_config_ok, env_prod_ok, vercel_ok])

def check_git_status():
    """Check if git is initialized and has commits."""
    print("\n📝 Checking Git Status...")
    
    if not os.path.exists(".git"):
        print("❌ Git repository not initialized")
        print("   Run: git init && git add . && git commit -m 'Initial commit'")
        return False
    
    print("✅ Git repository initialized")
    
    # Check if there are uncommitted changes
    import subprocess
    try:
        result = subprocess.run(['git', 'status', '--porcelain'], 
                              capture_output=True, text=True, check=True)
        if result.stdout.strip():
            print("⚠️  Uncommitted changes detected")
            print("   Run: git add . && git commit -m 'Ready for deployment'")
            return False
        else:
            print("✅ All changes committed")
            return True
    except:
        print("⚠️  Could not check git status")
        return True

def main():
    """Run all checks."""
    print("=" * 60)
    print("🛡️  NeuroShield Deployment Readiness Check")
    print("=" * 60)
    
    checks = []
    
    # Check model files
    checks.append(check_model_files())
    
    # Check backend files
    checks.append(check_backend_files())
    
    # Check frontend files
    checks.append(check_frontend_files())
    
    # Check environment configuration
    print("\n🔐 Checking Environment Configuration...")
    checks.append(check_env_file("Neuroshield/.env.production"))
    
    # Check git status
    checks.append(check_git_status())
    
    # Summary
    print("\n" + "=" * 60)
    if all(checks):
        print("✅ ALL CHECKS PASSED - Ready for deployment!")
        print("\nNext steps:")
        print("1. Push to GitHub: git push origin main")
        print("2. Deploy backend: Follow QUICK_DEPLOY.md Step 1")
        print("3. Deploy frontend: Follow QUICK_DEPLOY.md Step 2")
    else:
        print("❌ SOME CHECKS FAILED - Please fix issues above")
        print("\nReview:")
        print("- Ensure all required files are present")
        print("- Check environment variables in .env.production")
        print("- Commit all changes to git")
    print("=" * 60)
    
    return 0 if all(checks) else 1

if __name__ == "__main__":
    sys.exit(main())
