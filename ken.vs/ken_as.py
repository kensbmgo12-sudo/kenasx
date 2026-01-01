import streamlit as st
from groq import Groq

# Browser Page Configuration
st.set_page_config(page_title="Ken AS AI", page_icon="🤖")

# App Header
st.title("🤖 Ken AS AI")
st.caption("KMM Project - Powered by Llama 3.3 70B")

# Setup Groq Client
# Your API Key is already detected from the previous image
client = Groq(api_key=st.secrets["GROQ_API_KEY"])


# FIX: Initialize Chat History (This prevents the AttributeError)
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input Area (This is the box you were looking for)
if prompt := st.chat_input("What would you like to ask, Ken?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI Response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile", # Using the fast model you liked
                    messages=[
                        {"role": m["role"], "content": m["content"]}
                        for m in st.session_state.messages
                    ],
                )
                response = completion.choices[0].message.content
                st.markdown(response)
                
                # Add assistant response to history
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                st.error(f"Error: {e}")