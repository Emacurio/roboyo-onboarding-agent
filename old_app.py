import asyncio
import streamlit as st
from main import agent


st.set_page_config(
    page_title="Roboyo Onboarding Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Roboyo Onboarding Assistant")
st.caption("Ask me about Workday, IT support, onboarding checklist, vacations, intranet and more.")


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"], unsafe_allow_html=True)


user_input = st.chat_input("Ask your onboarding question...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = asyncio.run(agent.run(user_input))
            response_text = str(response)

        st.markdown(response_text, unsafe_allow_html=True)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response_text
    })