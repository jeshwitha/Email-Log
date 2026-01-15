# GitHub Repository Setup Guide

## Step 1: Create Repository on GitHub

1. Go to https://github.com/
2. Click the **"+"** icon (top right) → **"New repository"**
3. Fill in repository details:
   - **Repository name:** `gmail-to-sheets`
   - **Description:** `Python automation to sync Gmail emails to Google Sheets using Gmail API and Sheets API`
   - **Visibility:** ✅ **Public** (IMPORTANT!)
   - **DO NOT** initialize with README (we already have one)
4. Click **"Create repository"**

## Step 2: Initialize Local Git Repository

Open terminal/command prompt in your project folder (`C:\Users\ajesh\Desktop\Ramraj`):

```bash
# Initialize git repository
git init

# Add all files (respects .gitignore)
git add .

# Check what will be committed (ensure no credentials!)
git status

# Commit with message
git commit -m "Initial commit: Gmail to Sheets automation project"
```

## Step 3: Link to GitHub

Replace `YOUR_USERNAME` with your actual GitHub username:

```bash
# Add remote repository
git remote add origin https://github.com/YOUR_USERNAME/gmail-to-sheets.git

# Verify remote
git remote -v

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 4: Verify Repository

1. Refresh your GitHub repository page
2. **Verify these files are present:**
   - ✅ README.md
   - ✅ config.py
   - ✅ requirements.txt
   - ✅ .gitignore
   - ✅ src/ folder with all Python files
   - ✅ proof/ folder (can be empty initially)
   - ✅ QUICKSTART.md
   - ✅ SUBMISSION_CHECKLIST.md

3. **VERIFY these files are NOT present:**
   - ❌ credentials.json
   - ❌ token.json
   - ❌ state.pickle
   - ❌ Any .log files

## Step 5: Add Proof of Execution Later

After taking screenshots and recording video:

```bash
# Add proof files
git add proof/

# Commit
git commit -m "Add proof of execution (screenshots and video)"

# Push
git push
```

## Common Git Commands

### Check Status
```bash
git status
```

### Add Specific Files
```bash
git add file1.py file2.py
```

### Commit Changes
```bash
git commit -m "Your commit message"
```

### Push Changes
```bash
git push
```

### View Commit History
```bash
git log --oneline
```

### Check What's Ignored
```bash
git status --ignored
```

## Security Checks Before Pushing

**ALWAYS run these before pushing:**

```bash
# Check what will be committed
git status

# Make sure these files are NOT in the list:
# - credentials.json
# - token.json
# - state.pickle
# - *.log files

# If you accidentally added a sensitive file:
git reset HEAD <file>
```

## If You Accidentally Committed Credentials

**IMMEDIATE ACTION REQUIRED:**

1. Remove from Git history:
```bash
git rm --cached credentials/credentials.json
git rm --cached token.json
git commit -m "Remove sensitive files"
git push --force
```

2. **Revoke the credentials:**
   - Go to Google Cloud Console
   - Delete the OAuth client
   - Create new credentials
   - Download fresh credentials.json

3. **Update .gitignore:**
```bash
# Verify .gitignore includes:
credentials/
*.json
token.json
*.pickle
```

## Repository Settings

### Make Repository Public
1. Go to repository settings on GitHub
2. Scroll to bottom → "Danger Zone"
3. Click "Change visibility" → "Public"

### Add Description
1. Go to repository main page
2. Click gear icon next to "About"
3. Add description and topics:
   - **Description:** `Python automation to sync Gmail emails to Google Sheets`
   - **Topics:** `python`, `gmail-api`, `google-sheets`, `automation`, `oauth2`

## Submission Format

When submitting, provide:

```
Repository: https://github.com/YOUR_USERNAME/gmail-to-sheets
Name: [Your Full Name]
Video: [YouTube/Drive link if not in repo]
```

## Troubleshooting

### Error: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/gmail-to-sheets.git
```

### Error: "failed to push"
```bash
# Pull first
git pull origin main --rebase
git push
```

### Error: "Permission denied"
- Check if you're logged into correct GitHub account
- Use HTTPS URL (not SSH) if not set up
- May need to use Personal Access Token instead of password

### Creating Personal Access Token (if needed)
1. GitHub → Settings → Developer settings
2. Personal access tokens → Tokens (classic)
3. Generate new token
4. Select scopes: `repo` (full control)
5. Use token as password when pushing

## Final Checklist Before Submission

- [ ] Repository is PUBLIC
- [ ] README.md has your name
- [ ] No credentials committed
- [ ] All required files present
- [ ] Proof folder with screenshots
- [ ] Repository URL works in incognito/private browser
- [ ] Clone test: `git clone <your-repo-url>` in another folder

---

**Once verified, your repository link is ready for submission! 🎉**
