from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

import streamlit as st
#".venv/bin/python" -m streamlit run "4.Prompts/prompt_ui.py"
load_dotenv()

st.header("LangChain OpenAI Chat Example")
user_input = st.text_input("Enter your message:")

model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7 , max_tokens=100)


if st.button("Send"):
    result = model.invoke(user_input)
    st.text(f"You entered: {user_input}")
    # st.text(f"Response: {result.content}")
    st.write(f"Response: {result.content}")

