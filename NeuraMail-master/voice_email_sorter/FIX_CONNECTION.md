# 🔧 Fix "Failed to fetch" Error - Step by Step

## 🎯 The Problem
You're seeing: **"Error: Failed to fetch"** when trying to use commands.

This means the **frontend cannot connect to the backend server**.

---

## ✅ Solution (Follow These Steps Exactly)

### Step 1: Open TWO Terminal Windows

**Terminal 1** - For Backend:
```bash
cd "C:\Users\HP\OneDrive\Desktop\New folder (3)\voice_email_sorter"
python app.py
```

**Keep this terminal open!** You should see:
```
🚀 Voice Email ML API Server Starting...
🌐 Frontend: http://localhost:5000
 * Running on http://0.0.0.0:5000
```

### Step 2: Test Backend is Working

**In Terminal 2** (new window), run:
```bash
cd "C:\Users\HP\OneDrive\Desktop\New folder (3)\voice_email_sorter"
python test_connection.py
```

OR open in browser:
```
http://localhost:5000/api/health
```

You should see JSON response. If you see this → Backend is working! ✅

### Step 3: Open Website Correctly

**IMPORTANT:** Don't double-click `index.html`!

Instead:
1. Make sure backend is running (Step 1)
2. Open browser
3. Go to: **`http://localhost:5000`**

**NOT:** `file:///C:/Users/...` (this won't work!)

### Step 4: Check Connection Status

1. Look at terminal header - should show connection status
2. Click **"Connect"** button
3. Wait for green dot (connected)
4. Then try commands

---

## 🔍 Quick Diagnosis

### Test 1: Is Backend Running?
```bash
# In browser, go to:
http://localhost:5000/api/health
```

**If you see JSON** → Backend is running ✅
**If you see "Can't reach this page"** → Backend not running ❌

### Test 2: Check Browser Console
1. Open `http://localhost:5000`
2. Press **F12**
3. Go to **Console** tab
4. Look for:
   ```
   API Base URL: http://localhost:5000/api
   ```

**If you see this** → Frontend configured correctly ✅
**If you see errors** → Check the error message

---

## 🐛 Common Fixes

### Fix 1: Backend Not Running
**Symptom:** "Failed to fetch" or "Cannot connect"

**Solution:**
```bash
python app.py
```
Keep terminal open!

### Fix 2: Wrong URL
**Symptom:** Opening `index.html` directly (file://)

**Solution:**
- Don't double-click HTML file
- Use: `http://localhost:5000`
- Backend serves the frontend automatically

### Fix 3: Port Already in Use
**Symptom:** Backend won't start, says "port already in use"

**Solution:**
```bash
# Find what's using port 5000
netstat -ano | findstr :5000

# Kill the process, or change port in app.py:
# Change: app.run(debug=True, port=5001, ...)
```

### Fix 4: Firewall Blocking
**Symptom:** Backend runs but frontend can't connect

**Solution:**
- Allow Python through Windows Firewall
- Or temporarily disable firewall to test

---

## 📋 Complete Working Flow

1. **Terminal 1:**
   ```bash
   cd voice_email_sorter
   python app.py
   ```
   Wait for: "Running on http://0.0.0.0:5000"

2. **Browser:**
   - Open: `http://localhost:5000`
   - Wait for page to load
   - Check connection status (should show "Checking...")

3. **Click "Connect" Button:**
   - Terminal shows: "Initializing Gmail connection..."
   - Wait for: "Connected to: your-email@gmail.com"
   - Status changes to green dot

4. **Use Commands:**
   - Type in terminal OR
   - Click quick command buttons OR
   - Use voice button

---

## ✅ Verification Checklist

Before using commands, verify:

- [ ] Backend terminal shows "Running on http://0.0.0.0:5000"
- [ ] Browser shows `http://localhost:5000` (not file://)
- [ ] Browser console (F12) shows: "API Base URL: http://localhost:5000/api"
- [ ] Connection status shows green dot (or at least "Checking...")
- [ ] Clicked "Connect" button and it succeeded
- [ ] Terminal shows "Gmail API ready!"

---

## 🚨 Still Not Working?

### Check Backend Terminal:
Look for error messages like:
- "credentials.json not found" → Need OAuth setup
- "Port already in use" → Change port or kill process
- "Module not found" → Run `pip install -r requirements.txt`

### Check Browser Console (F12):
Look for:
- Red error messages
- Network tab → Failed requests
- Console tab → JavaScript errors

### Try This:
1. **Stop everything** (Ctrl+C in backend terminal)
2. **Close browser**
3. **Start fresh:**
   ```bash
   python app.py
   ```
4. **Open browser:** `http://localhost:5000`
5. **Click "Connect"**
6. **Try a command**

---

## 💡 Pro Tip

**Always:**
1. Start backend FIRST (`python app.py`)
2. THEN open browser (`http://localhost:5000`)
3. Click "Connect" button
4. Wait for green dot
5. Then use commands

**The backend MUST be running before you can use the frontend!**

---

**Follow these steps and your connection will work! 🚀**

