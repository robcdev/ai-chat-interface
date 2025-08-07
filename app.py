from langchain_openai import ChatOpenAI
import streamlit as st
import os

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
LOCAL_MODEL_NAME = os.getenv("LOCAL_MODEL_NAME")
REMOTE_MODEL_NAME = os.getenv("REMOTE_MODEL_NAME")
LOCAL_BASE_URL = os.getenv("LOCAL_BASE_URL")
REMOTE_BASE_URL = os.getenv("REMOTE_BASE_URL")

##########


local_llm = ChatOpenAI(
    model=LOCAL_MODEL_NAME,
    api_key = OPENROUTER_API_KEY,
    base_url = LOCAL_BASE_URL
)

cloud_llm = ChatOpenAI(
    model=REMOTE_MODEL_NAME,
    api_key = OPENROUTER_API_KEY,
    base_url = REMOTE_BASE_URL
)

##########

st.title("Talk to me...")

think_harder = st.checkbox("Think harder..",
            value=False)

st.session_state.setdefault("messages", [])

for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])
    

    
prompt = st.chat_input("Type your message...")

if prompt:    
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    context = ""   
    for message in st.session_state["messages"]:
        context += message["role"] + ": " + message["content"] 
    
    if think_harder: 
        llm = cloud_llm
    else:
        llm = local_llm
        
    response = llm.invoke(
            context
            )
            
    st.session_state["messages"].append({"role": "assistant", "content": response.content})

    with st.chat_message("assistant"):
        st.write(response.content)


