import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Nova AI Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 Nova — Python Chatbot")
st.caption("An interactive rule-based chatbot built with Python and Streamlit.")
st.info("Portfolio note: this version uses rule-based responses (not a connected LLM). See README for extension ideas.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I'm Nova. Ask me about Python, AI, or type **help** to see what I can do."}
    ]

def reply_to(message: str) -> str:
    text = message.lower().strip()
    if any(x in text for x in ("hello", "hi", "hey", "salam", "assalam")):
        return "Hello! 👋 What would you like to learn about today?"
    if "your name" in text or "who are you" in text:
        return "I'm Nova, a demo chatbot created with Python and Streamlit."
    if "time" in text or "date" in text:
        return f"The app server's current date and time is {datetime.now().strftime('%d %B %Y, %I:%M %p')}."
    if "python" in text:
        return "Python is a readable, general-purpose programming language used in automation, web development, data science, and AI."
    if "artificial intelligence" in text or text == "ai" or " ai " in f" {text} ":
        return "Artificial Intelligence (AI) is the study of building systems that perform tasks commonly associated with human intelligence."
    if "machine learning" in text:
        return "Machine learning is a branch of AI in which models learn patterns from data to make predictions or decisions."
    if "help" in text:
        return "Try: “What is Python?”, “Explain AI”, “What is machine learning?”, “What time is it?”, or say hello."
    if "thank" in text:
        return "You're welcome! 😊"
    return "I don't have a prepared answer for that yet. Try asking about Python, AI, machine learning, or type **help**."

for item in st.session_state.messages:
    with st.chat_message(item["role"]):
        st.markdown(item["content"])

prompt = st.chat_input("Type your message…")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    answer = reply_to(prompt)
    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.rerun()

with st.sidebar:
    st.header("About Nova")
    st.write("A simple conversational interface demonstrating Python functions, conditional logic, and Streamlit session state.")
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.markdown("---")
    st.caption("Created as a Computer Science portfolio project.")
