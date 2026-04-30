import asyncio
import streamlit as st
from main import agent


st.set_page_config(
    page_title="Roboyo Onboarding Assistant",
    page_icon="static/roboyo_logo.png",
    layout="centered"
)

st.markdown("""
<style>
.main {
    background-color: #f7f8fb;
}
.block-container {
    max-width: 900px;
    padding-top: 2rem;
}
.header-card {
    background: white;
    padding: 1.5rem 2rem;
    border-radius: 18px;
    border: 1px solid #e6e8ef;
    box-shadow: 0 4px 18px rgba(0,0,0,0.04);
    margin-bottom: 1.5rem;
}
.header-title {
    font-size: 2rem;
    font-weight: 700;
    margin: 0;
    color: #1f2937;
}
.header-subtitle {
    color: #6b7280;
    font-size: 1rem;
    margin-top: 0.4rem;
}
.chip {
    display: inline-block;
    background: #f1f5f9;
    color: #334155;
    padding: 0.35rem 0.75rem;
    border-radius: 999px;
    font-size: 0.85rem;
    margin: 0.25rem 0.25rem 0 0;
}
.stChatMessage {
    border-radius: 16px;
}
</style>
""", unsafe_allow_html=True)


st.markdown("""
<div class="header-card">
    <div style="display:flex; align-items:center; gap:1rem;">
        <img src="static/roboyo_logo.png" width="72">
        <div>
            <p class="header-title">Roboyo Onboarding Assistant</p>
            <p class="header-subtitle">Your internal guide for onboarding resources, tools and first steps.</p>
        </div>
    </div>
    <div style="margin-top:1rem;">
        <span class="chip">Workday</span>
        <span class="chip">IT Support</span>
        <span class="chip">Checklist</span>
        <span class="chip">Vacations</span>
        <span class="chip">Intranet</span>
    </div>
</div>
""", unsafe_allow_html=True)


if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "<p>👋 Welcome! Ask me where to find onboarding resources, or ask me to open a specific page.</p>"
        }
    ]


for message in st.session_state.messages:
    avatar = "static/roboyo_logo.png" if message["role"] == "assistant" else "👤"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"], unsafe_allow_html=True)


user_input = st.chat_input("Ask about Workday, IT Support, checklist, vacations...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    with st.chat_message("assistant", avatar="static/roboyo_logo.png"):
        with st.spinner("Searching onboarding resources..."):
            response = asyncio.run(agent.run(user_input))
            response_text = str(response)

        st.markdown(response_text, unsafe_allow_html=True)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response_text
    })