import os

import streamlit as st

from app_model.ai import AI_PROVIDER,AI_model
from app_model.db import Database
from app_model.records import Records
from app_model.session import Login_information
ai1= AI_model()
db01= Database()
r8= Records()
user02= Login_information()
#we use these objects to be able to access the classes in the app model folder


st.set_page_config(page_title="Ask AI",layout="wide")
user02.require_login()

def find_api_key():
    """Look in an environment variable first,then in .streamlit/secrets.toml."""
    key = os.environ.get("AI_API_KEY")
    if key:
        return key
    try:
        return st.secrets["AI_API_KEY"]
    except Exception:
        return None
# this function looks for the api_key in the terminal or in the secrets.toml file.


st.title("Ask AI about your data")
st.caption(f"Provider: {AI_PROVIDER}")

api_key = find_api_key()
if not api_key:
    st.info(
        "This page needs an API key.\n\n"
        "1. Get a free key at console.groq.com(or use an OpenAI key.\n)"
        "2. Copy 'streamlit/secrets.toml.example' to 'streamlit/secrets.toml'.\n"
        "3. Paste your key in it,then restart the app."
    )
    st.stop()
#this will display information on the page if the api key is not found.

conn = db01.connect_database()
df = r8.get_all_records(conn)
conn.close()
if df.empty:
    st.info("The database is empty.Run 'python load_data.py' first")
    st.stop()

if "chat" not in st.session_state:
    st.session_state["chat"] = []
#this adds the chat to st.session state so that after every rerun the chat can still be remembered.

for message in st.session_state["chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask a question about the data")
if question:
    with st.chat_message("user"):
        st.write(question)
    with st.spinner("Thinking..."):
        answer = ai1.ask_ai(question,df,api_key,st.session_state["chat"])
    with st.chat_message("assistant"):
        st.write(answer)
    st.session_state["chat"] += [
        {"role": "user","content":question},
        {"role":"assistant","content": answer}
    ]

if st.session_state["chat"] and st.button("Clear chat"):
    st.session_state["chat"] =[]
    st.rerun()

