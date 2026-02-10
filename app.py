import streamlit as st
from groq import Groq
import os

# -----------------------------
# CONFIG
# -----------------------------

API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=API_KEY)

MODEL_NAME = "llama-3.3-70b-versatile"


# ----------------------------
# STREAMLIT UI
# ----------------------------

st.set_page_config(page_title="Groq Chatbot", page_icon="🤖")
st.title("🤖 Groq Chat (Session Memory)")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ----------------------------
# USER INPUT
# ----------------------------

user_input = st.chat_input("Type your message...")

if user_input:

    # Store user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # ----------------------------
    # AI RESPONSE
    # ----------------------------
    with st.chat_message("assistant"):
        message_placeholder = st.empty()

        try:
            chat_completion = client.chat.completions.create(
                messages=st.session_state.messages,
                model=MODEL_NAME,
            )

            bot_reply = chat_completion.choices[0].message.content

            message_placeholder.markdown(bot_reply)

            # Store bot reply
            st.session_state.messages.append(
                {"role": "assistant", "content": bot_reply}
            )

        except Exception as e:
            message_placeholder.error(f"Error: {str(e)}")