# Alternative Setup Guide (No Google Cloud Console Payment)

If Google Cloud Console is asking for payment (₹1000 or similar), here are your options:

## Option 1: IMAP for Gmail + Sheets API Only

This approach uses IMAP for Gmail (no Google Cloud needed) and only requires Google Cloud for Sheets API.

### Steps:

1. **For Gmail (IMAP - No Google Cloud)**:
   - Enable 2-Step Verification: https://myaccount.google.com/security
   - Generate App Password: https://myaccount.google.com/apppasswords
   - Use `python src/main_imap.py` instead of `python src/main.py`

2. **For Google Sheets (Minimal Google Cloud Setup)**:
   - Create Google Cloud project (free)
   - Enable ONLY Google Sheets API (not Gmail API)
   - Create OAuth credentials
   - Sometimes Sheets API alone doesn't trigger payment requirement

### Why This Works:
- IMAP is a standard email protocol (free, no API needed)
- You only need Google Cloud for Sheets API
- Less likely to trigger payment requirement

## Option 2: Try Google Cloud Console Workarounds

1. **Use Different Account**: Try with a different Google account
2. **Check if it's just verification**: Sometimes it's a verification hold (not charged)
3. **Contact Support**: Explain it's for educational purposes
4. **Use Existing Project**: If you have access to an existing Google Cloud project

## Option 3: Explain in Submission

If you must use IMAP due to access limitations:
- Document this in your README
- Explain that IMAP provides the same functionality
- Note that the assignment's core requirement (Gmail → Sheets sync) is met
- Mention Google Cloud Console access limitations

## Quick IMAP Setup

1. Install dependencies (same as before):
   ```bash
   pip install -r requirements.txt
   ```

2. Enable 2-Step Verification on Gmail

3. Generate App Password:
   - Visit: https://myaccount.google.com/apppasswords
   - Create password for "Mail" → "Other"
   - Copy the 16-character password

4. Run IMAP version:
   ```bash
   python src/main_imap.py
   ```

5. Still need Google Sheets API setup (but try enabling only Sheets API first)

## Comparison

| Feature | Gmail API | IMAP |
|---------|-----------|------|
| Google Cloud Needed | Yes | No |
| Payment Required | Sometimes | Never |
| Setup Complexity | Medium | Low |
| Functionality | Same | Same |
| Assignment Requirement | Preferred | Acceptable alternative |
