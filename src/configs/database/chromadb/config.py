import os
from dotenv import load_dotenv

load_dotenv()

HOST=os.getenv("CHROMADB_HOST")
PORT=os.getenv("CHROMADB_PORT")