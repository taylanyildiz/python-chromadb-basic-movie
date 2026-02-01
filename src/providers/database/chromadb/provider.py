import chromadb
from configs.database.chromadb import config

class ChromaDBProvider:
    def __init__(self):
        print("ChromaDBProvider initialized")
        print(80*"-")
        print('HOST:', config.HOST)
        print('PORT:', config.PORT)
        print(80*"-")
        self.client = chromadb.HttpClient(host=config.HOST, port=config.PORT)

    def get_client(self):
        return self.client

    def create_collection(self, collection_name):
        try:
            return self.client.create_collection(collection_name)
        except chromadb.errors.ChromaError:
            return self.client.get_collection(collection_name)

    def get_collection(self, collection_name):
        return self.client.get_collection(collection_name)

    def delete_collection(self, collection_name):
        self.client.delete_collection(collection_name)