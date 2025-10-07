import streamlit as st
from groq import Groq

# --- Page Setup ---
st.set_page_config(page_title="AI Stock Chat (Groq)", page_icon="📈")
st.title("AI Stock Chat Assistant")
st.write("Ask anything about stocks, companies, or market trends!")

# --- API Key Setup ---
GROQ_API_KEY = st.secrets.get("GROQ_API_KEY", "your_groq_api_key_here")
client = Groq(api_key=GROQ_API_KEY)

# --- Initialize Chat History ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a financial AI assistant that answers questions about stock markets, companies, and investments in a clear, helpful way."}
    ]

# --- Display Previous Chat ---
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# --- User Input ---
if prompt := st.chat_input("Ask about any stock or company..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # --- Generate AI Response using Groq ---
    with st.chat_message("assistant"):
        with st.spinner("Analyzing market data..."):
            completion = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=st.session_state.messages,
                temperature=0.7,
                max_tokens=512,
            )
            reply = completion.choices[0].message.content
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})

# --- Clear Chat ---
if st.button("🧹 Clear Chat"):
    st.session_state.messages = [
        {"role": "system", "content": "You are a financial AI assistant that answers questions about stock markets, companies, and investments."}
    ]
    st.stop()  # Stops current run and reloads the app with cleared session_state
