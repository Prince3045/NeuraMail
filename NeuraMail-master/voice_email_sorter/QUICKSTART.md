# 🚀 Quick Start Guide

Get up and running in 5 minutes!

## Prerequisites Checklist

- [ ] Python 3.7+ installed
- [ ] Microphone connected and working
- [ ] Google account with Gmail access
- [ ] Internet connection

## Installation Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

**Troubleshooting PyAudio:**
- **Windows**: `pip install pipwin && pipwin install pyaudio`
- **Linux**: `sudo apt-get install portaudio19-dev && pip install pyaudio`
- **macOS**: `brew install portaudio && pip install pyaudio`

### 2. Get OAuth Credentials

**Quick Steps:**
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable **Gmail API**
4. Create **OAuth 2.0 Desktop App** credentials
5. Download and save as `credentials.json` in this folder

**Detailed instructions:** See `SETUP_CREDENTIALS.md`

### 3. Run the Application

```bash
python main.py
```

### 4. First Time Setup

1. Browser will open for authentication
2. Sign in with your Google account
3. Grant permissions
4. `token.json` will be created automatically

## Try These Commands

### Voice Commands (speak clearly):
- "Show unread emails"
- "Delete all promotional mails"
- "Star important mails"
- "Compose a mail to friend@example.com"

### Text Commands (type if voice doesn't work):
- `show unread emails`
- `delete promotional emails`
- `star important emails`
- `compose email to test@example.com`

## Common Issues

**"credentials.json not found"**
→ Download OAuth credentials from Google Cloud Console

**"Microphone not working"**
→ Check system microphone permissions

**"Speech recognition error"**
→ Check internet connection (uses Google Speech API)

**"OAuth error"**
→ Make sure you added your email as a test user

## Need Help?

- Full documentation: `README.md`
- OAuth setup: `SETUP_CREDENTIALS.md`
- Check console output for detailed error messages

---

**Happy email managing! 📧🎤**

