import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

# --- 1. LOAD ENVIRONMENT VARIABLES ---
# This looks for the .env file and loads GEMINI_API_KEY into os.environ
load_dotenv()
api_keyy = os.getenv("GEMINI_API_KEY")

# --- 2. CONFIGURATION & MODEL SETUP ---
st.set_page_config(page_title="Gemini .env Chat", page_icon="🔑")
st.title("🔑 Gemini Chat (via .env)")

# Verify if the key exists before proceeding
if not api_keyy:
    st.error("Error: GEMINI_API_KEY not found in .env file!")
    st.stop()

# Initialize the Gemini Model
genai.configure(api_key=api_keyy)
model = genai.GenerativeModel("gemini-flash-latest")

# --- 3. SESSION STATE (MEMORY) ---
# Keeps the conversation history alive during the session
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history from previous turns
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- 4. CHAT LOGIC ---
if prompt := st.chat_input("Type your message here..."):
    # 1. Display User Message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 2. Get and Display Assistant Response
    with st.chat_message("assistant"):
        try:
            # Generate the text response
            response = model.generate_content(prompt)
            st.markdown(response.text)
            
            # Save response to history
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error(f"API Error: {e}")