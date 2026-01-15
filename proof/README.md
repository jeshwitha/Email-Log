# Proof of Execution

This folder contains evidence that the project works correctly.

## Required Screenshots

### 1. Gmail Inbox (Before)
**Filename:** `01_gmail_inbox_unread.png`
- Screenshot showing unread emails in Gmail inbox
- At least 5 unread emails visible
- Can blur personal information if needed

### 2. OAuth Consent Screen
**Filename:** `02_oauth_consent.png`
- Screenshot of Google OAuth consent screen
- Shows permission requests for Gmail and Sheets
- Email address can be blurred for privacy

### 3. Script Execution
**Filename:** `03_script_running.png`
- Screenshot of terminal/command prompt running the script
- Shows successful authentication
- Shows emails being processed

### 4. Google Sheet (After)
**Filename:** `04_google_sheet_populated.png`
- Screenshot of Google Sheet with at least 5 rows of email data
- Shows headers: From, Subject, Date, Content
- Shows populated data from Gmail

### 5. Gmail Inbox (After)
**Filename:** `05_gmail_inbox_read.png`
- Screenshot showing same emails now marked as read
- Demonstrates the mark-as-read functionality

### 6. Running Script Again (No Duplicates)
**Filename:** `06_no_duplicates.png`
- Screenshot of running script a second time
- Shows "No new emails to process" or similar message
- Proves duplicate prevention works

## Required Video

### Demo Video
**Filename:** `demo_video.mp4` or link to YouTube/Google Drive

**Content (2-3 minutes):**
1. Introduction (15 seconds)
   - Your name
   - Project name
   
2. Code Walkthrough (45 seconds)
   - Quick overview of project structure
   - Show main.py briefly
   - Explain OAuth flow
   
3. Live Demo (1 minute)
   - Show Gmail inbox with unread emails
   - Run the script: `python run.py`
   - Show OAuth consent (if first run)
   - Show script output
   - Open Google Sheet with populated data
   
4. Duplicate Prevention Demo (30 seconds)
   - Run script again
   - Show "No new emails" message
   - Explain state.pickle and sheet comparison
   
5. Conclusion (15 seconds)
   - Summary of what was achieved
   - Mention any bonus features implemented

### Recording Tips
- Use screen recording software (OBS, Loom, QuickTime, Windows Game Bar)
- Ensure audio is clear if adding narration
- Keep it concise and focused
- Can blur sensitive information if needed
- Upload to YouTube (unlisted) or Google Drive

## Submission Checklist

Before submitting, ensure you have:
- [ ] At least 6 screenshots in this folder
- [ ] Demo video (file or link)
- [ ] All screenshots show clear evidence of functionality
- [ ] Personal/sensitive info blurred if necessary
- [ ] Video is 2-3 minutes long
- [ ] Video demonstrates duplicate prevention

## File Naming Convention
```
proof/
├── 01_gmail_inbox_unread.png
├── 02_oauth_consent.png
├── 03_script_running.png
├── 04_google_sheet_populated.png
├── 05_gmail_inbox_read.png
├── 06_no_duplicates.png
├── demo_video.mp4 (or video_link.txt with URL)
└── README.md (this file)
```

## Notes
- PNG or JPG format for screenshots
- MP4, MOV, or AVI format for video
- Maximum video size: Consider compression if > 50MB
- Alternative: Upload to YouTube/Drive and include link

## Example Video Link Format
If uploading video elsewhere, create `video_link.txt`:
```
Demo Video Link: https://youtube.com/watch?v=YOUR_VIDEO_ID
Access: Unlisted
Password (if any): N/A
```
