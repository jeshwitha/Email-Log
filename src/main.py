"""
Main script to sync Gmail emails to Google Sheets
"""
import os
import sys
import pickle
from datetime import datetime

# Add parent directory to path for config import
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import config
from gmail_service import GmailService
from sheets_service import SheetsService
from email_parser import EmailParser


class StateManager:
    """Manages state to prevent duplicate processing"""
    
    def __init__(self, state_file=config.STATE_FILE):
        self.state_file = state_file
        self.state = self.load_state()
    
    def load_state(self):
        """Load state from file"""
        if os.path.exists(self.state_file):
            try:
                with open(self.state_file, 'rb') as f:
                    return pickle.load(f)
            except Exception as e:
                print(f"Error loading state: {e}")
                return {'processed_ids': set(), 'last_run': None}
        return {'processed_ids': set(), 'last_run': None}
    
    def save_state(self):
        """Save state to file"""
        try:
            with open(self.state_file, 'wb') as f:
                pickle.dump(self.state, f)
        except Exception as e:
            print(f"Error saving state: {e}")
    
    def is_processed(self, message_id):
        """Check if message has been processed"""
        return message_id in self.state.get('processed_ids', set())
    
    def mark_processed(self, message_id):
        """Mark message as processed"""
        if 'processed_ids' not in self.state:
            self.state['processed_ids'] = set()
        self.state['processed_ids'].add(message_id)
    
    def update_last_run(self):
        """Update last run timestamp"""
        self.state['last_run'] = datetime.now().isoformat()


def main():
    """Main execution function"""
    print("=" * 50)
    print("Gmail to Google Sheets Automation")
    print("=" * 50)
    
    # Validate configuration
    if not config.SPREADSHEET_ID:
        print("ERROR: SPREADSHEET_ID not set in config.py")
        print("Please set the SPREADSHEET_ID after creating your Google Sheet")
        return
    
    # Initialize services
    print("\n1. Authenticating Gmail API...")
    gmail_service = GmailService()
    try:
        gmail_service.authenticate()
        print("✓ Gmail authentication successful")
    except Exception as e:
        print(f"✗ Gmail authentication failed: {e}")
        return
    
    print("\n2. Authenticating Google Sheets API...")
    sheets_service = SheetsService()
    try:
        sheets_service.authenticate()
        print("✓ Sheets authentication successful")
    except Exception as e:
        print(f"✗ Sheets authentication failed: {e}")
        return
    
    # Initialize state manager
    state_manager = StateManager()
    print(f"\n3. Loaded state: {len(state_manager.state.get('processed_ids', set()))} emails previously processed")
    
    # Ensure sheet exists
    print(f"\n4. Ensuring sheet '{config.SHEET_NAME}' exists...")
    try:
        sheets_service.ensure_sheet_exists(config.SPREADSHEET_ID, config.SHEET_NAME)
        print("✓ Sheet ready")
    except Exception as e:
        print(f"✗ Error with sheet: {e}")
        return
    
    # Get existing emails from sheet for duplicate detection
    print("\n5. Checking for existing emails in sheet...")
    existing_emails = sheets_service.get_existing_emails(
        config.SPREADSHEET_ID, 
        config.SHEET_NAME
    )
    print(f"✓ Found {len(existing_emails)} existing emails in sheet")
    
    # Fetch unread emails
    print("\n6. Fetching unread emails from Gmail...")
    messages = gmail_service.get_unread_emails()
    print(f"✓ Found {len(messages)} unread emails")
    
    if not messages:
        print("\nNo new emails to process. Exiting.")
        return
    
    # Parse and filter emails
    print("\n7. Parsing emails and checking for duplicates...")
    parser = EmailParser()
    new_emails = []
    message_ids_to_mark_read = []
    
    for message in messages:
        message_id = message['id']
        
        # Skip if already processed
        if state_manager.is_processed(message_id):
            continue
        
        # Parse email data
        email_data = parser.extract_email_data(message)
        
        # Check for duplicates in sheet using (From, Subject, Date) tuple
        email_key = (
            email_data['From'],
            email_data['Subject'],
            email_data['Date']
        )
        
        if email_key in existing_emails:
            print(f"  ⚠ Skipping duplicate: {email_data['Subject'][:50]}...")
            state_manager.mark_processed(message_id)
            continue
        
        new_emails.append(email_data)
        message_ids_to_mark_read.append(message_id)
        state_manager.mark_processed(message_id)
    
    print(f"✓ {len(new_emails)} new emails to add")
    
    if not new_emails:
        print("\nNo new emails to add. Exiting.")
        state_manager.update_last_run()
        state_manager.save_state()
        return
    
    # Append to sheet
    print(f"\n8. Appending {len(new_emails)} emails to Google Sheet...")
    success = sheets_service.append_emails_batch(
        config.SPREADSHEET_ID,
        config.SHEET_NAME,
        new_emails
    )
    
    if success:
        print("✓ Emails successfully added to sheet")
    else:
        print("✗ Error adding emails to sheet")
        return
    
    # Mark emails as read
    if config.MARK_AS_READ and message_ids_to_mark_read:
        print(f"\n9. Marking {len(message_ids_to_mark_read)} emails as read...")
        gmail_service.mark_multiple_as_read(message_ids_to_mark_read)
        print("✓ Emails marked as read")
    
    # Save state
    print("\n10. Saving state...")
    state_manager.update_last_run()
    state_manager.save_state()
    print("✓ State saved")
    
    print("\n" + "=" * 50)
    print("Process completed successfully!")
    print(f"Processed {len(new_emails)} new emails")
    print("=" * 50)


if __name__ == '__main__':
    main()
