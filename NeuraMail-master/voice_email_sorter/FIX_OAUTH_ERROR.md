# 🔧 Fix OAuth Access Denied Error

## Problem
You're seeing: **"Error 403: access_denied"** or **"The app is currently being tested"**

This happens when your email is not added as a test user in the OAuth consent screen.

## Solution: Add Your Email as Test User

### Step 1: Go to OAuth Consent Screen
1. Open [Google Cloud Console](https://console.cloud.google.com/)
2. Select your project
3. Go to **APIs & Services** > **OAuth consent screen**

### Step 2: Add Test Users
1. Scroll down to the **Test users** section
2. Click **+ ADD USERS**
3. Enter your email: **prathmesh321vns@gmail.com**
4. Click **Add**
5. Click **Save**

### Step 3: Verify App Name (Optional but Recommended)
Sometimes Google shows the wrong app name. Make sure:
- **App name** is set to something clear (e.g., "Voice Email Sorter")
- **User support email** is your email
- **Developer contact information** is your email

### Step 4: Check Scopes
Make sure these scopes are added:
- ✅ `https://www.googleapis.com/auth/gmail.modify`
- ✅ `https://www.googleapis.com/auth/gmail.send`
- ✅ `https://www.googleapis.com/auth/gmail.compose`

### Step 5: Try Again
1. Delete `token.json` if it exists (to force re-authentication)
2. Run `python main.py` again
3. When browser opens, you should now be able to sign in

## Alternative: Publish the App (For Personal Use)

If you want to avoid test user limitations:

1. Go to **OAuth consent screen**
2. Click **PUBLISH APP** button
3. Confirm publishing
4. Note: This makes the app available to anyone, but for personal use it's fine

## Quick Checklist

- [ ] Email added as test user: prathmesh321vns@gmail.com
- [ ] All required scopes are added
- [ ] OAuth consent screen is saved
- [ ] token.json deleted (if exists) before retry
- [ ] Using the same Google account that was added as test user

## Still Having Issues?

1. **Double-check the email**: Make sure you're signing in with exactly the same email you added as test user
2. **Wait a few minutes**: Sometimes changes take a moment to propagate
3. **Clear browser cache**: Try in an incognito/private window
4. **Check project selection**: Make sure you're in the correct Google Cloud project

