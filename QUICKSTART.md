# Quick Start Guide

## Prerequisites Checklist
- [ ] Python 3.7+ installed
- [ ] pip package manager available
- [ ] Google account with Gmail access
- [ ] Internet connection

## Step-by-Step Setup

### 1. Install Dependencies (2 minutes)
```bash
pip install -r requirements.txt
```

### 2. Google Cloud Console Setup (10 minutes)

#### A. Create Project
1. Go to https://console.cloud.google.com/
2. Click "Select a project" → "New Project"
3. Name it "Gmail-Sheets-Automation"
4. Click "Create"

#### B. Enable APIs
1. Go to "APIs & Services" → "Library"
2. Search and enable:
   - **Gmail API**
   - **Google Sheets API**

#### C. Create OAuth Credentials
1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "OAuth client ID"
3. If asked, configure OAuth consent screen:
   - User Type: External
   - App name: Gmail Sheets Sync
   - User support email: Your email
   - Developer contact: Your email
   - Save and continue through all steps
4. Back to "Create OAuth client ID":
   - Application type: **Desktop app**
   - Name: Gmail Sheets Client
   - Click "Create"
5. Click "Download JSON"
6. Rename file to `credentials.json`
7. Move it to `credentials/` folder in this project

### 3. Create Google Sheet (2 minutes)
1. Go to https://docs.google.com/spreadsheets/
2. Create new spreadsheet
3. Name it "Gmail Email Log"
4. Copy the Sheet ID from URL:
   ```
   https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID_HERE/edit
                                          ^^^^^^^^^^^^^^^^^^^
   ```
5. Open `config.py` in this project
6. Replace `SPREADSHEET_ID = ''` with:
   ```python
   SPREADSHEET_ID = 'YOUR_SHEET_ID_HERE'
   ```

### 4. First Run (5 minutes)
```bash
python run.py
```

**What happens:**
1. Browser opens for OAuth consent
2. Sign in with your Google account
3. Click "Allow" to grant permissions
4. Script fetches unread emails
5. Emails are added to your Google Sheet
6. Emails are marked as read in Gmail

### 5. Verify Success
- [ ] Check Google Sheet - should have email data
- [ ] Check Gmail - emails should be marked as read
- [ ] Check console output - should show success messages

## Running Again
```bash
python run.py
```
The script will only process new unread emails - no duplicates!

## Troubleshooting

### Error: "credentials.json not found"
→ Make sure you placed `credentials.json` in the `credentials/` folder

### Error: "SPREADSHEET_ID not set"
→ Open `config.py` and add your Sheet ID

### Error: "Access denied"
→ Make sure you granted all permissions during OAuth consent

### No emails found
→ Make sure you have unread emails in your Gmail inbox

### Module import errors
→ Run `pip install -r requirements.txt` again

## Next Steps
- Read full `README.md` for architecture details
- Take screenshots for proof of execution
- Record demo video (2-3 minutes)
- Prepare for post-submission modification task

## Security Reminders
- ✅ `credentials.json` is in `.gitignore`
- ✅ `token.json` is in `.gitignore`
- ✅ Never commit these files to Git
- ✅ Keep your API credentials private
