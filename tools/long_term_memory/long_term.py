import os
import sqlite3
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Carregamento do modelo (fora das funções para não repetir)
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

# Use caminhos ABSOLUTOS ou constantes claras para evitar erro de diretório
DB_PATH = 'tools/long_term_memory/database/long_term_memory.db'
INDEX_PATH = 'tools/long_term_memory/database/long_term_memory.faiss'

index = None

def init_database():
    global index
    
    # Cria as pastas se não existirem
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    # SQLite Setup
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            embedding BLOB
        )
    ''')
    conn.commit()
    conn.close()

    # FAISS Setup
    if os.path.exists(INDEX_PATH) and os.path.getsize(INDEX_PATH) > 0:
        index = faiss.read_index(INDEX_PATH)
    else:
        index = faiss.IndexFlatL2(384)

def save_memory(data):
    global index 
    if index is None:
        init_database()

    # Gerar embedding
    embedding = embedding_model.encode([data]).astype('float32')

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        # 1. Salva no SQLite primeiro
        cursor.execute('INSERT INTO memory (content, embedding) VALUES (?, ?)', 
                       (data, embedding.tobytes()))
        conn.commit()
        
        # 2. Adiciona ao FAISS
        index.add(embedding)
        
        # 3. SALVA NO DISCO IMEDIATAMENTE (O pulo do gato)
        faiss.write_index(index, INDEX_PATH)

        return "Data saved to long-term memory. Continue the chat normally."
    except Exception as e:
        return f"Error saving to memory: {str(e)}"
    finally:
        conn.close()

def search_memory(query, top_k=5):
    global index 
    if index is None:
        init_database()
    
    if index.ntotal == 0:
        return "No memories found. Continue the chat normally"
    
    query_vec = embedding_model.encode([query]).astype('float32')
    distances, indices = index.search(query_vec, top_k)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    results = []
    for idx in indices[0]:
        if idx == -1: continue
        # IMPORTANTE: O SQLite autoincrement começa em 1, FAISS em 0.
        cursor.execute('SELECT content FROM memory WHERE id = ?', (int(idx + 1),))
        row = cursor.fetchone()
        if row:
            results.append(row[0])
    
    conn.close()
    return results if results else "No relevant memories found. Continue the chat normally"