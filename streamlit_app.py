import streamlit as st

from core.engine import NoahEngine


st.set_page_config(
    page_title="Noah",
    page_icon="N",
    layout="centered"
)


with open("assets/noah.css", "r", encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )


if "engine" not in st.session_state:
    st.session_state.engine = NoahEngine()

if "messages" not in st.session_state:
    st.session_state.messages = []


st.markdown(
    """
    <div class="title">
        NOAH
    </div>

    <div class="subtitle">
        I am all Yours
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


prompt = st.chat_input("Type your message...")

if prompt:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Noah is thinking..."):
            reply = st.session_state.engine.chat(prompt)

        st.markdown(reply)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": reply
        }
    )
