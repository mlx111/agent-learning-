import time

import streamlit as st
from agent.reActAgent import ReactAgent

import config_md5 as
st.title("知识库rag")

st.divider()  #分隔符

prompt=st.chat_input()

if "message" not in st.session_state:
    st.session_state["message"]=[{"role":"assistant","content":"有什么能帮助您"}]

if "agent" not in st.session_state:
    st.session_state["agent"]=ReactAgent()

for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])


if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role":"user","content":prompt})

    response_message=[]

    with st.spinner("AI思考中"):
        res_stream=st.session_state["agent"].execute_stream(prompt)


        def capture(generator,cache_list):
            for chunk in generator:
                cache_list.append(chunk)
                for char in chunk:
                    time.sleep(0.01)
                    yield  char


        res = st.chat_message("assistant").write_stream(capture(res_stream,response_message))
        st.session_state["message"].append({"role":"assistant","content":response_message[-1]})
        st.rerun()