# 🚀 Quick Start Guide - After API Key Leak Fix

## 📋 What You Need to Do RIGHT NOW

### 1️⃣ Get New API Key (2 minutes)
```
🌐 Visit: https://aistudio.google.com/app/apikey
📝 Click: "Create API Key"
📋 Copy: Your new key (starts with AIza...)
```

### 2️⃣ Set Environment Variable (30 seconds)
Open PowerShell in this folder and run:

```powershell
$env:GENAI_API_KEY = "PASTE_YOUR_NEW_KEY_HERE"
```

### 3️⃣ Run Your App (30 seconds)
```powershell
streamlit run caption.py
```

---

## ✅ What Was Fixed

✅ **Removed hardcoded API key** from source code  
✅ **Added environment variable requirement** (more secure)  
✅ **Created .gitignore** to prevent future leaks  
✅ **Added helpful error messages** with fix instructions  
✅ **Created security documentation** (see SECURITY_FIX.md)

---

## 🎯 Testing Your Fix

After setting the environment variable, the app will:
- ✅ Start without errors
- ✅ Show the upload interface
- ✅ Generate captions successfully

If you see the error message in the app:
- ⚠️ You forgot to set `GENAI_API_KEY`
- Follow the instructions shown in the error

---

## 💡 Pro Tips

### Set Permanently (Windows)
```powershell
setx GENAI_API_KEY "your_key_here"
# Then close and reopen PowerShell
```

### Verify It's Set
```powershell
echo $env:GENAI_API_KEY
# Should show your API key
```

### Alternative: Use .env file
Create a file named `.env` in your project folder:
```
GENAI_API_KEY=your_key_here
GENAI_MODEL=gemini-2.0-flash
```

Then install python-dotenv (already in requirements.txt):
```powershell
pip install python-dotenv
```

---

## 🆘 Common Issues

**Problem:** "API Key Missing" error  
**Solution:** Set the environment variable and restart the app

**Problem:** "403 leaked key" error  
**Solution:** You're still using the old key. Get a NEW one!

**Problem:** Environment variable not working  
**Solution:** Make sure you restart the Streamlit app after setting the variable

---

## 📞 Need Help?

1. Check `SECURITY_FIX.md` for detailed instructions
2. Check `README.md` for general app documentation
3. Verify your API key is valid at: https://aistudio.google.com/

---

**Last Updated:** After fixing leaked API key issue
