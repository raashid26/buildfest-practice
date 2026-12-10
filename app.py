import streamlit as st
from ai_service import USE_MOCK_AI, get_ai_response

st.set_page_config(
    page_title="Practice AI Assistant",
    page_icon="🤖",
    layout="centered"
)

with st.sidebar:
    st.header("Settings")
    mode = st.selectbox(
        "Choose AI Mode:",
        ["Explain Simply", "Summarize", "Create Action Steps"]
    )
    st.divider()
    if USE_MOCK_AI:
        st.caption("Status: Mock AI Mode (from .env)")
    else:
        st.caption("Status: Live Adaption Model Mode")
    st.caption("Team: Vidurvarshan, Abhinav & Raashid")

st.title("🤖 Practice AI Assistant")
st.write("Clean frontend connected to a separate Python AI service.")

user_text = st.text_area(
    "Enter your topic or text below:",
    placeholder="Example: What is an API and why do apps use it?",
    height=140
)

if st.button("Generate Response", type="primary"):
    cleaned_text = user_text.strip()

    if not cleaned_text:
        st.warning("Please enter some text before clicking Generate.")
    elif len(cleaned_text) < 5:
        st.warning("Please write at least 5 characters so the AI has enough context.")
    else:
        try:
            with st.spinner("AI is thinking..."):
                result = get_ai_response(cleaned_text, mode)

            st.subheader("AI Output")
            st.success("Response generated successfully!")
            st.markdown(result)

        except Exception as error:
            st.error(f"Sorry, something went wrong: {error}")