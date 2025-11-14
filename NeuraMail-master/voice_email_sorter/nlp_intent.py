"""
NLP Intent Detection Module
Extracts user intent and parameters from voice command text using rule-based + keyword matching.

Note: This implementation uses rule-based keyword matching for simplicity and reliability.
For more advanced NLP, you can enhance this with spaCy or transformers for better
context understanding and entity extraction.
"""

import re
from typing import Dict, Optional, Tuple
from rich.console import Console

console = Console()


class IntentDetector:
    """Detects user intent from natural language text."""
    
    def __init__(self):
        """Initialize intent detector with keyword patterns."""
        # Intent keywords
        self.intent_keywords = {
            'show': ['show', 'display', 'list', 'fetch', 'get', 'read', 'see', 'view'],
            'delete': ['delete', 'remove', 'trash', 'clear', 'erase'],
            'star': ['star', 'mark', 'favorite', 'important', 'highlight'],
            'compose': ['compose', 'write', 'send', 'create', 'draft', 'email']
        }
        
        # Label keywords
        self.label_keywords = {
            'unread': ['unread', 'new', 'unopened'],
            'promotions': ['promotion', 'promotional', 'promo', 'advertisement', 'ads', 'marketing'],
            'social': ['social', 'facebook', 'twitter', 'instagram', 'linkedin'],
            'starred': ['starred', 'star', 'favorite', 'favorites'],
            'important': ['important', 'priority', 'urgent']
        }
        
        # Email extraction patterns
        self.email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    
    def detect_intent(self, text: str) -> Dict[str, any]:
        """
        Detect intent and extract parameters from text.
        
        Args:
            text: User's voice command text
        
        Returns:
            Dictionary with 'intent', 'label', 'query', 'to_email', 'subject', 'body'
        """
        text_lower = text.lower().strip()
        
        result = {
            'intent': None,
            'label': None,
            'query': '',
            'to_email': None,
            'subject': None,
            'body': None
        }
        
        # Detect intent
        for intent, keywords in self.intent_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                result['intent'] = intent
                break
        
        # Detect label
        for label, keywords in self.label_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                result['label'] = label
                break
        
        # Extract email address if present
        email_match = re.search(self.email_pattern, text)
        if email_match:
            result['to_email'] = email_match.group(0)
        
        # Special handling for compose intent
        if result['intent'] == 'compose':
            result = self._extract_compose_params(text, result)
        
        # Build query string for show/delete/star operations
        if result['intent'] in ['show', 'delete', 'star']:
            result = self._extract_query_params(text, result)
        
        return result
    
    def _extract_compose_params(self, text: str, result: Dict) -> Dict:
        """
        Extract compose email parameters (to, subject, body).
        
        Args:
            text: Original text
            result: Current result dictionary
        
        Returns:
            Updated result dictionary
        """
        text_lower = text.lower()
        
        # Extract recipient
        # Patterns: "to [name/email]", "email [name/email]", "send to [name/email]"
        to_patterns = [
            r'to\s+([a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,})',
            r'email\s+([a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,})',
            r'send\s+to\s+([a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,})',
            r'compose\s+to\s+([a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,})'
        ]
        
        for pattern in to_patterns:
            match = re.search(pattern, text_lower)
            if match:
                result['to_email'] = match.group(1)
                break
        
        # Extract subject (look for "subject:", "about:", "regarding:")
        subject_patterns = [
            r'subject[:\s]+(.+?)(?:body|content|message|$)',
            r'about[:\s]+(.+?)(?:body|content|message|$)',
            r'regarding[:\s]+(.+?)(?:body|content|message|$)',
            r'titled[:\s]+(.+?)(?:body|content|message|$)'
        ]
        
        for pattern in subject_patterns:
            match = re.search(pattern, text_lower, re.IGNORECASE)
            if match:
                result['subject'] = match.group(1).strip()
                break
        
        # Extract body (look for "body:", "content:", "message:", or text after subject)
        body_patterns = [
            r'body[:\s]+(.+?)$',
            r'content[:\s]+(.+?)$',
            r'message[:\s]+(.+?)$',
            r'saying[:\s]+(.+?)$'
        ]
        
        for pattern in body_patterns:
            match = re.search(pattern, text_lower, re.IGNORECASE)
            if match:
                result['body'] = match.group(1).strip()
                break
        
        # If no explicit body found, try to extract text after "that says" or "saying"
        if not result['body']:
            saying_match = re.search(r'(?:that says|saying|with message)[:\s]+(.+?)$', text_lower)
            if saying_match:
                result['body'] = saying_match.group(1).strip()
        
        return result
    
    def _extract_query_params(self, text: str, result: Dict) -> Dict:
        """
        Extract query parameters for show/delete/star operations.
        
        Args:
            text: Original text
            result: Current result dictionary
        
        Returns:
            Updated result dictionary
        """
        # If label is already detected, use it
        if result['label']:
            return result
        
        # Look for quantity indicators
        quantity_patterns = {
            'all': ['all', 'every'],
            'recent': ['recent', 'latest', 'newest'],
            'old': ['old', 'older']
        }
        
        text_lower = text.lower()
        for quantity, keywords in quantity_patterns.items():
            if any(keyword in text_lower for keyword in keywords):
                result['query'] = quantity
                break
        
        return result
    
    def format_intent_result(self, result: Dict) -> str:
        """
        Format intent detection result for display.
        
        Args:
            result: Intent detection result dictionary
        
        Returns:
            Formatted string
        """
        intent = result.get('intent', 'unknown')
        label = result.get('label', 'none')
        
        output = f"Intent: {intent.upper()}"
        if label:
            output += f" | Label: {label.upper()}"
        if result.get('to_email'):
            output += f" | To: {result['to_email']}"
        if result.get('subject'):
            output += f" | Subject: {result['subject'][:30]}..."
        
        return output

