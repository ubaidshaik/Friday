# audio_player.py
import streamlit as st
import os
import base64

def create_audio_player(audio_file_path, title="Audio"):
    """Create a custom audio player with waveform-like UI"""
    if not os.path.exists(audio_file_path):
        st.error("Audio file not found.")
        return
    
    # Read audio file as bytes
    with open(audio_file_path, "rb") as f:
        audio_bytes = f.read()
    
    # Encode to base64
    b64 = base64.b64encode(audio_bytes).decode()
    
    # HTML/CSS/JS for player
    html_code = f"""
    <div style="background:#2d2d2d; padding:15px; border-radius:10px; margin:10px 0;">
        <h4 style="color:white; margin:0;">🔊 {title}</h4>
        <div style="height:80px; background:#1e1e1e; border-radius:8px; padding:10px; position:relative; overflow:hidden;">
            <!-- Fake waveform -->
            <div style="height:40px; background:#4a4a4a; border-radius:5px; margin:5px 0; position:relative;">
                <div style="position:absolute; top:0; left:0; width:100%; height:100%; background:linear-gradient(90deg, #4ade80 0%, #22c55e 50%, #16a34a 100%); opacity:0.7;"></div>
                <div style="position:absolute; top:0; left:0; width:100%; height:100%; background:linear-gradient(90deg, #4ade80 0%, #22c55e 50%, #16a34a 100%); animation: wave 2s infinite linear;"></div>
            </div>
            <!-- Controls -->
            <div style="display:flex; align-items:center; gap:10px; margin-top:10px;">
                <button onclick="document.getElementById('audio_{title}').play()" style="background:#2E8B57; color:white; border:none; padding:5px 10px; border-radius:5px;">▶️ Play</button>
                <button onclick="document.getElementById('audio_{title}').pause()" style="background:#2E8B57; color:white; border:none; padding:5px 10px; border-radius:5px;">⏸️ Pause</button>
                <input type="range" min="0" max="1" step="0.1" value="1" oninput="document.getElementById('audio_{title}').volume=this.value" style="width:100px;">
                <span style="color:white;">Volume</span>
            </div>
        </div>
        <audio id="audio_{title}" src="data:audio/wav;base64,{b64}" style="display:none;"></audio>
    </div>
    <style>
    @keyframes wave {{
        0% {{ background-position: 0% 0%; }}
        100% {{ background-position: 100% 0%; }}
    }}
    </style>
    """
    
    st.markdown(html_code, unsafe_allow_html=True)