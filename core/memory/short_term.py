from collections import deque

class ShortTermMemory:
    def __init__(self, max_size=10):
        self.memory = deque(maxlen=max_size)
        self.memory_summary = ""
    
    def _update_summary(self):
        temp_list =  list(self.memory)
        to_sumamarize = temp_list[:10] #salva as 10 mais antigas na variável

        remaining = temp_list[10:]
        self.memory.clear()
        self.memory.extend(remaining)

        new_entries = []
        for ev in to_sumamarize:
            line = f"- {ev['origin']}: {ev['content'][:40]}..."
            new_entries.append(line)
        
        self.memory_summary += "\n" + "\n".join(new_entries)

    def add(self, event):
        if len(self.memory) == self.memory.maxlen:
            self._update_summary()

        self.memory.append(event)

    def get(self):
        full_content = []

        if self.memory_summary:
            full_content.append({"origin":"history", "content": f"SUMMARIZED_CONTEXT: {self.memory_summary}"})
        
        full_content.extend(list(self.memory))
        return full_content

    def clear(self):
        self.memory.clear()