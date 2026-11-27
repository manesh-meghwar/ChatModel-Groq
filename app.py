import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv

# Load API key
load_dotenv()

st.title("🤖 Dynamic GenAI Chatbot (Groq)")
st.write("Ask me anything!")

# 1. Initialize the Chat History in Streamlit's session state
# This ensures the conversation isn't lost when the page reloads
if "messages" not in st.session_state:
    st.session_state.messages = []

# 2. Display previous chat messages
for message in st.session_state.messages:
    # Check if it's a Human or AI message to set the correct avatar
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 3. Create a dynamic chat input box at the bottom
if prompt := st.chat_input("Type your message here..."):
    
    # Add the user's prompt to the chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display the user's message immediately
    with st.chat_message("user"):
        st.markdown(prompt)

    # 4. Generate and display the AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Initialize model
                model = ChatGroq(model="openai/gpt-oss-20b")
                
                # Convert Streamlit history to LangChain message format
                # This allows the AI to remember the conversa
                # tion context!
                history_langchain_format = []
                for msg in st.session_state.messages:
                    if msg["role"] == "user":
                        history_langchain_format.append(HumanMessage(content=msg["content"]))
                    elif msg["role"] == "assistant":
                        history_langchain_format.append(AIMessage(content=msg["content"]))
                
                # Get response using the full conversation history
                result = model.invoke(history_langchain_format)
                
                # Display the response
                st.markdown(result.content)
                
                # Save the AI's response to the chat history
                st.session_state.messages.append({"role": "assistant", "content": result.content})
                
            except Exception as e:
                st.error(f"An error occurred: {e}")