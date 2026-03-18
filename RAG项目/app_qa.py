import time

import streamlit as st
from rag import RagService

import config_md5 as config
st.title("知识库rag")

st.divider()  #分隔符

prompt=st.chat_input()

if "message" not in st.session_state:
    st.session_state["message"]=[{"role":"assistant","content":"有什么能帮助您"}]

if "rag" not in st.session_state:
    st.session_state["rag"]=RagService()

for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])


if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role":"user","content":prompt})
    with st.spinner("AI思考中"):
        res_stream=st.session_state["rag"].chain.stream({"input":prompt},config.session_config)
        res=st.chat_message("assistant").write_stream(res_stream)
        st.session_state["message"].append({"role":"assistant","content":res})