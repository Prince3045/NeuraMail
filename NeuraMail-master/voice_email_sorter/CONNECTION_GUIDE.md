# 🔗 Frontend-Backend Connection Guide

This guide shows you how to connect your frontend website to the Python backend.

## 🎯 Overview

Your project now has:
- **Frontend**: `index.html`, `styles.css`, `script.js` (Website)
- **Backend**: `app.py` (Flask API server)
- **Core Logic**: `gmail_manager.py`, `nlp_intent.py` (Gmail operations)

## 🚀 Quick Start

### Step 1: Install Dependencies

```bash
cd voice_email_sorter
pip install -r requirements.txt
```

This installs Flask and flask-cors (for API) along with other dependencies.

### Step 2: Start the Backend Server

```bash
python app.py
```

You should see:
```
============================================================
🚀 Voice Email ML API Server Starting...
============================================================

📡 API Endpoints:
   GET  /api/health - Health check
   POST /api/init - Initialize Gmail connection
   POST /api/process-command - Process text command
   POST /api/process-voice - Process voice command
   POST /api/list-emails - List emails

🌐 Frontend: http://localhost:5000
============================================================
```

### Step 3: Open the Frontend

The backend server **automatically serves** your frontend!

Just open: **http://localhost:5000**

Or if you prefer to open `index.html` directly:
- The frontend will try to connect to `http://localhost:5000/api`
- Make sure the backend is running first

## 📡 API Endpoints

### 1. Health Check
```
GET /api/health
```
Returns: `{ "status": "healthy", "gmail_connected": true }`

### 2. Initialize Gmail
```
POST /api/init
```
Initializes Gmail connection and returns your email address.

### 3. Process Text Command
```
POST /api/process-command
Body: { "command": "show unread emails" }
```
Processes a text command and executes Gmail operation.

### 4. Process Voice Command
```
POST /api/process-voice
Body: FormData with audio file
```
Processes voice audio, converts to text, and executes command.

### 5. List Emails
```
POST /api/list-emails
Body: { "query": "", "label": "unread", "max_results": 10 }
```
Returns list of emails.

## 🎮 How to Use

### Method 1: Using the Website Terminal

1. Start backend: `python app.py`
2. Open: `http://localhost:5000`
3. Scroll to **Demo** section
4. Type commands in the terminal input box
5. Press Enter to execute

**Example commands:**
- `show unread emails`
- `delete promotional mails`
- `star important emails`
- `compose email to friend@example.com`

### Method 2: Voice Commands

1. Click **"Voice Command"** button in demo section
2. Allow microphone access when prompted
3. Speak your command (e.g., "Show unread emails")
4. Click button again to stop recording
5. Command will be processed automatically

### Method 3: Run Demo Button

1. Click **"Run Demo"** button
2. It automatically:
   - Initializes Gmail connection
   - Runs a sample command
   - Shows results in terminal

## 🔧 Configuration

### Change API URL

If your backend runs on a different port, edit `script.js`:

```javascript
const API_BASE_URL = 'http://localhost:5000/api';
```

Change `5000` to your port number.

### CORS Settings

If deploying to a different domain, update `app.py`:

```python
CORS(app, origins=["http://your-frontend-domain.com"])
```

## 🐛 Troubleshooting

### Backend Not Connecting?

**Check:**
1. Is `python app.py` running?
2. Do you see the server start message?
3. Check terminal for errors

**Fix:**
- Make sure port 5000 is not in use
- Check if `credentials.json` exists
- Verify all dependencies are installed

### Frontend Shows "Backend not detected"?

**Check:**
1. Backend server is running
2. URL is `http://localhost:5000`
3. No firewall blocking port 5000

**Fix:**
- Restart backend server
- Clear browser cache
- Check browser console (F12) for errors

### Gmail Authentication Fails?

**Check:**
1. `credentials.json` file exists
2. OAuth consent screen is configured
3. Your email is added as test user

**Fix:**
- Follow OAuth setup in `SETUP_CREDENTIALS.md`
- Delete `token.json` and re-authenticate

### Voice Recording Not Working?

**Check:**
1. Microphone permissions granted
2. Browser supports MediaRecorder API
3. Using HTTPS or localhost (required for mic)

**Fix:**
- Grant microphone permissions in browser
- Use Chrome/Edge (best support)
- Make sure you're on `localhost` or HTTPS

## 📁 File Structure

```
voice_email_sorter/
├── app.py                 # Flask API server (BACKEND)
├── index.html            # Frontend website
├── styles.css            # Frontend styling
├── script.js             # Frontend JavaScript (API calls)
├── main.py               # Original CLI version
├── gmail_manager.py      # Gmail operations
├── nlp_intent.py         # Intent detection
├── credentials.json       # OAuth credentials
└── requirements.txt      # Dependencies
```

## 🎯 Workflow

```
User → Frontend (index.html)
  ↓
JavaScript (script.js) makes API call
  ↓
Flask Server (app.py) receives request
  ↓
Gmail Manager (gmail_manager.py) executes
  ↓
NLP Intent (nlp_intent.py) processes
  ↓
Response sent back to frontend
  ↓
Results displayed in terminal
```

## 🚀 Deployment

### Option 1: Local Development
- Backend: `python app.py` (runs on localhost:5000)
- Frontend: Automatically served by Flask

### Option 2: Production Deployment
- Deploy backend to: Heroku, Railway, Render
- Deploy frontend to: Netlify, Vercel, GitHub Pages
- Update API URL in `script.js` to production backend URL

## ✅ Testing Checklist

- [ ] Backend server starts without errors
- [ ] Frontend loads at `http://localhost:5000`
- [ ] Health check endpoint works
- [ ] Gmail initialization succeeds
- [ ] Text commands work
- [ ] Voice commands work (if mic available)
- [ ] Terminal displays results correctly
- [ ] Error messages show properly

## 💡 Pro Tips

1. **Keep backend running** while using frontend
2. **Check browser console** (F12) for API errors
3. **Use "Run Demo"** to test connection quickly
4. **Type commands** in terminal for quick testing
5. **Voice button** works best in Chrome/Edge

---

**Your frontend and backend are now connected! 🎉**

Need help? Check the error messages in terminal or browser console.

