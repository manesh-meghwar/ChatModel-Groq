# 🤖 Dynamic GenAI Chatbot (Groq & Streamlit)

A context-aware, dynamic chatbot web application built with **Streamlit**, **LangChain**, and **Groq**. It uses the ultra-fast `openai/gpt-oss-20b` model to provide real-time responses while remembering the conversation history.

## ✨ Features
- **Real-time Chat Interface:** A clean, ChatGPT-like UI using Streamlit's chat elements.
- **Memory (Context Aware):** The app stores the conversation history in `st.session_state`, allowing the AI to remember previous messages in the session.
- **Blazing Fast:** Powered by the Groq API and their LPU (Language Processing Unit) inference engine.
- **Secure:** API keys are managed securely using `.env` files.

## 🛠️ Prerequisites
Before you begin, ensure you have:
- **Python 3.9+** installed on your system.
- A **Groq API Key**. You can get one for free at [console.groq.com](https://console.groq.com).



