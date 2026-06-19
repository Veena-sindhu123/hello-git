import streamlit as st
from agent import run_agent

st.set_page_config(page_title="Smart Home AI", page_icon="🏠")

st.title("🏠 Production Smart Home AI (LangChain)")

if "chat" not in st.session_state:
    st.session_state.chat = []

for c in st.session_state.chat:
    st.write(c)

user = st.chat_input("Control your home...")

if user:
    response = run_agent(user)

    st.session_state.chat.append(f"You: {user}")
    st.session_state.chat.append(f"AI: {response}")

    st.rerun()