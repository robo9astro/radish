from tools.internet.search_on_web import search_on_web
from tools.long_term_memory.long_term import save_memory, search_memory
from tools.notes.llm_notes import add_note, remove_note

class ToolManager():
    def __init__(self):
        self.registry = {
            "search_on_web": search_on_web,
            "save_memory": save_memory,
            "search_memory": search_memory,
            "add_note": add_note,
            "remove_note": remove_note
            }
    
    def execute_tool(self, tool_name: str, tool_input: str):
        tool = self.registry.get(tool_name)
        if not tool: return f"tool error tool {tool_name} not exist"
        return tool(tool_input)

