# Image Caption Generation using Gemini API

A Streamlit web application that generates captions for images using Google's Gemini AI models.

## Features

- Upload images (JPG, JPEG, PNG)
- Generate AI-powered image captions
- Responsive UI with custom styling
- Robust error handling with helpful model suggestions

## Prerequisites

- Python 3.8 or higher
- Google Gemini API key

## Installation

1. Install required packages:
```powershell
pip install -r requirements.txt
```

2. Set your API key as an environment variable (recommended for security):
```powershell
$env:GENAI_API_KEY = "YOUR_API_KEY_HERE"
```

## Running the Application

Navigate to the project directory and run:
```powershell
cd "c:\Users\nirma\OneDrive\Pictures\Desktop\mini1\Image Caption Generation using Gemini API"
streamlit run caption.py
```

The app will open in your default web browser at `http://localhost:8501`

## Configuration

### Environment Variables

- `GENAI_API_KEY`: Your Google Gemini API key (recommended)
- `GENAI_MODEL`: Model name to use (default: `gemini-2.0-flash`)

### Available Models

The app uses `gemini-2.0-flash` by default, which supports image generation. Other available models include:
- `gemini-2.5-flash` (faster, newer)
- `gemini-2.5-pro` (more accurate)
- `gemini-2.0-flash-001` (specific version)

To change the model:
```powershell
$env:GENAI_MODEL = "gemini-2.5-flash"
streamlit run caption.py
```

## Usage

1. Click "Choose an image..." to upload an image
2. Click "Generate Caption" 
3. The AI will analyze the image and generate a descriptive caption

## Recent Fixes

### Issue: Model Not Found (404 Error)
**Problem:** The original code used `gemini-1.5-flash` which is no longer available in the API.

**Solution:** 
- Updated default model to `gemini-2.0-flash` (current stable version)
- Added robust error handling that catches model errors
- Implemented automatic model listing when errors occur
- Added environment variable support for easy model switching
- Added helpful UI messages with instructions

### Issue: Missing Dependencies
**Problem:** `google-generativeai` package was not installed.

**Solution:**
- Installed all required packages from requirements.txt
- Verified all imports work correctly

## Troubleshooting

### Model Not Found Error
If you see a "Model not found" error:
1. The app will automatically list available models
2. Choose one from the list
3. Set it using: `$env:GENAI_MODEL = "model-name"`
4. Restart the app

### Import Errors
Ensure all packages are installed:
```powershell
pip install -r requirements.txt
```

### API Key Issues
- Make sure your API key is valid
- Check that the API key has access to Gemini models
- Try setting it as an environment variable instead of hardcoding

## Security Note

⚠️ **Important:** Never commit API keys to version control. Always use environment variables:

```powershell
# Set temporarily (current session only)
$env:GENAI_API_KEY = "your-key-here"

# Set permanently (requires new terminal)
setx GENAI_API_KEY "your-key-here"
```

## Project Structure

```
Image Caption Generation using Gemini API/
├── caption.py           # Main Streamlit application
├── requirements.txt     # Python dependencies
├── static/
│   └── styles.css      # Custom CSS styles
└── README.md           # This file
```

## License

This project is for educational purposes.
