"""
Configuration file for Gmail to Sheets automation
"""
import os

# Gmail API Configuration
SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/spreadsheets'
]

# Google Sheets Configuration
SPREADSHEET_ID = os.getenv('SPREADSHEET_ID', '1DEhnKcIlEI56gLA-X0SHcDQWKrGFYQLefqXLUPKATwU')  # Set this after creating the sheet
SHEET_NAME = 'Emails'  # Name of the sheet tab

# State file to track processed emails
STATE_FILE = 'state.pickle'

# Credentials path
CREDENTIALS_PATH = 'credentials/credentials.json'
TOKEN_PATH = 'token.json'

# Email processing settings
MARK_AS_READ = True  # Mark emails as read after processing
