from runtimes.groq_runtime.groq_runtime import LlmServerRuntime
# from runtimes.llama_runtime.llama_runtime import LlmServerRuntime

from core.kernel import kernel as KernelClass
from core.debug import tracer
from core.llm.prompt_builder import PromptBuilder
from core.llm.event_maker import EventMaker
from core.tools_manager.tool_manager import ToolManager
from core.memory.short_term import ShortTermMemory
from core.debug.tracer import DebugTracer

import time


# =========================
# Inicialização do Runtime
# =========================

runtime = LlmServerRuntime()

print("starting server")
runtime.start_llm_server()
print("server ready")


# =========================
# Construção do Kernel
# =========================

prompt_builder = PromptBuilder()
event_maker = EventMaker()
tool_manager = ToolManager()
memory = ShortTermMemory()
debug = DebugTracer()

kernel = KernelClass(
    runtime,
    prompt_builder,
    event_maker,
    tool_manager,
    memory,
    debug
)


# =========================
# Loop CLI
# =========================

if __name__ == "__main__":
    while True:
        user_input = input("> ")

        user_input =  "Arthur:" + user_input

        response = kernel.run(user_input, "USER_INPUT", "user")

        print(response)