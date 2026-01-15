"""
Gmail IMAP service for fetching and processing emails (NO Google Cloud Console needed)
This is an alternative to Gmail API that works without Google Cloud setup
"""
import imaplib
import email
import email.utils
from email.header import decode_header
from datetime import datetime
import config


class GmailServiceIMAP:
    """
    Gmail service using IMAP protocol
    Requires: Gmail App Password (not regular password)
    No Google Cloud Console setup needed!
    """
    def __init__(self):
        self.imap = None
        self.email_address = None
        
    def authenticate(self, email_address, app_password):
        """
        Authenticate using IMAP
        
        Args:
            email_address: Your Gmail address
            app_password: Gmail App Password (not regular password)
                          Generate at: https://myaccount.google.com/apppasswords
        """
        try:
            self.email_address = email_address
            self.imap = imaplib.IMAP4_SSL("imap.gmail.com")
            self.imap.login(email_address, app_password)
            self.imap.select("INBOX")
            print("✓ IMAP authentication successful")
            return True
        except Exception as e:
            print(f"✗ IMAP authentication failed: {e}")
            print("\nNote: You need to use a Gmail App Password, not your regular password.")
            print("Generate one at: https://myaccount.google.com/apppasswords")
            raise
    
    def get_unread_emails(self, after_date=None):
        """
        Fetch unread emails from inbox
        
        Args:
            after_date: Only fetch emails after this date (datetime object)
        
        Returns:
            List of email message objects (formatted similar to Gmail API)
        """
        try:
            # Search for unread emails
            status, messages = self.imap.search(None, 'UNSEEN')
            
            if status != 'OK' or not messages[0]:
                print('No unread emails found.')
                return []
            
            email_ids = messages[0].split()
            email_list = []
            
            for email_id in email_ids:
                try:
                    # Fetch email
                    status, msg_data = self.imap.fetch(email_id, '(RFC822)')
                    
                    if status != 'OK':
                        continue
                    
                    # Parse email
                    email_body = msg_data[0][1]
                    msg = email.message_from_bytes(email_body)
                    
                    # Convert to similar format as Gmail API
                    message_dict = self._parse_imap_message(msg, email_id.decode())
                    email_list.append(message_dict)
                    
                except Exception as e:
                    print(f'Error processing email {email_id}: {e}')
                    continue
            
            return email_list
            
        except Exception as e:
            print(f'An error occurred: {e}')
            return []
    
    def _parse_imap_message(self, msg, email_id):
        """Parse IMAP message to Gmail API-like format"""
        # Extract headers
        from_email = self._decode_header(msg.get('From', ''))
        subject = self._decode_header(msg.get('Subject', ''))
        date_str = msg.get('Date', '')
        
        # Parse date
        try:
            date_tuple = email.utils.parsedate_tz(date_str)
            if date_tuple:
                date_obj = datetime.fromtimestamp(email.utils.mktime_tz(date_tuple))
                formatted_date = date_obj.strftime('%Y-%m-%d %H:%M:%S')
            else:
                formatted_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        except:
            formatted_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Extract body
        body = self._extract_body(msg)
        
        # Create Gmail API-like structure
        return {
            'id': email_id,
            'payload': {
                'headers': [
                    {'name': 'From', 'value': from_email},
                    {'name': 'Subject', 'value': subject},
                    {'name': 'Date', 'value': date_str}
                ],
                'body': {'data': body}
            }
        }
    
    def _decode_header(self, header):
        """Decode email header"""
        try:
            decoded_parts = decode_header(header)
            decoded_string = ""
            for part, encoding in decoded_parts:
                if isinstance(part, bytes):
                    decoded_string += part.decode(encoding or 'utf-8', errors='ignore')
                else:
                    decoded_string += part
            return decoded_string
        except:
            return str(header)
    
    def _extract_body(self, msg):
        """Extract plain text body from email"""
        body = ""
        
        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                content_disposition = str(part.get("Content-Disposition"))
                
                if content_type == "text/plain" and "attachment" not in content_disposition:
                    try:
                        body = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                        break
                    except:
                        pass
                elif content_type == "text/html" and not body:
                    try:
                        html_body = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                        # Simple HTML to text conversion
                        import re
                        body = re.sub(r'<[^>]+>', '', html_body)
                        body = body.replace('&nbsp;', ' ').replace('&amp;', '&')
                        body = body.replace('&lt;', '<').replace('&gt;', '>')
                        body = body.replace('&quot;', '"')
                    except:
                        pass
        else:
            try:
                body = msg.get_payload(decode=True).decode('utf-8', errors='ignore')
            except:
                body = str(msg.get_payload())
        
        return body.strip() if body else "(No content)"
    
    def mark_as_read(self, message_id):
        """Mark an email as read"""
        try:
            self.imap.store(message_id.encode(), '+FLAGS', '\\Seen')
            return True
        except Exception as e:
            print(f'Error marking message {message_id} as read: {e}')
            return False
    
    def mark_multiple_as_read(self, message_ids):
        """Mark multiple emails as read"""
        for msg_id in message_ids:
            self.mark_as_read(msg_id)
    
    def close(self):
        """Close IMAP connection"""
        if self.imap:
            try:
                self.imap.close()
                self.imap.logout()
            except:
                pass
