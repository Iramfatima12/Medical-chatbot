import os
import groq
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
client = groq.Groq(api_key=os.getenv("GROQ_API_KEY"))

# Page setup
st.set_page_config(
    page_title="Medical AI Assistant 🏥",
    page_icon="🏥",
    layout="centered"
)

st.title("🏥 Medical AI Assistant")
st.caption("Ask any general medical question — powered by AI")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Apna medical question likho..."):
    
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    max_tokens=1000,
    messages=[
        {"role": "system", "content": """You are a helpful medical AI assistant. 
        Answer medical questions clearly and accurately.
        Always remind users to consult a real doctor 
        for serious concerns. Keep answers concise."""},
        *[{"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages]
    ]
)

            answer = response.choices[0].message.content 
            st.markdown(answer)
    
    st.session_state.messages.append({
        "role": "assistant", 
        "content": answer
    })