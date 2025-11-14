# 🔧 Troubleshooting Guide

## ❌ "Failed to fetch" Error

This error means the frontend cannot connect to the backend server.

### ✅ Solution Steps:

#### Step 1: Check if Backend is Running
Open a **new terminal/PowerShell window** and run:
```bash
cd voice_email_sorter
python app.py
```

You should see:
```
🚀 Voice Email ML API Server Starting...
🌐 Frontend: http://localhost:5000
```

**Keep this terminal open!** The backend must be running.

#### Step 2: Verify Backend is Accessible
Open your browser and go to:
```
http://localhost:5000/api/health
```

You should see:
```json
{"status":"healthy","gmail_connected":false,"intent_detector_ready":true}
```

If you see this → Backend is working! ✅
If you get an error → Backend is not running ❌

#### Step 3: Check Port 5000
Make sure port 5000 is not being used by another program:

**Windows:**
```powershell
netstat -ano | findstr :5000
```

If something is using port 5000, either:
- Stop that program, OR
- Change port in `app.py` (last line): `app.run(debug=True, port=5001, ...)`
- Update `script.js`: Change `localhost:5000` to `localhost:5001`

#### Step 4: Check Browser Console
1. Open website: `http://localhost:5000`
2. Press **F12** (Developer Tools)
3. Go to **Console** tab
4. Look for errors

You should see:
```
API Base URL: http://localhost:5000/api
Current location: http://localhost:5000/
```

#### Step 5: Test Connection
1. Click **"Connect"** button
2. Watch terminal for messages
3. Check connection status (green/red dot)

---

## 🔴 Common Issues & Fixes

### Issue 1: "Backend server not detected"
**Cause:** Backend not running

**Fix:**
```bash
python app.py
```
Keep the terminal open!

---

### Issue 2: "Cannot connect to backend server"
**Cause:** Backend running but frontend can't reach it

**Fixes:**
1. Make sure you're opening `http://localhost:5000` (not file://)
2. Check firewall isn't blocking port 5000
3. Try restarting backend: Stop (Ctrl+C) and run `python app.py` again

---

### Issue 3: "CORS error" in browser console
**Cause:** CORS configuration issue

**Fix:** Already fixed in code, but if persists:
- Make sure you're using `http://localhost:5000` (not file://)
- Check `app.py` has: `CORS(app, resources={r"/*": {"origins": "*"}})`

---

### Issue 4: Commands work but show "Failed to fetch"
**Cause:** Network timeout or backend slow

**Fix:**
- Wait a few seconds and try again
- Check backend terminal for errors
- Restart backend server

---

### Issue 5: "credentials.json not found"
**Cause:** OAuth credentials missing

**Fix:**
1. Follow `SETUP_CREDENTIALS.md`
2. Download `credentials.json` from Google Cloud Console
3. Place it in `voice_email_sorter/` folder

---

## 🧪 Quick Test

### Test 1: Backend Health
```bash
# In browser, go to:
http://localhost:5000/api/health
```
Should return JSON with `"status":"healthy"`

### Test 2: Frontend Connection
1. Open `http://localhost:5000`
2. Press F12 → Console tab
3. Type: `fetch('http://localhost:5000/api/health').then(r => r.json()).then(console.log)`
4. Should see: `{status: "healthy", ...}`

### Test 3: Full Flow
1. Start backend: `python app.py`
2. Open: `http://localhost:5000`
3. Click **"Connect"** button
4. Wait for green dot
5. Type: `show unread emails`
6. Press Enter
7. Should see results!

---

## 📋 Checklist

Before reporting issues, check:

- [ ] Backend is running (`python app.py`)
- [ ] Backend shows "Frontend: http://localhost:5000"
- [ ] Opening `http://localhost:5000/api/health` works
- [ ] Browser console shows API URL correctly
- [ ] No firewall blocking port 5000
- [ ] Using `http://localhost:5000` (not file://)
- [ ] `credentials.json` exists (for Gmail features)

---

## 🆘 Still Not Working?

1. **Check Backend Terminal:**
   - Look for error messages
   - Check if it says "Running on http://0.0.0.0:5000"

2. **Check Browser Console (F12):**
   - Look for red error messages
   - Check Network tab for failed requests

3. **Try Different Browser:**
   - Chrome/Edge work best
   - Firefox also works

4. **Restart Everything:**
   - Stop backend (Ctrl+C)
   - Close browser
   - Start backend: `python app.py`
   - Open browser: `http://localhost:5000`

---

## 💡 Pro Tips

1. **Always keep backend running** while using frontend
2. **Check connection status** (green/red dot) before commands
3. **Use browser console** (F12) to see detailed errors
4. **Start backend first**, then open frontend
5. **One terminal for backend**, one for other commands

---

**Most issues are solved by:**
1. Making sure backend is running
2. Using `http://localhost:5000` (not file://)
3. Checking browser console for errors

Need more help? Check the error message in terminal or browser console!

