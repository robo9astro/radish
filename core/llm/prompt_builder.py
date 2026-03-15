import yaml

CONFIG = None
CONFIG_PATH = "config.yaml"

with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    CONFIG = yaml.safe_load(f)
with open("LLM_notes.txt", "r", encoding="utf-8") as f:
    NOTES = f.read()

class PromptBuilder():
    def __init__(self):
        self.header = CONFIG["agent"]["header"]
        self.notes = NOTES
    
    def build_prompt(self, memory):
        lines = []
        
        lines.append("System prompt")
        lines.append(str(self.header))

        lines.append("LLM's Notes")
        lines.append(str(self.notes))

        if memory.get():
            lines.append("Conversation history")
            for e in memory.get():
                lines.append(str(e))
        
        return "\n".join(lines)
    
    def build_prompt_for_summarization(querry=str):
        lines = []

        lines.append(querry)
        lines.append("summarize the information of this text")

        return "\n".join(lines)
