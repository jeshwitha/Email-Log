"""
Email parsing utilities
"""
import base64
import re
from datetime import datetime
from email.utils import parsedate_to_datetime


class EmailParser:
    @staticmethod
    def extract_email_data(message):
        """
        Extract relevant data from Gmail message object
        
        Args:
            message: Gmail API message object
        
        Returns:
            Dictionary with From, Subject, Date, Content
        """
        payload = message.get('payload', {})
        headers = payload.get('headers', [])
        
        # Extract headers
        from_email = EmailParser._get_header(headers, 'From')
        subject = EmailParser._get_header(headers, 'Subject')
        date_str = EmailParser._get_header(headers, 'Date')
        
        # Parse date
        try:
            date_obj = parsedate_to_datetime(date_str) if date_str else datetime.now()
            formatted_date = date_obj.strftime('%Y-%m-%d %H:%M:%S')
        except (ValueError, TypeError):
            formatted_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Extract body content
        content = EmailParser._extract_body(payload)
        
        return {
            'From': from_email or 'Unknown',
            'Subject': subject or '(No Subject)',
            'Date': formatted_date,
            'Content': content
        }
    
    @staticmethod
    def _get_header(headers, name):
        """Get header value by name"""
        for header in headers:
            if header['name'].lower() == name.lower():
                return header['value']
        return None
    
    @staticmethod
    def _extract_body(payload):
        """Extract plain text body from email payload"""
        body = ""
        
        # Check if message has parts
        if 'parts' in payload:
            for part in payload['parts']:
                if part.get('mimeType') == 'text/plain':
                    data = part.get('body', {}).get('data')
                    if data:
                        body = EmailParser._decode_base64(data)
                        break
                elif part.get('mimeType') == 'text/html':
                    # Fallback to HTML if plain text not available
                    if not body:
                        data = part.get('body', {}).get('data')
                        if data:
                            html_content = EmailParser._decode_base64(data)
                            # Convert HTML to plain text
                            body = EmailParser._html_to_text(html_content)
        else:
            # Simple message without parts
            mime_type = payload.get('mimeType', '')
            if mime_type == 'text/plain':
                data = payload.get('body', {}).get('data')
                if data:
                    body = EmailParser._decode_base64(data)
            elif mime_type == 'text/html':
                data = payload.get('body', {}).get('data')
                if data:
                    html_content = EmailParser._decode_base64(data)
                    body = EmailParser._html_to_text(html_content)
        
        # Clean up the text
        body = body.strip()
        # Remove excessive whitespace
        body = re.sub(r'\s+', ' ', body)
        # Limit length to prevent sheet issues
        if len(body) > 50000:
            body = body[:50000] + "... (truncated)"
        
        return body if body else "(No content)"
    
    @staticmethod
    def _decode_base64(data):
        """Decode base64 encoded email data"""
        try:
            decoded_bytes = base64.urlsafe_b64decode(data)
            return decoded_bytes.decode('utf-8', errors='ignore')
        except Exception as e:
            print(f"Error decoding base64: {e}")
            return ""
    
    @staticmethod
    def _html_to_text(html_content):
        """Convert HTML content to plain text"""
        try:
            # Simple HTML to text conversion
            # Remove HTML tags
            text = re.sub(r'<[^>]+>', '', html_content)
            # Decode HTML entities
            text = text.replace('&nbsp;', ' ')
            text = text.replace('&amp;', '&')
            text = text.replace('&lt;', '<')
            text = text.replace('&gt;', '>')
            text = text.replace('&quot;', '"')
            text = text.replace('&#39;', "'")
            text = text.replace('&apos;', "'")
            return text
        except Exception as e:
            print(f"Error converting HTML to text: {e}")
            return html_content
