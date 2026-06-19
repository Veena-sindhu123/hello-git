# app.py

import streamlit as st
from router import route_query

st.set_page_config(page_title="Smart Home Agent", page_icon="🏠")

st.title("🏠 Smart Home AI Agent System")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# show history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# input
user_input = st.chat_input("Control your smart home...")

if user_input:

    # user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # response
    response = route_query(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)