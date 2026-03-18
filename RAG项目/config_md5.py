md5_path = "./md5_data.txt"
collection_name = "rag"
persist_directory = "./chroma_db"

chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "\n", "。", "！", "？", ".", "!", "?", " ", ""]

max_split_number = 1000

similary_th = 2

embodeding_model_name = "text-embedding-v4"

chat_model_name = "qwen3-max"

session_config = {
        "configurable": {
            "session_id": "user_001"
        }
    }