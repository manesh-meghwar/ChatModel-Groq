# 🤖 Dynamic GenAI Chatbot (Groq & Streamlit)

![Chatbot Demo](images/Screenshot1.png) 
![Chatbot Demo](images/Screenshot2.png) 
![Chatbot Demo](images/Screenshot3.png) 
<!-- IMPORTANT: Make sure your screenshot is saved as images/screenshot.png in your repo. If you named it differently, change the link above! -->

A context-aware, dynamic chatbot web application built with **Streamlit**, **LangChain**, and **Groq**. It uses the ultra-fast `openai/gpt-oss-20b` model to provide real-time responses while remembering the conversation history.

## 📖 Table of Contents
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Prerequisites](#%EF%B8%8F-prerequisites)
- [How to Run Locally](#-how-to-run-locally)
- [Deploying to the Web (Free)](#-deploying-to-the-web-free)
- [Project Structure](#-project-structure)

---

## ✨ Features
- **Real-time Chat Interface:** A clean, ChatGPT-like UI using Streamlit's chat elements (`st.chat_message` and `st.chat_input`).
- **Memory (Context Aware):** The app stores the conversation history in Streamlit's `session_state`, allowing the AI to remember previous messages in the current session.
- **Blazing Fast Inference:** Powered by the Groq API and their LPU (Language Processing Unit) inference engine.
- **Secure by Design:** API keys are managed securely using `.env` files and are never exposed in the source code.

---

## 🧰 Tech Stack
- **Frontend:** [Streamlit](https://streamlit.io/)
- **LLM Orchestration:** [LangChain](https://www.langchain.com/)
- **AI Model Provider:** [Groq](https://groq.com/) (Model: `openai/gpt-oss-20b`)
- **Environment Management:** `python-dotenv`

---

## 🛠️ Prerequisites
Before you begin, ensure you have:
1. **Python 3.9+** installed on your system.
2. A **Groq API Key**. You can get one for free at [console.groq.com](https://console.groq.com).

---