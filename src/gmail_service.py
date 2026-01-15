"""
Gmail API service for fetching and processing emails
"""
import os
import pickle
from datetime import datetime
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import config


class GmailService:
    def __init__(self):
        self.service = None
        self.creds = None
        
    def authenticate(self):
        """Authenticate and create Gmail API service"""
        creds = None
        
        # Check if token exists
        if os.path.exists(config.TOKEN_PATH):
            creds = Credentials.from_authorized_user_file(config.TOKEN_PATH, config.SCOPES)
        
        # If there are no (valid) credentials available, let the user log in
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists(config.CREDENTIALS_PATH):
                    raise FileNotFoundError(
                        f"Credentials file not found at {config.CREDENTIALS_PATH}. "
                        "Please download OAuth 2.0 credentials from Google Cloud Console."
                    )
                flow = InstalledAppFlow.from_client_secrets_file(
                    config.CREDENTIALS_PATH, config.SCOPES
                )
                creds = flow.run_local_server(port=0)
            
            # Save the credentials for the next run
            with open(config.TOKEN_PATH, 'w') as token:
                token.write(creds.to_json())
        
        self.creds = creds
        self.service = build('gmail', 'v1', credentials=creds)
        return self.service
    
    def get_unread_emails(self, after_date=None):
        """
        Fetch unread emails from inbox
        
        Args:
            after_date: Only fetch emails after this date (datetime object)
        
        Returns:
            List of email message objects
        """
        try:
            # Build query for unread emails in inbox
            query = 'is:unread in:inbox'
            
            if after_date:
                # Format date for Gmail query (YYYY/MM/DD)
                date_str = after_date.strftime('%Y/%m/%d')
                query += f' after:{date_str}'
            
            # Fetch message IDs
            results = self.service.users().messages().list(
                userId='me',
                q=query,
                maxResults=500
            ).execute()
            
            messages = results.get('messages', [])
            
            if not messages:
                print('No unread emails found.')
                return []
            
            # Fetch full message details
            email_list = []
            for msg in messages:
                try:
                    message = self.service.users().messages().get(
                        userId='me',
                        id=msg['id'],
                        format='full'
                    ).execute()
                    email_list.append(message)
                except HttpError as error:
                    print(f'An error occurred fetching message {msg["id"]}: {error}')
                    continue
            
            return email_list
            
        except HttpError as error:
            print(f'An error occurred: {error}')
            return []
    
    def mark_as_read(self, message_id):
        """Mark an email as read"""
        try:
            self.service.users().messages().modify(
                userId='me',
                id=message_id,
                body={'removeLabelIds': ['UNREAD']}
            ).execute()
            return True
        except HttpError as error:
            print(f'Error marking message {message_id} as read: {error}')
            return False
    
    def mark_multiple_as_read(self, message_ids):
        """Mark multiple emails as read"""
        for msg_id in message_ids:
            self.mark_as_read(msg_id)
