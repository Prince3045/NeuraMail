"""
Gmail API Manager
Handles all Gmail API operations including listing, deleting, starring, and composing emails.
"""

import os
import base64
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from datetime import datetime

console = Console()

# Gmail API scopes
SCOPES = ['https://www.googleapis.com/auth/gmail.modify', 
          'https://www.googleapis.com/auth/gmail.send',
          'https://www.googleapis.com/auth/gmail.compose']


class GmailManager:
    """Manages Gmail API operations."""
    
    def __init__(self, credentials_file='credentials.json', token_file='token.json'):
        """
        Initialize Gmail Manager with OAuth credentials.
        
        Args:
            credentials_file: Path to OAuth credentials JSON file
            token_file: Path to store/load OAuth token
        """
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.service = None
        self._authenticate()
    
    def _authenticate(self):
        """Authenticate and build Gmail service."""
        creds = None
        
        # Check for credentials file (try both names)
        if not os.path.exists(self.credentials_file):
            # Try alternative filename
            alt_file = 'credential.json' if self.credentials_file == 'credentials.json' else 'credentials.json'
            if os.path.exists(alt_file):
                console.print(f"[yellow]⚠️  Found {alt_file}, using it instead of {self.credentials_file}[/yellow]")
                self.credentials_file = alt_file
        
        # Load existing token if available
        if os.path.exists(self.token_file):
            try:
                creds = Credentials.from_authorized_user_file(self.token_file, SCOPES)
            except Exception as e:
                console.print(f"[yellow]⚠️  Token file exists but invalid. Re-authenticating...[/yellow]")
        
        # If no valid credentials, authenticate
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                console.print("[cyan]🔄 Refreshing access token...[/cyan]")
                creds.refresh(Request())
            else:
                if not os.path.exists(self.credentials_file):
                    console.print(f"[red]❌ Error: {self.credentials_file} not found![/red]")
                    console.print("[yellow]Please download OAuth credentials from Google Cloud Console.[/yellow]")
                    console.print("[yellow]Looking for: credentials.json or credential.json[/yellow]")
                    raise FileNotFoundError(f"{self.credentials_file} not found")
                
                console.print("[cyan]🔐 Starting OAuth flow...[/cyan]")
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, SCOPES)
                console.print("[yellow] browser will open automatically. If it doesn't, check the URL below:[/yellow]")
                try:
                    creds = flow.run_local_server(port=0, open_browser=True)
                except Exception as e:
                    console.print(f"[yellow]⚠️  Browser didn't open automatically. Trying alternative method...[/yellow]")
                    # Get authorization URL manually
                    auth_url, _ = flow.authorization_url(prompt='consent')
                    console.print(f"\n[bold cyan]Please open this URL in your browser:[/bold cyan]")
                    console.print(f"[cyan]{auth_url}[/cyan]\n")
                    console.print("[yellow]After authorization, paste the code you receive here:[/yellow]")
                    code = input("Enter authorization code: ").strip()
                    flow.fetch_token(code=code)
                    creds = flow.credentials
            
            # Save credentials for next run
            with open(self.token_file, 'w') as token:
                token.write(creds.to_json())
            console.print("[green]✅ Authentication successful![/green]")
        
        # Build Gmail service
        try:
            self.service = build('gmail', 'v1', credentials=creds)
            console.print("[green]📧 Gmail API service initialized[/green]")
        except HttpError as error:
            console.print(f"[red]❌ Gmail API error: {error}[/red]")
            raise
    
    def list_emails(self, query='', max_results=10, label=''):
        """
        List emails based on query and label.
        
        Args:
            query: Gmail search query (e.g., 'is:unread', 'category:promotions')
            max_results: Maximum number of emails to return
            label: Specific label to filter (e.g., 'UNREAD', 'INBOX', 'STARRED')
        
        Returns:
            List of email dictionaries with id, subject, sender, snippet
        """
        try:
            console.print(f"[cyan]📬 Fetching emails... (query: '{query}', label: '{label}')[/cyan]")
            
            # Build query string
            search_query = query
            if label:
                if label.upper() == 'UNREAD':
                    search_query = f"{search_query} is:unread" if search_query else "is:unread"
                elif label.upper() == 'STARRED':
                    search_query = f"{search_query} is:starred" if search_query else "is:starred"
                elif label.upper() == 'PROMOTIONS':
                    search_query = f"{search_query} category:promotions" if search_query else "category:promotions"
                elif label.upper() == 'SOCIAL':
                    search_query = f"{search_query} category:social" if search_query else "category:social"
            
            # Get message list
            results = self.service.users().messages().list(
                userId='me',
                q=search_query,
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            
            if not messages:
                console.print("[yellow]📭 No emails found[/yellow]")
                return []
            
            # Fetch full message details
            email_list = []
            for msg in messages:
                message = self.service.users().messages().get(
                    userId='me',
                    id=msg['id'],
                    format='metadata',
                    metadataHeaders=['From', 'Subject', 'Date']
                ).execute()
                
                headers = message['payload'].get('headers', [])
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
                sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown')
                date = next((h['value'] for h in headers if h['name'] == 'Date'), '')
                snippet = message.get('snippet', '')
                
                email_list.append({
                    'id': msg['id'],
                    'subject': subject,
                    'sender': sender,
                    'date': date,
                    'snippet': snippet
                })
            
            return email_list
            
        except HttpError as error:
            console.print(f"[red]❌ Error listing emails: {error}[/red]")
            return []
    
    def display_emails(self, emails):
        """
        Display emails in a formatted table.
        
        Args:
            emails: List of email dictionaries
        """
        if not emails:
            console.print("[yellow]📭 No emails to display[/yellow]")
            return
        
        table = Table(title="📧 Your Emails", show_header=True, header_style="bold magenta")
        table.add_column("From", style="cyan", width=30)
        table.add_column("Subject", style="yellow", width=40)
        table.add_column("Preview", style="dim", width=50)
        
        for email in emails:
            sender = email['sender'].split('<')[0].strip() if '<' in email['sender'] else email['sender']
            subject = email['subject'][:40] + '...' if len(email['subject']) > 40 else email['subject']
            snippet = email['snippet'][:50] + '...' if len(email['snippet']) > 50 else email['snippet']
            
            table.add_row(sender, subject, snippet)
        
        console.print(table)
        console.print(f"[green]✅ Displayed {len(emails)} email(s)[/green]")
    
    def delete_emails(self, query='', label=''):
        """
        Delete emails matching query/label.
        
        Args:
            query: Gmail search query
            label: Label to filter (e.g., 'promotions')
        
        Returns:
            Number of emails deleted
        """
        try:
            console.print(f"[yellow]🗑️  Searching for emails to delete...[/yellow]")
            
            # Build query
            search_query = query
            if label:
                if label.upper() == 'PROMOTIONS':
                    search_query = f"{search_query} category:promotions" if search_query else "category:promotions"
                elif label.upper() == 'SOCIAL':
                    search_query = f"{search_query} category:social" if search_query else "category:social"
            
            # Get message IDs
            results = self.service.users().messages().list(
                userId='me',
                q=search_query,
                maxResults=500  # Gmail API limit
            ).execute()
            
            messages = results.get('messages', [])
            
            if not messages:
                console.print("[yellow]📭 No emails found to delete[/yellow]")
                return 0
            
            # Delete messages
            deleted_count = 0
            for msg in messages:
                try:
                    self.service.users().messages().delete(userId='me', id=msg['id']).execute()
                    deleted_count += 1
                except HttpError as error:
                    console.print(f"[red]⚠️  Error deleting message {msg['id']}: {error}[/red]")
            
            console.print(f"[green]✅ Deleted {deleted_count} email(s)[/green]")
            return deleted_count
            
        except HttpError as error:
            console.print(f"[red]❌ Error deleting emails: {error}[/red]")
            return 0
    
    def star_emails(self, query='', label=''):
        """
        Star emails matching query/label.
        
        Args:
            query: Gmail search query
            label: Label to filter
        
        Returns:
            Number of emails starred
        """
        try:
            console.print(f"[yellow]⭐ Searching for emails to star...[/yellow]")
            
            # Build query
            search_query = query
            if label:
                if label.upper() == 'IMPORTANT':
                    search_query = f"{search_query} is:important" if search_query else "is:important"
            
            # Get message IDs
            results = self.service.users().messages().list(
                userId='me',
                q=search_query,
                maxResults=100
            ).execute()
            
            messages = results.get('messages', [])
            
            if not messages:
                console.print("[yellow]📭 No emails found to star[/yellow]")
                return 0
            
            # Add STARRED label
            starred_count = 0
            for msg in messages:
                try:
                    self.service.users().messages().modify(
                        userId='me',
                        id=msg['id'],
                        body={'addLabelIds': ['STARRED']}
                    ).execute()
                    starred_count += 1
                except HttpError as error:
                    console.print(f"[red]⚠️  Error starring message {msg['id']}: {error}[/red]")
            
            console.print(f"[green]✅ Starred {starred_count} email(s)[/green]")
            return starred_count
            
        except HttpError as error:
            console.print(f"[red]❌ Error starring emails: {error}[/red]")
            return 0
    
    def compose_email(self, to_email, subject, body):
        """
        Compose and send an email.
        
        Args:
            to_email: Recipient email address
            subject: Email subject
            body: Email body text
        
        Returns:
            True if sent successfully, False otherwise
        """
        try:
            console.print(f"[cyan]✉️  Composing email to {to_email}...[/cyan]")
            
            # Create message
            message = MIMEMultipart()
            message['to'] = to_email
            message['subject'] = subject
            message.attach(MIMEText(body, 'plain'))
            
            # Encode message
            raw_message = base64.urlsafe_b64encode(
                message.as_bytes()
            ).decode('utf-8')
            
            # Send message
            send_message = {
                'raw': raw_message
            }
            
            result = self.service.users().messages().send(
                userId='me',
                body=send_message
            ).execute()
            
            console.print(f"[green]✅ Email sent successfully! (Message ID: {result['id']})[/green]")
            return True
            
        except HttpError as error:
            console.print(f"[red]❌ Error sending email: {error}[/red]")
            return False
    
    def get_email_address(self):
        """Get the authenticated user's email address."""
        try:
            profile = self.service.users().getProfile(userId='me').execute()
            return profile.get('emailAddress', '')
        except HttpError as error:
            console.print(f"[red]❌ Error getting email address: {error}[/red]")
            return ''

