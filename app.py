import time
from typing import List, Dict, Any

import streamlit as st


st.set_page_config(
    page_title="Chat UI with Streamlit",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def init_state() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = []


def add_message(role: str, text: str = "", images: List[Dict[str, Any]] | None = None) -> None:
    st.session_state.messages.append(
        {
            "role": role,
            "text": text.strip(),
            "images": images or [],
        }
    )


def render_message(msg: Dict[str, Any]) -> None:
    avatar = "🧑" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar):
        if msg.get("text"):
            st.markdown(msg["text"])

        for image_item in msg.get("images", []):
            st.image(
                image_item["bytes"],
                caption=image_item["name"],
                use_container_width=True,
            )


def fake_assistant_reply(user_text: str, image_count: int) -> str:
    # Placeholder assistant response so the UI feels interactive.
    base = "Thanks! I received your message."
    if user_text:
        base += f" You wrote: '{user_text[:150]}'."
    if image_count:
        base += f" You also uploaded {image_count} image(s)."
    return base


def inject_styles() -> None:
    st.markdown(
        """
        <style>
            .stApp {
                background:
                    radial-gradient(circle at 0% 0%, rgba(123, 97, 255, 0.20), transparent 30%),
                    radial-gradient(circle at 100% 0%, rgba(0, 255, 214, 0.14), transparent 26%),
                    linear-gradient(140deg, #0d0f14 0%, #131822 55%, #181a27 100%);
                color: #eef2ff;
            }
            .block-container {
                max-width: 940px;
                padding-top: 1.25rem;
                padding-bottom: 1.1rem;
            }
            h1, h2, h3, p, span, label {
                color: #eef2ff !important;
            }
            .top-wrap {
                border: 1px solid rgba(255, 255, 255, 0.10);
                border-radius: 18px;
                background: linear-gradient(
                    120deg,
                    rgba(255, 255, 255, 0.08),
                    rgba(255, 255, 255, 0.03)
                );
                box-shadow: 0 15px 40px rgba(0, 0, 0, 0.35);
                padding: 1.15rem 1.25rem;
                margin-bottom: 1.1rem;
            }
            .brand-line {
                font-size: 0.9rem;
                font-weight: 550;
                color: #b8c2ff !important;
                margin-bottom: 0.35rem;
            }
            .hero-title {
                text-align: center;
                font-size: 2rem;
                font-weight: 650;
                margin: 0.35rem 0 0.35rem 0;
                letter-spacing: -0.01em;
                color: #f8f9ff;
            }
            .hero-sub {
                text-align: center;
                color: #b9bfd3 !important;
                margin-bottom: 0.3rem;
                font-size: 0.95rem;
            }
            .section-label {
                font-size: 0.82rem;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                color: #98a5d8 !important;
                margin: 0.6rem 0 0.35rem 0;
            }
            .chip-row {
                display: flex;
                gap: 0.45rem;
                flex-wrap: wrap;
                margin-bottom: 0.25rem;
            }
            .chip {
                border: 1px solid rgba(150, 172, 255, 0.35);
                border-radius: 999px;
                background: rgba(80, 102, 190, 0.18);
                color: #d4dcff !important;
                padding: 0.34rem 0.68rem;
                font-size: 0.8rem;
            }
            div[data-testid="stChatInput"] {
                position: sticky;
                bottom: 0.8rem;
                z-index: 999;
                background: rgba(17, 21, 30, 0.85);
                backdrop-filter: blur(10px);
                border-radius: 16px;
                border: 1px solid rgba(185, 196, 255, 0.2);
                padding: 0.33rem 0.6rem;
                box-shadow: 0 10px 20px rgba(0, 0, 0, 0.28);
            }
            div[data-testid="stFileUploaderDropzone"] {
                border: 1.2px dashed rgba(154, 169, 235, 0.45) !important;
                border-radius: 16px !important;
                background: rgba(96, 115, 194, 0.10) !important;
                transition: all 0.2s ease;
            }
            div[data-testid="stFileUploaderDropzone"]:hover {
                border-color: rgba(177, 191, 255, 0.8) !important;
                background: rgba(117, 136, 220, 0.18) !important;
            }
            div[data-testid="stChatMessage"] {
                border-radius: 16px;
                padding: 0.45rem 0.9rem;
                margin-bottom: 0.72rem;
                border: 1px solid rgba(255, 255, 255, 0.12);
                background: rgba(255, 255, 255, 0.04);
            }
            .upload-wrap {
                border: 1px solid rgba(255, 255, 255, 0.10);
                border-radius: 16px;
                padding: 0.78rem 0.82rem 0.35rem 0.82rem;
                background: rgba(255, 255, 255, 0.03);
                margin-bottom: 1rem;
            }
            .small-note {
                color: #aab5da !important;
                font-size: 0.8rem;
                margin-top: 0.2rem;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    init_state()
    inject_styles()

    st.markdown(
        """
        <div class="top-wrap">
            <div class="hero-title">Enter Your Aadhaar Details</div>
            <div class="hero-sub">Your information is encrypted and handled in accordance with UIDAI standards.</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="upload-wrap">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">Add image(s)</div>', unsafe_allow_html=True)
    uploaded_files = st.file_uploader(
        "Upload one or more images",
        type=["png", "jpg", "jpeg", "gif", "webp"],
        accept_multiple_files=True,
        label_visibility="collapsed",
    )
    st.markdown(
        '<div class="small-note">Tip: You can also upload photos and graphics.</div>',
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

    for msg in st.session_state.messages:
        render_message(msg)

    user_text = st.chat_input("Ask anything")
    if user_text is not None:
        image_payload = []
        for file in uploaded_files or []:
            image_payload.append({"name": file.name, "bytes": file.read()})

        add_message("user", user_text, image_payload)
        render_message(st.session_state.messages[-1])

        with st.spinner("Thinking..."):
            time.sleep(0.6)
            reply = fake_assistant_reply(user_text, len(image_payload))

        add_message("assistant", reply)
        render_message(st.session_state.messages[-1])
        st.rerun()


if __name__ == "__main__":
    main()
