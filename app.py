# app.py — Friday – Your Farming AI | Animated Gradient Theme
import streamlit as st
import os
from ollama_predict import predict_with_ollama, get_cultivation_guide, kisan_chatbot
from soil_analyzer import read_soil_report, recommend_crop_from_soil
from voice_output import text_to_speech_wav
from telugu_translations import TRANSLATIONS
from telugu_crops import get_telugu_crop, get_english_crop
from telugu_utils import translate_to_telugu, translate_to_english

# Page config
st.set_page_config(page_title="Friday – Your Farming AI", page_icon="🤖", layout="centered")

# Language state
if 'lang' not in st.session_state:
    st.session_state.lang = 'en'

def get_text(key):
    return TRANSLATIONS.get(key, key) if st.session_state.lang == 'te' else key

# Custom CSS for Friday Theme (Marvel-inspired + smooth animations)
st.markdown("""
<style>
/* Gradient background */
body {
    background: linear-gradient(135deg, #ff6b6b, #ffa500, #6e45e2);
    background-size: 400% 400%;
    animation: gradientBG 15s ease infinite;
    color: white;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

@keyframes gradientBG {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Header */
.big-title {
    font-size: 40px;
    font-weight: bold;
    text-align: center;
    margin-bottom: 5px;
    background: linear-gradient(to right, #ff6b6b, #ffa500);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    animation: fadeInUp 1s ease-out;
}

.subtitle {
    text-align: center;
    color: #ddd;
    margin-bottom: 25px;
    font-size: 16px;
    animation: fadeIn 1s ease-out;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 2px;
}
.stTabs [data-baseweb="tab"] {
    height: 40px;
    padding: 0 20px;
    border-radius: 8px 8px 0 0;
    background: linear-gradient(to right, #4a00e0, #8e2de2);
    color: white;
    font-weight: bold;
    transition: all 0.3s ease;
}
.stTabs [data-baseweb="tab"]:hover {
    background: linear-gradient(to right, #8e2de2, #4a00e0);
    transform: translateY(-2px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.3);
}

/* Buttons */
.stButton>button {
    background: linear-gradient(to right, #ff6b6b, #ffa500);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 25px;
    font-weight: bold;
    box-shadow: 0 4px 8px rgba(0,0,0,0.3);
    transition: all 0.3s ease;
}
.stButton>button:hover {
    background: linear-gradient(to right, #ffa500, #ff6b6b);
    transform: scale(1.05);
    box-shadow: 0 6px 12px rgba(0,0,0,0.4);
    animation: pulse 1s cubic-bezier(0.455, 0.03, 0.515, 0.955) infinite;
}

@keyframes pulse {
    0% { transform: scale(1.05); box-shadow: 0 6px 12px rgba(0,0,0,0.4); }
    50% { transform: scale(1.0); box-shadow: 0 4px 8px rgba(0,0,0,0.3); }
    100% { transform: scale(1.05); box-shadow: 0 6px 12px rgba(0,0,0,0.4); }
}

/* Result Box */
.result-box {
    background: linear-gradient(135deg, #4a00e2, #8e2de2);
    color: white;
    padding: 20px;
    border-radius: 12px;
    margin: 15px 0;
    font-size: 16px;
    line-height: 1.5;
    box-shadow: 0 4px 12px rgba(0,0,0,0.4);
    border-left: 5px solid #ff6b6b;
    animation: fadeInUp 0.5s ease-out;
}

/* Chat Bubble */
.chat-bubble {
    background: linear-gradient(135deg, #ff6b6b, #ffa500);
    color: white;
    padding: 15px;
    border-radius: 20px;
    max-width: 80%;
    margin: 10px 0;
    box-shadow: 0 4px 8px rgba(0,0,0,0.3);
    animation: fadeIn 0.5s ease-out;
}

.chat-bubble-right {
    background: linear-gradient(135deg, #6e45e2, #88d3ce);
    align-self: flex-end;
    margin-left: auto;
}

/* Crop Cards */
.crop-card {
    background: linear-gradient(135deg, #6e45e2, #88d3ce);
    color: white;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 0 4px 8px rgba(0,0,0,0.3);
    transition: all 0.3s ease;
    cursor: pointer;
}
.crop-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 16px rgba(0,0,0,0.4);
    animation: bounce 0.5s ease-in-out;
}

@keyframes bounce {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-10px); }
}

/* Input Fields */
input, select, textarea {
    background: rgba(255,255,255,0.1);
    color: white;
    border: 1px solid #ddd;
    border-radius: 8px;
    padding: 8px;
    transition: all 0.3s ease;
}
input:focus, select:focus, textarea:focus {
    outline: none;
    border-color: #ff6b6b;
    box-shadow: 0 0 8px rgba(255,107,107,0.5);
}

/* Animations */
@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

</style>
""", unsafe_allow_html=True)

# Header with Friday Logo
st.markdown('<p class="big-title">🤖 Friday – Your Farming AI</p>', unsafe_allow_html=True)
st.markdown(f'<p class="subtitle">{get_text("Offline AI for Andhra Farmers")}</p>', unsafe_allow_html=True)

# Language toggle
col1, col2 = st.columns(2)
with col1:
    if st.radio(get_text("Language"), [get_text("English"), get_text("Telugu")], index=0 if st.session_state.lang == 'en' else 1, horizontal=True) == get_text("Telugu"):
        st.session_state.lang = 'te'
    else:
        st.session_state.lang = 'en'

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    get_text("Cost & Profit"),
    get_text("Soil Report (Image/PDF)"),
    get_text("Cultivation Guide"),
    get_text("Kisan ChatBot")
])

# === TAB 1: Cost & Profit Prediction ===
with tab1:
    st.subheader(get_text("Predict Result"))
    col1, col2 = st.columns(2)
    with col1:
        crops_en = ["Paddy", "Groundnut", "Tomato", "Chilli", "Cotton", "Maize"]
        crops_te = [get_telugu_crop(c) for c in crops_en]
        crop_options = crops_te if st.session_state.lang == 'te' else crops_en
        crop_selected = st.selectbox(get_text("Select Crop"), crop_options, key="crop1")
        crop = get_english_crop(crop_selected) if st.session_state.lang == 'te' else crop_selected
        
        land = st.number_input(get_text("Land Size (Acres)"), min_value=0.1, max_value=50.0, value=1.0, step=0.5, key="land1")
    with col2:
        district = st.text_input(get_text("District"), "East Godavari", key="dist1")
        soil_type = st.selectbox(get_text("Soil Type"), ["Red", "Black", "Sandy", "Alluvial", "Loamy"], key="soil1")
    
    if st.button(get_text("Predict Result"), key="btn_predict", use_container_width=True):
        with st.spinner(get_text("Analyzing with AI...")):
            full_result = predict_with_ollama(crop, land, district, soil_type, lang=st.session_state.lang)
        
        st.markdown(f'<div class="result-box">{full_result.replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)
        
        # Generate audio in selected language
        audio_path = text_to_speech_wav(full_result, "prediction.wav", lang='te' if st.session_state.lang == 'te' else 'en')
        if audio_path and os.path.exists(audio_path):
            st.write(get_text("Click to play audio"))
            st.audio(audio_path, format='audio/wav')

# === TAB 2: Soil Report Upload ===
with tab2:
    st.subheader(get_text("Upload Soil Test Report"))
    st.caption(get_text("Take a photo of your soil report or upload PDF/TXT"))
    
    uploaded_file = st.file_uploader(
        get_text("Supported: JPG, PNG, PDF, TXT"),
        type=["jpg", "jpeg", "png", "pdf", "txt"],
        label_visibility="collapsed"
    )
    
    if uploaded_file:
        file_ext = uploaded_file.name.split('.')[-1].lower()
        temp_path = f"temp_soil_upload.{file_ext}"
        
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        with st.spinner(get_text("Reading soil report with AI...")):
            try:
                soil_data = read_soil_report(temp_path)
                recommended_crop = recommend_crop_from_soil(soil_data)
                
                if os.path.exists(temp_path):
                    os.remove(temp_path)
                
                # Show in Telugu if needed
                display_crop = get_telugu_crop(recommended_crop) if st.session_state.lang == 'te' else recommended_crop
                st.success(f"✅ {get_text('Recommended Crop')}: **{display_crop}**")
                st.json(soil_data)
                
                if st.button(get_text("Show Cost & Profit for This Crop"), key="soil_predict"):
                    with st.spinner(get_text("Calculating...")):
                        demo_result = predict_with_ollama(recommended_crop, 1.0, district or "East Godavari", "Alluvial", lang=st.session_state.lang)
                    
                    st.markdown(f'<div class="result-box">{demo_result.replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)
                    
                    audio_path = text_to_speech_wav(demo_result, "soil_recommendation.wav", lang='te' if st.session_state.lang == 'te' else 'en')
                    if audio_path and os.path.exists(audio_path):
                        st.write(get_text("Listen to recommendation"))
                        st.audio(audio_path, format='audio/wav')
                        
            except Exception as e:
                st.error(get_text("Could not read soil report. Please ensure the image is clear and well-lit."))
                if os.path.exists(temp_path):
                    os.remove(temp_path)

# === TAB 3: Cultivation Guide ===
with tab3:
    st.subheader(get_text("Step-by-Step Cultivation Guide"))
    crops_en = ["Paddy", "Groundnut", "Tomato", "Chilli", "Cotton", "Maize"]
    crops_te = [get_telugu_crop(c) for c in crops_en]
    crop_options = crops_te if st.session_state.lang == 'te' else crops_en
    crop_selected = st.selectbox(get_text("Choose Crop"), crop_options, key="crop_guide")
    crop = get_english_crop(crop_selected) if st.session_state.lang == 'te' else crop_selected
    
    if st.button(get_text("Get Guide"), key="btn_guide", use_container_width=True):
        with st.spinner(get_text("Generating expert guide...")):
            guide = get_cultivation_guide(crop, lang=st.session_state.lang)
        
        st.markdown(f'<div class="result-box">{guide.replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)
        
        audio_path = text_to_speech_wav(guide, "cultivation_guide.wav", lang='te' if st.session_state.lang == 'te' else 'en')
        if audio_path and os.path.exists(audio_path):
            st.write(get_text("Listen to guide"))
            st.audio(audio_path, format='audio/wav')

# === TAB 4: Kisan ChatBot ===
with tab4:
    st.subheader(get_text("Ask Kisan Mitra (Offline AI)"))
    st.caption(get_text("Ask about pests, loans, weather, subsidies — no internet needed!"))
    
    user_question = st.text_input(
        get_text("Type your question:"),
        placeholder=get_text("e.g., How to control tomato leaf curl virus?"),
        key="user_q"
    )
    
    if st.button(get_text("Send"), key="btn_chat", use_container_width=True):
        if user_question.strip():
            with st.spinner(get_text("Kisan Mitra is thinking...")):
                answer = kisan_chatbot(user_question, lang=st.session_state.lang)
            
            # Display as chat bubble
            st.markdown(f'<div class="chat-bubble">{answer.replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)
            
            audio_path = text_to_speech_wav(answer, "chat_answer.wav", lang='te' if st.session_state.lang == 'te' else 'en')
            if audio_path and os.path.exists(audio_path):
                st.write(get_text("Listen to answer"))
                st.audio(audio_path, format='audio/wav')
        else:
            st.warning(get_text("Please enter a question."))

# Footer
st.markdown("---")
st.caption(f"{get_text('100% Offline')} • {get_text('Image Soil Scan')} • {get_text('Telugu/English Audio')} • {get_text('Built for Andhra Pradesh Farmers')}")
st.caption("Made with ❤️ for MakeForAndhra 2025 | Team Friday")