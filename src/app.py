import streamlit as st
from agent import agent

st.title("AI Learning Assistant")

user_input = st.text_input("Ask a question:") # Get user input from a text box

if user_input:

    with st.spinner("Thinking..."):   # Show a spinner while the agent is processing the input

        response = agent(user_input)

    st.subheader("Response")
    #st.write(response)
    st.write(response.message["content"][0]["text"])