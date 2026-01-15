# Submission Checklist

## Before Submitting - Complete ALL Items

### 1. Code Completion ✅
- [x] All required files present in `src/` directory
  - [x] `gmail_service.py`
  - [x] `sheets_service.py`
  - [x] `email_parser.py`
  - [x] `main.py`
- [x] `config.py` configured correctly
- [x] `requirements.txt` includes all dependencies
- [x] `.gitignore` includes sensitive files

### 2. README Requirements ✅
- [ ] **Your full name** added in README (Line 3)
- [x] Architecture diagram included
- [x] Step-by-step setup instructions
- [x] OAuth flow explanation
- [x] Duplicate prevention logic explained
- [x] State persistence method explained
- [x] At least one challenge + solution documented
- [x] Limitations section completed

### 3. Functionality ✅
- [ ] Script runs without errors
- [ ] Authenticates with Gmail API
- [ ] Authenticates with Google Sheets API
- [ ] Fetches unread emails only
- [ ] Parses email data correctly
- [ ] Appends to Google Sheet
- [ ] Marks emails as read
- [ ] Prevents duplicates (test by running twice)
- [ ] State persists between runs

### 4. Configuration ⚙️
- [ ] `credentials.json` placed in `credentials/` folder
- [ ] `SPREADSHEET_ID` set in `config.py`
- [ ] Google Sheet created and ID copied
- [ ] Gmail API enabled in Google Cloud Console
- [ ] Google Sheets API enabled in Google Cloud Console

### 5. Proof of Execution 📸
- [ ] At least 5 screenshots in `proof/` folder:
  - [ ] Gmail inbox with unread emails
  - [ ] OAuth consent screen
  - [ ] Script execution output
  - [ ] Google Sheet populated with data (5+ rows)
  - [ ] Gmail inbox with emails marked as read
  - [ ] Script run second time (no duplicates)
- [ ] Demo video (2-3 minutes):
  - [ ] Introduction with your name
  - [ ] Code walkthrough
  - [ ] Live demo showing workflow
  - [ ] Duplicate prevention demonstration
  - [ ] Video uploaded or link included

### 6. Security ✅
- [ ] `.gitignore` includes:
  - [x] `credentials/`
  - [x] `token.json`
  - [x] `*.pickle`
  - [x] `*.log`
- [ ] No API keys in code
- [ ] No tokens committed to Git
- [ ] No credentials.json in repository

### 7. Git Repository 📦
- [ ] Repository created (GitHub/GitLab)
- [ ] Repository is **PUBLIC**
- [ ] All code committed
- [ ] Proof folder with screenshots committed
- [ ] README.md completed
- [ ] No sensitive files committed (check git status)

### 8. Testing ✅
- [ ] Tested with at least 5 unread emails
- [ ] Verified emails appear in sheet
- [ ] Verified emails marked as read
- [ ] Ran script twice to test duplicate prevention
- [ ] No errors in console output

### 9. Bonus Features (Optional) ⭐
- [x] Logging with timestamps (`logger.py`)
- [x] Retry logic for API failures (`retry_utils.py`)
- [ ] HTML → plain text conversion (already in `email_parser.py`)
- [ ] Subject-based filtering
- [ ] Docker setup

### 10. Final Review 🔍
- [ ] All required files present
- [ ] Code is clean and well-commented
- [ ] README is comprehensive
- [ ] Screenshots are clear and show functionality
- [ ] Video demonstrates full workflow
- [ ] Repository link is ready to share
- [ ] Your name is in README

## Submission Information

### What to Submit
1. **Git Repository Link**
   - Format: `https://github.com/yourusername/gmail-to-sheets`
   - Ensure repository is PUBLIC

2. **Your Full Name**
   - Add to README.md line 3

3. **Video Link** (if not in repository)
   - YouTube (unlisted) or Google Drive link
   - Include in `proof/video_link.txt`

### Submission Format
```
Repository: https://github.com/yourusername/gmail-to-sheets
Name: Your Full Name
Video: [Link if hosted separately]
```

## Post-Submission Preparation

### Modification Task (24-hour window)
Be prepared to implement changes like:
- Process only emails from last 24 hours
- Add new column for email labels
- Exclude automated emails (no-reply addresses)
- Filter by subject keyword

### Tips
1. Keep development environment ready
2. Understand your code thoroughly
3. Be ready to explain design decisions
4. Have Google Cloud Console access ready
5. Keep repository accessible for updates

## Common Mistakes to Avoid ❌
- ❌ Forgetting to add your name to README
- ❌ Committing credentials.json or token.json
- ❌ Not testing duplicate prevention
- ❌ Missing screenshots or video
- ❌ Repository set to private
- ❌ Not explaining challenges in README
- ❌ Missing architecture diagram
- ❌ Incomplete setup instructions

## Deadline
**15-01-2026, 9:00 AM**

### Time Management
- Code completion: ✅ Done
- Testing: 1 hour
- Screenshots: 30 minutes
- Video recording: 30 minutes
- README finalization: 30 minutes
- Repository setup: 15 minutes
- Final review: 15 minutes
- **Total: ~3 hours remaining work**

## Need Help?
- Re-read `QUICKSTART.md` for setup issues
- Check `README.md` for architecture details
- Review `proof/README.md` for screenshot requirements
- Test thoroughly before submitting

---

**Good luck! 🚀**
