NOTES_PATH = "LLM_notes.txt"

def add_note(new_note: str):
    # 'a' abre em modo append (adiciona ao final) sem apagar o que existe
    with open(NOTES_PATH, "a", encoding="utf-8") as f:
        f.write(new_note.strip() + "\n")
    
    return f"Note added successfully."

def remove_note(target: str):
    # Lê todas as linhas
    with open(NOTES_PATH, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    # Reescreve o arquivo filtrando a linha
    with open(NOTES_PATH, "w", encoding="utf-8") as f:
        for line in lines:
            # Se a linha (sem espaços/quebras) for diferente do alvo, grava
            if line.strip() != target.strip():
                f.write(line)
                
    return f"Note removed successfully."
