# ⚡ Quick Start - Connect Frontend to Backend

## 🚀 3 Simple Steps

### Step 1: Install Dependencies
```bash
cd voice_email_sorter
pip install -r requirements.txt
```

### Step 2: Start Backend Server
```bash
python app.py
```

Wait for this message:
```
🚀 Voice Email ML API Server Starting...
🌐 Frontend: http://localhost:5000
```

### Step 3: Open Website
Open your browser and go to:
```
http://localhost:5000
```

**That's it!** Your frontend is now connected to the backend! 🎉

---

## 🎮 How to Use

### Option 1: Type Commands
1. Scroll to **Demo** section
2. Type a command in the terminal (e.g., `show unread emails`)
3. Press **Enter**
4. See results!

### Option 2: Voice Commands
1. Click **"Voice Command"** button
2. Allow microphone access
3. Speak your command
4. Click button again to stop
5. Command executes automatically!

### Option 3: Run Demo
1. Click **"Run Demo"** button
2. Watch it automatically:
   - Connect to Gmail
   - Run sample command
   - Show results

---

## 📝 Example Commands

- `show unread emails`
- `delete promotional mails`
- `star important emails`
- `compose email to friend@example.com`

---

## ⚠️ Troubleshooting

**Backend not connecting?**
- Make sure `python app.py` is running
- Check if port 5000 is available
- Verify `credentials.json` exists

**Website shows "Backend not detected"?**
- Start the backend: `python app.py`
- Refresh the page
- Check browser console (F12)

**Gmail authentication fails?**
- Follow `SETUP_CREDENTIALS.md` guide
- Make sure OAuth is configured
- Delete `token.json` and try again

---

## 📚 Full Documentation

- **Connection Guide**: `CONNECTION_GUIDE.md`
- **Deployment**: `DEPLOYMENT_GUIDE.md`
- **OAuth Setup**: `SETUP_CREDENTIALS.md`

---

**Ready to go! Start the backend and open the website! 🚀**

