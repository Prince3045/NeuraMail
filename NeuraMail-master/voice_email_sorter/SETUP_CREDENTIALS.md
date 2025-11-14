# 🔐 Setting Up Google OAuth Credentials

This guide will help you set up OAuth 2.0 credentials for the Voice-Controlled Email Sorter.

## Step-by-Step Instructions

### 1. Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click on the project dropdown at the top
3. Click "New Project"
4. Enter a project name (e.g., "Voice Email Sorter")
5. Click "Create"
6. Wait for the project to be created and select it

### 2. Enable Gmail API

1. In the Google Cloud Console, go to **APIs & Services** > **Library**
2. Search for "Gmail API"
3. Click on "Gmail API" from the results
4. Click the **Enable** button
5. Wait for the API to be enabled (this may take a minute)

### 3. Configure OAuth Consent Screen

1. Go to **APIs & Services** > **OAuth consent screen**
2. Choose **External** (for personal/testing use)
3. Click **Create**
4. Fill in the required information:
   - **App name**: Voice Email Sorter (or any name)
   - **User support email**: Your email address
   - **Developer contact information**: Your email address
5. Click **Save and Continue**
6. On the **Scopes** page:
   - Click **Add or Remove Scopes**
   - Search for and add these scopes:
     - `https://www.googleapis.com/auth/gmail.modify`
     - `https://www.googleapis.com/auth/gmail.send`
     - `https://www.googleapis.com/auth/gmail.compose`
   - Click **Update** then **Save and Continue**
7. On the **Test users** page:
   - Click **Add Users**
   - Add your Gmail address
   - Click **Add** then **Save and Continue**
8. Review and go back to the dashboard

### 4. Create OAuth 2.0 Credentials

1. Go to **APIs & Services** > **Credentials**
2. Click **Create Credentials** > **OAuth client ID**
3. If prompted, select **Desktop app** as the application type
4. Enter a name: "Voice Email Sorter Client" (or any name)
5. Click **Create**
6. A popup will appear with your **Client ID** and **Client Secret**
7. Click **Download JSON** (or copy the credentials)
8. Save the downloaded file as `credentials.json` in the `voice_email_sorter/` directory

### 5. Verify credentials.json Format

Your `credentials.json` should look like this:

```json
{
  "installed": {
    "client_id": "123456789-abcdefghijklmnop.apps.googleusercontent.com",
    "project_id": "your-project-id",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_secret": "GOCSPX-abcdefghijklmnopqrstuvwxyz",
    "redirect_uris": ["http://localhost"]
  }
}
```

### 6. First Run Authentication

1. Run the application: `python main.py`
2. A browser window will open automatically
3. Sign in with your Google account (the one you added as a test user)
4. Click **Allow** to grant permissions
5. You may see a warning about the app not being verified - click **Advanced** > **Go to Voice Email Sorter (unsafe)**
6. The application will create a `token.json` file automatically
7. You're all set!

## Troubleshooting

### "credentials.json not found"
- Make sure the file is named exactly `credentials.json`
- Verify it's in the `voice_email_sorter/` directory
- Check the file extension (should be `.json`, not `.json.txt`)

### "Access blocked: This app's request is invalid"
- Make sure you added your email as a test user in OAuth consent screen
- Verify all required scopes are added
- Try deleting `token.json` and re-authenticating

### "Redirect URI mismatch"
- Ensure your OAuth client is set as "Desktop app" type
- The redirect URI should be `http://localhost` (automatically set for desktop apps)

### Token expired
- Delete `token.json` and run the application again
- The app will automatically refresh tokens when possible

## Security Reminders

⚠️ **IMPORTANT**: 
- Never share your `credentials.json` or `token.json` files
- Don't commit these files to Git (they're in `.gitignore`)
- Keep your Client Secret secure
- If credentials are compromised, revoke them in Google Cloud Console and create new ones

## Need Help?

If you encounter issues:
1. Check that Gmail API is enabled
2. Verify OAuth consent screen is configured
3. Ensure you're using the correct Google account
4. Review error messages in the console for specific issues

