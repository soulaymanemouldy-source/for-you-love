import streamlit as st
import time

st.set_page_config(
    page_title="For You ❤️",
    page_icon="❤️",
    layout="centered"
)

st.markdown(
    """
    <style>
    body {
        background-color: #c62828;
    }
    .stApp {
        background-color: #c62828;
    }
    .message {
        color: white;
        text-align: center;
        font-size: 18px;
        line-height: 1.8;
    }
    .btn {
        display: flex;
        justify-content: center;
    }
    </style>
    """,
    unsafe_allow_html=True
)

message_lines = [
    "💖 Happy Valentine's Day 💖",
    "",
    "HABHOUBA 🌸",
    "",
    "I made this program for you, I hope you like it 🤗💌",
    "",
    "After 7 years knowing you, I love you more than words can say ❤️🌹",
    "",
    "I love you every day, every minute,",
    "every second, and every moment ❤️✨",
    "",
    "You make my life more beautiful",
    "just by being in it 💕",
    "",
    "From SOUSOU 224💖"
]

if "show" not in st.session_state:
    st.session_state.show = False

st.markdown("<div class='btn'>", unsafe_allow_html=True)
if not st.session_state.show:
    if st.button("💝 Click with love 💝"):
        st.session_state.show = True
st.markdown("</div>", unsafe_allow_html=True)

if st.session_state.show:
    placeholder = st.empty()
    text = ""
    for line in message_lines:
        text += line + "<br>"
        placeholder.markdown(
            f"<div class='message'>{text}</div>",
            unsafe_allow_html=True
        )
        time.sleep(0.4)
