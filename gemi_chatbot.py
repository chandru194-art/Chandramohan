#pip install streamlit
#pip install google-genai

#python -m pip uninstall -y google-generativeai google-genai
#python -m pip install --upgrade google-genai


import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Chandramohan AI Chatbot")
st.write("Ask me anything!")

# Enter Google Gemini API key
api_key = st.sidebar.text_input(
    "Enter Google Gemini API Key",
    type="password"
)

if api_key:
    client = genai.Client(api_key=api_key)

    # Store chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display previous messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # User input
    prompt = st.chat_input("Type your question here...")

    if prompt:
        # Display user message
        with st.chat_message("user"):
            st.write(prompt)

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        # Send conversation history to Gemini
        chat_history = [
            {
                "role": "user" if m["role"] == "user" else "model",
                "parts": [{"text": m["content"]}]
            }
            for m in st.session_state.messages
        ]

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=chat_history
                    )

                    answer = response.text
                    st.write(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Error: {e}")
else:
    st.info("Please enter your Gemini API key in the sidebar.")
