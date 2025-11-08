# Q&A Chatbot
#from langchain.llms import OpenAI

import streamlit as st
import os
import pathlib
import textwrap
from PIL import Image
import google.generativeai as genai

# Configure Google Generative AI
# IMPORTANT: You MUST set the GENAI_API_KEY environment variable with your new API key
# The old API key was leaked and has been disabled by Google for security.
api_key = os.environ.get("GENAI_API_KEY")
if not api_key:
    st.error("⚠️ **API Key Missing!**")
    st.error("Your previous API key was leaked and disabled by Google.")
    st.info("**Steps to fix:**\n\n"
            "1. Go to https://makersuite.google.com/app/apikey (or Google AI Studio)\n"
            "2. Create a NEW API key\n"
            "3. Set it as an environment variable:\n\n"
            "   **PowerShell:**\n"
            "   ```\n"
            "   $env:GENAI_API_KEY = \"YOUR_NEW_API_KEY\"\n"
            "   ```\n\n"
            "4. Restart this Streamlit app\n\n"
            "⚠️ **NEVER** commit API keys to GitHub!")
    st.stop()

genai.configure(api_key=api_key)


## Function to load Gemini model and get response
def get_gemini_response(prompt, image):
    """Generate a caption using the configured GenerativeModel.

    Behavior:
    - Uses model name from GENAI_MODEL env var if present, otherwise defaults to 'gemini-2.0-flash'.
    - On NotFound (model unsupported or wrong API version), attempts to list available models
      and shows them in the Streamlit UI to help the user pick a supported model.
    - Returns a friendly error string when generation fails so the app doesn't crash.
    """
    model_name = os.environ.get("GENAI_MODEL", "gemini-2.0-flash")
    try:
        model = genai.GenerativeModel(model_name)
        if prompt != "":
            response = model.generate_content([prompt, image])
        else:
            response = model.generate_content(image)
        # Many responses expose .text — fall back to string conversion if missing.
        return getattr(response, "text", str(response))

    except Exception as e:
        # Surface a helpful message in the Streamlit app and try to list models.
        err_str = str(e)
        st.error(f"Model request failed with '{model_name}': {err_str}")
        try:
            models = genai.list_models()
            # Filter models that support generateContent (vision/multimodal)
            model_names = []
            for m in models:
                # Check if model supports generateContent
                supported_methods = getattr(m, "supported_generation_methods", [])
                if "generateContent" in supported_methods:
                    if isinstance(m, dict) and "name" in m:
                        model_names.append(m["name"])
                    else:
                        # object-like response: attempt attribute access
                        name = getattr(m, "name", None)
                        if name:
                            model_names.append(name)

            # Show a short list of available models to guide the user.
            if model_names:
                st.info(f"✅ Available models that support image generation (first 15 shown):\n\n" + 
                       "\n".join([f"• {m.replace('models/', '')}" for m in model_names[:15]]))
                st.info("💡 **How to fix:** Set the GENAI_MODEL environment variable to one of the above models.\n\n" +
                       "Example (PowerShell):\n```powershell\n$env:GENAI_MODEL = \"gemini-2.0-flash\"\n```\n\n" +
                       "Then restart the Streamlit app.")
            else:
                st.info("No models were returned by the API. Ensure your API key and API version are correct.")
        except Exception as e2:
            st.warning("Could not list models: " + str(e2))

        return "❌ Error: model request failed — see messages above for details."

##initialize our streamlit app

st.set_page_config(page_title="Conversational Image Recognition chatbot")

st.header("Conversational Image Recognition chatbot")

# Custom CSS
st.markdown('''
    <style>
    .main {
        padding: 20px;
        border-radius: 10px;
        background-color: #f5f5f5;
    }
    
    .stHeader {
        background-color: #8E93EF;
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
    }
    
    # .upload-box {
    #     border: 2px dashed #cccccc;
    #     padding: 20px;
    #     border-radius: 10px;
    #     text-align: center;
    #     margin: 20px 0;
    # }
    
    # .caption-box {
    #     background-color: white;
    #     padding: 20px;
        border-radius: 10px;
    #     box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    #     margin-top: 20px;
    # }
    
    .stButton>button {
        background-color: #2e7d32;
        color: white;
        border-radius: 5px;
        padding: 10px 20px;
        width: 100%;
    }
    </style>
''', unsafe_allow_html=True)

st.markdown('<div class="main">', unsafe_allow_html=True)
st.markdown('<div class="stHeader"><h1>Conversational Image Recognition Chatbot</h1></div>', unsafe_allow_html=True)

input="You are an AI-powered image captioning assistant. Your task is to generate accurate, context-aware, and descriptive captions for the given image. Ensure that the caption:1. Clearly describes the main subject, objects, and background. 2. Includes relevant details about colors, shapes, or textures. 3. Captures the action or event in the image (if applicable). 4. Is concise yet informative, ideally under 20 words. 5. Uses natural and grammatically correct language.Now, analyze the provided image and generate a caption."

st.markdown('<div class="upload-box">', unsafe_allow_html=True)
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
st.markdown('</div>', unsafe_allow_html=True)

image=""   
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    # Display image with compatibility across Streamlit versions.
    # Newer Streamlit supports width='stretch'; older versions expect a numeric width
    # or use_container_width/use_column_width. Try the modern API first and fall
    # back gracefully if the runtime raises a TypeError.
    # Prefer container-width APIs (supported in older and newer Streamlit).
    # Try use_container_width first (widely supported), then use_column_width,
    # and finally fall back to the unparameterized form. This avoids passing
    # string values like 'stretch' that some Streamlit versions compare
    # numerically and will raise a TypeError.
    try:
        st.image(image, use_container_width=True)
    except TypeError:
        try:
            st.image(image, use_column_width=True)
        except Exception:
            st.image(image)

submit = st.button("Generate Caption")

if submit:
    response = get_gemini_response(input,image)
    st.markdown('<div class="caption-box">', unsafe_allow_html=True)
    st.subheader("Generated Caption")
    st.write(response)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
