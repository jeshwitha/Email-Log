"""
Google Sheets API service for appending email data
"""
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import config


class SheetsService:
    def __init__(self):
        self.service = None
        self.creds = None
        
    def authenticate(self):
        """Authenticate and create Sheets API service"""
        creds = None
        
        # Check if token exists (reuse Gmail token if available)
        if os.path.exists(config.TOKEN_PATH):
            creds = Credentials.from_authorized_user_file(config.TOKEN_PATH, config.SCOPES)
        
        # If there are no (valid) credentials available, let the user log in
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists(config.CREDENTIALS_PATH):
                    raise FileNotFoundError(
                        f"Credentials file not found at {config.CREDENTIALS_PATH}"
                    )
                flow = InstalledAppFlow.from_client_secrets_file(
                    config.CREDENTIALS_PATH, config.SCOPES
                )
                creds = flow.run_local_server(port=0)
            
            # Save the credentials for the next run
            with open(config.TOKEN_PATH, 'w') as token:
                token.write(creds.to_json())
        
        self.creds = creds
        self.service = build('sheets', 'v4', credentials=creds)
        return self.service
    
    def ensure_sheet_exists(self, spreadsheet_id, sheet_name):
        """Ensure the sheet exists, create if it doesn't"""
        try:
            spreadsheet = self.service.spreadsheets().get(
                spreadsheetId=spreadsheet_id
            ).execute()
            
            sheet_names = [sheet['properties']['title'] 
                          for sheet in spreadsheet.get('sheets', [])]
            
            if sheet_name not in sheet_names:
                # Create the sheet
                requests = [{
                    'addSheet': {
                        'properties': {
                            'title': sheet_name
                        }
                    }
                }]
                
                body = {'requests': requests}
                self.service.spreadsheets().batchUpdate(
                    spreadsheetId=spreadsheet_id,
                    body=body
                ).execute()
                print(f"Created sheet '{sheet_name}'")
            
            # Ensure headers exist
            self._ensure_headers(spreadsheet_id, sheet_name)
            
        except HttpError as error:
            print(f'An error occurred: {error}')
            raise
    
    def _ensure_headers(self, spreadsheet_id, sheet_name):
        """Ensure header row exists"""
        try:
            # Check if headers exist
            result = self.service.spreadsheets().values().get(
                spreadsheetId=spreadsheet_id,
                range=f"{sheet_name}!A1:D1"
            ).execute()
            
            values = result.get('values', [])
            
            if not values or values[0] != ['From', 'Subject', 'Date', 'Content']:
                # Add headers
                headers = [['From', 'Subject', 'Date', 'Content']]
                self.service.spreadsheets().values().update(
                    spreadsheetId=spreadsheet_id,
                    range=f"{sheet_name}!A1:D1",
                    valueInputOption='RAW',
                    body={'values': headers}
                ).execute()
                print("Added headers to sheet")
        except HttpError as error:
            print(f'Error ensuring headers: {error}')
    
    def get_existing_emails(self, spreadsheet_id, sheet_name):
        """
        Get list of existing email IDs or unique identifiers
        Returns set of (From, Subject, Date) tuples for duplicate detection
        """
        try:
            result = self.service.spreadsheets().values().get(
                spreadsheetId=spreadsheet_id,
                range=f"{sheet_name}!A:C"  # From, Subject, Date columns
            ).execute()
            
            values = result.get('values', [])
            
            if not values or len(values) < 2:  # Less than headers + 1 row
                return set()
            
            # Skip header row, create set of (From, Subject, Date) tuples
            existing = set()
            for row in values[1:]:  # Skip header
                if len(row) >= 3:
                    existing.add((row[0], row[1], row[2]))
            
            return existing
            
        except HttpError as error:
            print(f'Error fetching existing emails: {error}')
            return set()
    
    def append_email(self, spreadsheet_id, sheet_name, email_data):
        """
        Append a single email row to the sheet
        
        Args:
            spreadsheet_id: Google Sheets ID
            sheet_name: Name of the sheet tab
            email_data: Dictionary with From, Subject, Date, Content
        """
        try:
            values = [[
                email_data['From'],
                email_data['Subject'],
                email_data['Date'],
                email_data['Content']
            ]]
            
            body = {'values': values}
            
            result = self.service.spreadsheets().values().append(
                spreadsheetId=spreadsheet_id,
                range=f"{sheet_name}!A:D",
                valueInputOption='RAW',
                insertDataOption='INSERT_ROWS',
                body=body
            ).execute()
            
            print(f"Appended email: {email_data['Subject'][:50]}...")
            return True
            
        except HttpError as error:
            print(f'An error occurred appending email: {error}')
            return False
    
    def append_emails_batch(self, spreadsheet_id, sheet_name, email_data_list):
        """
        Append multiple emails in a batch operation
        
        Args:
            spreadsheet_id: Google Sheets ID
            sheet_name: Name of the sheet tab
            email_data_list: List of email data dictionaries
        """
        if not email_data_list:
            return
        
        try:
            values = [[
                email['From'],
                email['Subject'],
                email['Date'],
                email['Content']
            ] for email in email_data_list]
            
            body = {'values': values}
            
            result = self.service.spreadsheets().values().append(
                spreadsheetId=spreadsheet_id,
                range=f"{sheet_name}!A:D",
                valueInputOption='RAW',
                insertDataOption='INSERT_ROWS',
                body=body
            ).execute()
            
            print(f"Appended {len(email_data_list)} emails to sheet")
            return True
            
        except HttpError as error:
            print(f'An error occurred appending emails: {error}')
            return False
