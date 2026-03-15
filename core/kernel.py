from core.llm.json_validator import validate_json
import json

class kernel():
    def __init__(self, runtime, prompt_builder, event_maker, tool_manager, memory, debug):
        self.runtime = runtime
        self.prompt_builder = prompt_builder
        self.tool_manager = tool_manager
        self.memory = memory
        self.debug = debug
        self.event_maker = event_maker
    
    def make_event_and_store(self, input, event_type, origin):
        new_event = self.event_maker.make_event(event_type, input, origin)
        self.memory.add(new_event)
        self.debug.log("MEMORY_ADD", new_event)
    
    def run(self, input, event_type, origin):

        MAX_LOOPS = 3

        self.make_event_and_store(input, event_type, origin)

        for heartbeat in range(MAX_LOOPS):

            if heartbeat == MAX_LOOPS - 1:
                self.make_event_and_store("There is just 1 more loop remaining before reaching the interaction limit. YOU MUST USE FINAL_ANSWER NOW", "INTERACTION_LIMIT_ALERT", "system")
            
            #---Call LLM---#
            prompt = self.prompt_builder.build_prompt(self.memory)
            raw = self.runtime.generate(prompt, "runtimes/llama_runtime/grammar.gbnf")
            self.debug.log("RAW_OUTPUT", raw)
            
            #---Validate JSON---#:
            valid_json, data = validate_json(raw)
            
            if valid_json:

                tool = data.get("tool")
                content = data.get("content")

                #---Final answer---
                if tool == "final_answer":
                    self.make_event_and_store(content, "FINAL_ANSWER", "llm")
                    return content 

                if tool not in self.tool_manager.registry:
                    self.make_event_and_store(f"Tool '{tool}' does not exist", "TOOL_ERROR",  "system")

                else: #-----------------------------------------------------------------------------------------organizar a bagunça de eventos feita aqui
                    result = self.tool_manager.execute_tool(tool, content)
                    
                    # Criamos um bloco de contexto claro
                    contexto_para_ia = (
                        f"CONTEXTO DA FERRAMENTA '{tool}':\n"
                        f"Resultado: {result}\n"
                        f"Pergunta Original: {input}"
                    )
                    
                    # Salvamos como um único evento de sistema
                    self.make_event_and_store(contexto_para_ia, "TOOL_RESULT", "system")
            
            else:
                self.make_event_and_store("Invalid json ", "JSON_ERROR", "system")
        
        return "interaction limit reached"

                    

            
