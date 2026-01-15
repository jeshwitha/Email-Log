"""
Setup verification script
Run this to check if everything is configured correctly before running main script
"""
import os
import sys

def check_file_exists(filepath, description):
    """Check if file exists"""
    if os.path.exists(filepath):
        print(f"✓ {description}: Found")
        return True
    else:
        print(f"✗ {description}: NOT FOUND")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    required = [
        'google.auth',
        'google_auth_oauthlib',
        'googleapiclient'
    ]
    
    missing = []
    for pkg in required:
        try:
            __import__(pkg.replace('-', '_'))
            print(f"✓ Package {pkg}: Installed")
        except ImportError:
            print(f"✗ Package {pkg}: NOT INSTALLED")
            missing.append(pkg)
    
    return len(missing) == 0

def check_config():
    """Check configuration"""
    try:
        import config
        
        if config.SPREADSHEET_ID:
            print(f"✓ SPREADSHEET_ID: Configured ({config.SPREADSHEET_ID[:20]}...)")
            return True
        else:
            print("✗ SPREADSHEET_ID: NOT CONFIGURED")
            return False
    except ImportError:
        print("✗ config.py: Cannot import")
        return False

def main():
    print("=" * 60)
    print("Gmail to Sheets - Setup Verification")
    print("=" * 60)
    
    all_good = True
    
    print("\n1. Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} (Need 3.7+)")
        all_good = False
    
    print("\n2. Checking required files...")
    files_check = [
        ("config.py", "Configuration file"),
        ("requirements.txt", "Dependencies file"),
        ("src/gmail_service.py", "Gmail service"),
        ("src/sheets_service.py", "Sheets service"),
        ("src/email_parser.py", "Email parser"),
        ("src/main.py", "Main script"),
        ("run.py", "Run wrapper")
    ]
    
    for filepath, desc in files_check:
        if not check_file_exists(filepath, desc):
            all_good = False
    
    print("\n3. Checking credentials...")
    creds_exist = check_file_exists("credentials/credentials.json", "OAuth credentials")
    if not creds_exist:
        print("   → Download from Google Cloud Console")
        print("   → Place in credentials/ folder")
        all_good = False
    
    print("\n4. Checking dependencies...")
    if not check_dependencies():
        print("   → Run: pip install -r requirements.txt")
        all_good = False
    
    print("\n5. Checking configuration...")
    if not check_config():
        print("   → Edit config.py and set SPREADSHEET_ID")
        all_good = False
    
    print("\n" + "=" * 60)
    if all_good:
        print("✓ All checks passed! You're ready to run the script.")
        print("\nNext steps:")
        print("1. Run: python run.py")
        print("2. Complete OAuth consent in browser")
        print("3. Check your Google Sheet for results")
    else:
        print("✗ Some checks failed. Please fix the issues above.")
        print("\nRefer to QUICKSTART.md for setup instructions.")
    print("=" * 60)

if __name__ == '__main__':
    main()
