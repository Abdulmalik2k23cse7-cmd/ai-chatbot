# Nova — Python Chatbot

A small interactive chatbot built with **Python** and **Streamlit**. It provides a chat-style interface, keeps conversation history during the session, and responds to a set of common topics using rule-based intent matching.

> **Important:** This starter project is a rule-based chatbot. It does not connect to an LLM or claim to understand arbitrary language. This makes its behavior transparent and easy to extend for a student portfolio.

## Features
- Chat interface with user and assistant message bubbles
- Conversation history using Streamlit session state
- Keyword-based responses about Python, AI, and machine learning
- Date/time response
- Clear-conversation control

## Requirements
- Python 3.9 or newer
- pip

## Run locally
```bash
# 1. Create and activate a virtual environment (recommended)
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the app
streamlit run app.py
```
Streamlit prints a local URL (usually http://localhost:8501) to open in your browser.

## Project structure
```text
AI-Chatbot/
├── app.py
├── requirements.txt
└── README.md
```

## How it works
The `reply_to()` function normalizes the message and checks for known keywords. Streamlit's `st.session_state` stores the conversation so it remains visible after each interaction.

## Ideas for future improvements
1. Add unit tests for the response function.
2. Add a FAQ knowledge base stored in JSON.
3. Add language selection.
4. Connect a real LLM provider through a securely stored API key (never commit secrets).
5. Add moderation, rate limits, and error handling before making it public.

## Portfolio demonstration
Show a few sample prompts in a screenshot, explain the rule-based matching in your own words, and describe one improvement you implemented yourself.
