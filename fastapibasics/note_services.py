from embeddings import getEmbedding
from db_config import collection
import uuid

def addNote(text :str):
    embedding = getEmbedding(text)
    
    collection.add(
        ids = [str(uuid.uuid4())],
        documents=[text],
        embeddings=[embedding]
    )

def getNotes(query:str):
    queryEmbedding = getEmbedding(query)
    
    results = collection.query(
    query_embeddings=[queryEmbedding],  
    n_results=2                         
)
    return results["documents"]