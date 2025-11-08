# 🔒 URGENT: API Key Security Fix

## ⚠️ What Happened?

Your Google Gemini API key was **leaked on GitHub** and has been automatically **disabled by Google** for security reasons.

**Error:** `403 Your API key was reported as leaked. Please use another API key.`

## ✅ How to Fix (Step-by-Step)

### Step 1: Get a NEW API Key

1. Go to **Google AI Studio**: https://makersuite.google.com/app/apikey
   - OR: https://aistudio.google.com/app/apikey
2. Click **"Create API Key"**
3. Copy your new API key (it will look like: `AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXX`)

### Step 2: Set Environment Variable (PowerShell)

Open PowerShell and run:

```powershell
# Set for current session (temporary)
$env:GENAI_API_KEY = "YOUR_NEW_API_KEY_HERE"

# Verify it's set
echo $env:GENAI_API_KEY
```

**OR** set it permanently:

```powershell
# Set permanently (requires restart of terminal/app)
setx GENAI_API_KEY "YOUR_NEW_API_KEY_HERE"
```

### Step 3: Run Your App

```powershell
cd "c:\Users\nirma\OneDrive\Pictures\Desktop\mini1\Image Caption Generation using Gemini API"
streamlit run caption.py
```

## 🛡️ Security Best Practices

### ✅ DO:
- ✅ Always use environment variables for API keys
- ✅ Add `.env` files to `.gitignore`
- ✅ Use different API keys for development and production
- ✅ Rotate API keys regularly
- ✅ Set API key restrictions in Google Cloud Console

### ❌ DON'T:
- ❌ **NEVER** commit API keys to Git/GitHub
- ❌ **NEVER** hardcode API keys in source code
- ❌ **NEVER** share API keys in screenshots or messages
- ❌ **NEVER** post API keys in public forums

## 🔍 Remove Old API Key from Git History

If you've already committed the old key to GitHub:

```powershell
# 1. Remove the hardcoded key from caption.py (already done)
# 2. Create .gitignore
echo ".env" > .gitignore
echo "*.env" >> .gitignore

# 3. Commit the changes
git add .
git commit -m "Remove hardcoded API key and add .gitignore"

# 4. Push to GitHub
git push origin main
```

**Note:** The old key is already disabled, but you should still remove it from Git history for best practices.

## 📝 Using .env File (Alternative Method)

### Create `.env` file:
```
GENAI_API_KEY=your_new_api_key_here
GENAI_MODEL=gemini-2.0-flash
```

### Add to `.gitignore`:
```
.env
*.env
__pycache__/
*.pyc
```

### Load in Python:
The code already supports environment variables, so just set them and restart the app!

## ✅ Verification Checklist

- [ ] Generated new API key from Google AI Studio
- [ ] Set `GENAI_API_KEY` environment variable
- [ ] Removed old hardcoded key from `caption.py` (✅ Done automatically)
- [ ] Added `.gitignore` to prevent future leaks
- [ ] Tested the app with new key
- [ ] Committed changes to Git (without the key!)

## 🆘 Still Having Issues?

1. **Verify environment variable is set:**
   ```powershell
   echo $env:GENAI_API_KEY
   ```

2. **Check if new API key is valid:**
   ```powershell
   python -c "import google.generativeai as genai; genai.configure(api_key='YOUR_NEW_KEY'); print('✅ Valid!')"
   ```

3. **Make sure you restarted the Streamlit app** after setting the environment variable

## 📚 Resources

- Google AI Studio: https://aistudio.google.com/
- API Key Management: https://makersuite.google.com/app/apikey
- Google API Security Best Practices: https://cloud.google.com/docs/authentication/api-keys

---

**Remember:** API keys are like passwords - never share them publicly! 🔐
