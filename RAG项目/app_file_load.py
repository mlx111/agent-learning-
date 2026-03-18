import time

import streamlit as st

from knowledge_base import KnowledgeBaseService

"""
当WEB页面发生变化，代码重新执行
"""
st.title("知识库文件上传")

up_file = st.file_uploader(
    "请上传txt文件",
    type=["txt"],
    accept_multiple_files=False
)

if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

if up_file is not None:
    file_name = up_file.name
    file_type = up_file.type
    file_size = up_file.size / 1024
    st.subheader(f"文件名{file_name}")
    st.write(f"格式{file_type}", f"大小{file_size:.2f}KB")

    text = up_file.getvalue().decode("utf-8")
    with st.spinner("....载入知识库中"):
        time.sleep(1)
        res = st.session_state["service"].upload_by_str(text, file_name)
        st.write(res)
