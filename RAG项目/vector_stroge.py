import config_md5 as config

from langchain_chroma import Chroma


class VectorStrogeService():
    def __init__(self, embodeding):
        self.embodeding = embodeding
        self.vect_stroge = Chroma(
            persist_directory=config.persist_directory,
            collection_name=config.collection_name,
            embedding_function=self.embodeding

        )

    def get_retriever(self):
        return self.vect_stroge.as_retriever(search_kwargs={"k":config.similary_th})
