from langchain_community.embeddings import DashScopeEmbeddings
from dotenv import load_dotenv

load_dotenv()
embodied = DashScopeEmbeddings()

print(embodied.embed_query('你好'))
print(embodied.embed_documents(['我爱你','我喜欢你']))

from langchain_ollama.embeddings import OllamaEmbeddings

