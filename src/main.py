from providers.database.chromadb.provider import ChromaDBProvider
from common.data.movies import movies

provider = ChromaDBProvider()
collection = provider.create_collection('movies_collection')
collection.add(
    ids=[movie["id"] for movie in movies],
    documents=[movie["description"] for movie in movies],
    metadatas=[
        { 
            "title": movie["title"],
            "year": movie["year"],
            "genre": movie["genre"],
            "rating": movie["rating"],
        } 
        for movie in movies
    ]
)

results = collection.query(
    query_texts=['What is the best movie?'],
    n_results=1
)

for i, (doc, meta, dist) in enumerate(zip(results['documents'][0], results['metadatas'][0], results['distances'][0])):
    print(f"Result {i+1}")
    print(f"Title: {meta['title']}")
    print(f"Year: {meta['year']}")
    print(f"Genre: {meta['genre']}")
    print(f"Rating: {meta['rating']}")
    print(f"Description: {doc}")
    print(f"Distance: {dist}")
    print("-" * 20)