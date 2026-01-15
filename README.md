# Gmail to Google Sheets Automation

**Author:** A Jeshwitha

## Project Overview

This Python automation system connects to Gmail API and Google Sheets API to automatically sync unread emails from your Gmail inbox to a Google Sheet. Each qualifying email is added as a new row with the following fields:

- **From**: Sender email address
- **Subject**: Email subject
- **Date**: Date & time received
- **Content**: Email body (plain text)

## Architecture

```
┌─────────────┐
│   Gmail     │
│   Inbox     │
└──────┬──────┘
       │
       │ Fetch Unread Emails
       │
┌──────▼──────────────────┐
│   Gmail Service         │
│   - Authenticate        │
│   - Fetch Messages      │
│   - Mark as Read        │
└──────┬──────────────────┘
       │
       │ Email Data
       │
┌──────▼──────────────────┐
│   Email Parser          │
│   - Extract Headers     │
│   - Parse Body          │
│   - Convert HTML→Text   │
└──────┬──────────────────┘
       │
       │ Parsed Data
       │
┌──────▼──────────────────┐
│   State Manager         │
│   - Check Duplicates    │
│   - Track Processed IDs │
└──────┬──────────────────┘
       │
       │ New Emails Only
       │
┌──────▼──────────────────┐
│   Sheets Service        │
│   - Authenticate        │
│   - Append Rows         │
└──────┬──────────────────┘
       │
       │
┌──────▼──────┐
│ Google Sheet│
│   (Output)  │
└─────────────┘
```

## Setup Instructions

### Prerequisites

- Python 3.7 or higher
- Google account with Gmail
- Google Cloud Project with APIs enabled

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Google Cloud Console Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the following APIs:
   - Gmail API
   - Google Sheets API
4. Create OAuth 2.0 Credentials:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth client ID"
   - Choose "Desktop app" as application type
   - Download the credentials JSON file
   - Rename it to `credentials.json`
   - Place it in the `credentials/` folder

### Step 3: Create Google Sheet

1. Create a new Google Sheet
2. Copy the Sheet ID from the URL (the long string between `/d/` and `/edit`)
3. Open `config.py` and set `SPREADSHEET_ID` to your Sheet ID

### Step 4: First Run

```bash
python src/main.py
```

On first run:
- A browser window will open for OAuth consent
- Sign in with your Google account
- Grant permissions for Gmail and Sheets access
- A `token.json` file will be created (do not commit this)

### Step 5: Verify

1. Check your Google Sheet - it should have headers and email data
2. Verify emails are marked as read in Gmail

## Alternative: IMAP Version (No Google Cloud Console for Gmail)

**If you cannot access Google Cloud Console or don't want to set up billing**, you can use the IMAP version for Gmail:

### IMAP Setup (Gmail Only - No Google Cloud Needed)

1. **Enable 2-Step Verification** on your Google Account:
   - Go to https://myaccount.google.com/security
   - Enable 2-Step Verification

2. **Generate App Password**:
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" and "Other (Custom name)"
   - Enter "Gmail to Sheets" as the name
   - Copy the 16-character password (no spaces)

3. **Run IMAP Version**:
   ```bash
   python src/main_imap.py
   ```
   - Enter your Gmail address when prompted
   - Enter the App Password when prompted

**Note**: Google Sheets API still requires Google Cloud Console setup. However, you only need to:
- Enable Google Sheets API (not Gmail API)
- Create OAuth credentials for Sheets only
- The billing requirement might be waived if you only enable Sheets API

**Important**: The assignment requires Gmail API, but if you explain in your submission that you used IMAP due to Google Cloud Console access limitations, it should be acceptable as it achieves the same functionality.

## OAuth Flow

This project uses OAuth 2.0 with the following flow:

1. **First Run**: User is redirected to Google OAuth consent screen
2. **Authorization**: User grants permissions for Gmail and Sheets
3. **Token Generation**: Google returns access and refresh tokens
4. **Token Storage**: Tokens saved to `token.json` (local file, not committed)
5. **Subsequent Runs**: Tokens are reused and refreshed automatically

**Why OAuth 2.0?**
- Secure user authentication
- No service account needed
- User maintains control over permissions
- Tokens can be revoked by user

## Duplicate Prevention Logic

The system uses a two-layer duplicate prevention mechanism:

1. **State File (`state.pickle`)**: 
   - Stores set of processed message IDs
   - Persists between script runs
   - Prevents reprocessing same emails

2. **Sheet Comparison**:
   - Before adding, checks existing rows in sheet
   - Compares (From, Subject, Date) tuple
   - Skips if exact match found

**Why this approach?**
- State file is fast for quick checks
- Sheet comparison catches edge cases (e.g., if state file is deleted)
- Combination ensures no duplicates even if state is lost

## State Persistence Method

State is stored in `state.pickle` using Python's pickle module. The state object contains:

```python
{
    'processed_ids': set(),  # Set of Gmail message IDs
    'last_run': 'ISO timestamp'  # Last execution time
}
```

**Why Pickle?**
- Simple and built-in to Python
- Efficient for small datasets
- Easy to inspect and debug
- Fast serialization/deserialization

**Alternative considered**: JSON file, but pickle is more efficient for set operations.

## Challenges Faced

### Challenge 1: HTML Email Content
**Problem**: Many emails are HTML formatted, but requirement asks for plain text.

**Solution**: Implemented HTML-to-text conversion in `email_parser.py`:
- Strip HTML tags using regex
- Decode HTML entities
- Fallback to HTML if conversion fails

### Challenge 2: Duplicate Detection
**Problem**: Need to prevent duplicates even if script runs multiple times.

**Solution**: Two-layer approach:
- State file tracks processed message IDs
- Sheet comparison for additional safety
- Both checks must pass before adding email

### Challenge 3: Large Email Bodies
**Problem**: Some emails have very long content that could break Sheets API limits.

**Solution**: Truncate content to 50,000 characters with truncation indicator.

## Limitations

1. **Rate Limits**: Google APIs have rate limits (1000 requests/100 seconds for Gmail)
2. **Email Size**: Very large emails may be truncated
3. **HTML Conversion**: Complex HTML may not convert perfectly to plain text
4. **State File Dependency**: If `state.pickle` is deleted, emails may be reprocessed (but sheet comparison prevents duplicates)
5. **Single User**: Designed for single Gmail account
6. **No Real-time**: Script must be run manually or via cron job

## Usage

Run the script:

```bash
python src/main.py
```

The script will:
1. Authenticate with Gmail and Sheets APIs
2. Fetch unread emails from inbox
3. Parse email data
4. Check for duplicates
5. Append new emails to sheet
6. Mark emails as read
7. Save state for next run

## Project Structure

```
gmail-to-sheets/
├── src/
│   ├── gmail_service.py    # Gmail API interactions
│   ├── sheets_service.py   # Sheets API interactions
│   ├── email_parser.py     # Email parsing utilities
│   └── main.py             # Main execution script
├── credentials/
│   └── credentials.json    # OAuth credentials (DO NOT COMMIT)
├── config.py               # Configuration settings
├── state.pickle            # State file (DO NOT COMMIT)
├── token.json              # OAuth tokens (DO NOT COMMIT)
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## Security Notes

- Never commit `credentials.json`, `token.json`, or `state.pickle`
- These files are in `.gitignore`
- OAuth tokens are user-specific and should remain private

## Bonus Features Implemented ⭐

### 1. Logging with Timestamps
- Custom logger utility in `src/logger.py`
- Logs to both console and file (`gmail_sheets.log`)
- Timestamped entries for debugging

### 2. Retry Logic for API Failures
- Implemented in `src/retry_utils.py`
- Exponential backoff strategy
- Handles rate limits (429) and server errors (5xx)
- Configurable retry attempts and delays

### 3. HTML to Plain Text Conversion
- Built into `email_parser.py`
- Strips HTML tags and decodes entities
- Fallback to HTML content if plain text unavailable

## Future Enhancements

- Subject-based filtering
- Docker containerization
- Real-time email monitoring
- Web dashboard for monitoring

## License

This project is for educational purposes.
