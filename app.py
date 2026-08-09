import streamlit as st
from openai import OpenAI

BASE_URL = "https://a3019ed5-f982-4741-b92e-50c538bfba53.lovableproject.com/api/public/v1"
MODELS = ["Hwiiiiiiii/gemby.v1", "Hwiiiiiiii/gemby-plant"]

st.set_page_config(page_title="Gemby Chat", page_icon="?")
st.title("Gemby Chat")

with st.sidebar:
    st.header("Settings")
    base_url = st.text_input("Base URL", BASE_URL)
    api_key = st.text_input("API key (gmb_...)", type="password")
    model = st.selectbox("Model", MODELS)
    temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1)
    system_prompt = st.text_area("System prompt", "You are a helpful assistant.")
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask gemby something...")

if prompt:
    if not api_key:
        st.error("Add your API key in the sidebar first.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    client = OpenAI(base_url=base_url, api_key=api_key)
    payload = [{"role": "system", "content": system_prompt}] + st.session_state.messages

    with st.chat_message("assistant"):
        placeholder = st.empty()
        answer = ""
        try:
            stream = client.chat.completions.create(
                model=model,
                messages=payload,
                temperature=temperature,
                stream=True,
            )
            for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                answer += delta
                placeholder.markdown(answer)
        except Exception as e:
            placeholder.error(f"Request failed: {e}")
            st.stop()

    st.session_state.messages.append({"role": "assistant", "content": answer})
