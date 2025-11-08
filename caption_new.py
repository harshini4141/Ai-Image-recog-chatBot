# AI Image Caption Generator with Gemini API

import streamlit as st
import os
from PIL import Image
import google.generativeai as genai

# Configure Google Generative AI
# IMPORTANT: You MUST set the GENAI_API_KEY environment variable with your new API key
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
    """Generate a caption using the configured GenerativeModel."""
    model_name = os.environ.get("GENAI_MODEL", "gemini-2.0-flash")
    try:
        model = genai.GenerativeModel(model_name)
        if prompt != "":
            response = model.generate_content([prompt, image])
        else:
            response = model.generate_content(image)
        return getattr(response, "text", str(response))

    except Exception as e:
        err_str = str(e)
        st.error(f"Model request failed with '{model_name}': {err_str}")
        try:
            models = genai.list_models()
            model_names = []
            for m in models:
                supported_methods = getattr(m, "supported_generation_methods", [])
                if "generateContent" in supported_methods:
                    name = getattr(m, "name", None)
                    if name:
                        model_names.append(name)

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
st.set_page_config(
    page_title="AI Image Caption Generator 🖼️",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Modern Custom CSS with beautiful gradients and animations
st.markdown('''
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main container with gradient background */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        min-height: 100vh;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Content container */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }
    
    /* File uploader styling */
    [data-testid="stFileUploader"] {
        background: white;
        padding: 2.5rem;
        border-radius: 20px;
        border: 3px dashed #667eea;
        transition: all 0.3s ease;
        text-align: center;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #764ba2;
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
    }
    
    [data-testid="stFileUploader"] label {
        font-size: 1.1rem;
        color: #667eea;
        font-weight: 600;
    }
    
    /* Image display */
    [data-testid="stImage"] {
        border-radius: 20px;
        box-shadow: 0 15px 50px rgba(0,0,0,0.2);
        margin: 2rem 0;
        animation: zoomIn 0.6s ease-in-out;
        overflow: hidden;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 1.3rem;
        font-weight: 600;
        padding: 1rem 3rem;
        border-radius: 50px;
        border: none;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
        cursor: pointer;
        margin-top: 1.5rem;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 35px rgba(102, 126, 234, 0.7);
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    .stButton > button:active {
        transform: translateY(0px);
    }
    
    /* Error and info boxes */
    .stAlert {
        border-radius: 15px;
        padding: 1.5rem;
        animation: fadeIn 0.5s ease-in-out;
        background: white;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }
    
    /* Subheader styling */
    h3 {
        color: white !important;
        font-weight: 700 !important;
        text-align: center;
        font-size: 2rem !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        margin-bottom: 1rem !important;
    }
    
    /* Caption result box */
    .stMarkdown {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.15);
        margin-top: 2rem;
        animation: fadeInUp 0.6s ease-in-out;
    }
    
    .stMarkdown p {
        font-size: 1.2rem;
        line-height: 1.8;
        color: #333;
        text-align: center;
    }
    
    /* Divider */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, white, transparent);
        margin: 2rem 0;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { 
            opacity: 0; 
        }
        to { 
            opacity: 1; 
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes zoomIn {
        from {
            opacity: 0;
            transform: scale(0.95);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }
    
    /* Loading spinner */
    .stSpinner > div {
        border-top-color: white !important;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .main {
            padding: 1rem;
        }
        
        h3 {
            font-size: 1.5rem !important;
        }
        
        [data-testid="stFileUploader"] {
            padding: 1.5rem;
        }
        
        .stButton > button {
            font-size: 1.1rem;
            padding: 0.8rem 2rem;
        }
    }
    
    /* Success message styling */
    .success-emoji {
        font-size: 3rem;
        text-align: center;
        animation: bounce 1s ease-in-out;
    }
    
    @keyframes bounce {
        0%, 20%, 50%, 80%, 100% {transform: translateY(0);}
        40% {transform: translateY(-20px);}
        60% {transform: translateY(-10px);}
    }
    </style>
''', unsafe_allow_html=True)

# Header
st.markdown('''
    <div style="text-align: center; padding: 2rem 0;">
        <h1 style="color: white; font-size: 3.5rem; font-weight: 700; margin: 0; text-shadow: 3px 3px 6px rgba(0,0,0,0.3); animation: fadeIn 1s ease-in-out;">
            🖼️ AI Image Caption Generator
        </h1>
        <p style="color: rgba(255,255,255,0.95); font-size: 1.3rem; margin-top: 0.8rem; font-weight: 300;">
            Powered by Google Gemini AI • Transform your images into descriptive captions
        </p>
    </div>
''', unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# Create columns for better layout
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown('''
        <div style="background: white; padding: 2rem; border-radius: 20px; box-shadow: 0 10px 40px rgba(0,0,0,0.15); animation: fadeInUp 0.8s ease-in-out;">
            <h3 style="color: #667eea !important; margin-bottom: 1.5rem;">📤 Upload Your Image</h3>
        </div>
    ''', unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("", type=["jpg", "jpeg", "png"], label_visibility="collapsed")
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, use_container_width=True)

with col2:
    st.markdown('''
        <div style="background: white; padding: 2rem; border-radius: 20px; box-shadow: 0 10px 40px rgba(0,0,0,0.15); animation: fadeInUp 0.8s ease-in-out;">
            <h3 style="color: #667eea !important; margin-bottom: 1.5rem;">✨ Generate Caption</h3>
        </div>
    ''', unsafe_allow_html=True)
    
    # AI prompt
    input_prompt = "You are an AI-powered image captioning assistant. Your task is to generate accurate, context-aware, and descriptive captions for the given image. Ensure that the caption: 1. Clearly describes the main subject, objects, and background. 2. Includes relevant details about colors, shapes, or textures. 3. Captures the action or event in the image (if applicable). 4. Is concise yet informative, ideally under 20 words. 5. Uses natural and grammatically correct language. Now, analyze the provided image and generate a caption."
    
    if uploaded_file is not None:
        submit = st.button("🚀 Generate Caption", use_container_width=True)
        
        if submit:
            with st.spinner("🤖 AI is analyzing your image..."):
                response = get_gemini_response(input_prompt, image)
                
                st.markdown('''
                    <div style="background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%); 
                                padding: 2rem; 
                                border-radius: 15px; 
                                margin-top: 1.5rem;
                                border-left: 5px solid #667eea;
                                box-shadow: 0 8px 30px rgba(0,0,0,0.1);
                                animation: fadeInUp 0.6s ease-in-out;">
                        <h4 style="color: #667eea; margin-bottom: 1rem; font-size: 1.3rem;">📝 Generated Caption:</h4>
                        <p style="color: #333; font-size: 1.1rem; line-height: 1.8; margin: 0;">
                            {}
                        </p>
                    </div>
                '''.format(response), unsafe_allow_html=True)
    else:
        st.info("👈 Please upload an image first to generate a caption")

# Footer
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown('''
    <div style="text-align: center; color: white; padding: 1rem 0; font-size: 0.9rem;">
        <p style="margin: 0; opacity: 0.9;">
            Made with ❤️ using Streamlit & Google Gemini AI
        </p>
    </div>
''', unsafe_allow_html=True)
