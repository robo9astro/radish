from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager
import uvicorn

# Imports do seu sistema
from runtimes.groq_runtime.groq_runtime import LlmServerRuntime
from core.kernel import kernel as KernelClass
from core.llm.prompt_builder import PromptBuilder
from core.llm.event_maker import EventMaker
from core.tools_manager.tool_manager import ToolManager
from core.memory.short_term import ShortTermMemory
from core.debug.tracer import DebugTracer

app_data = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Setup do Kernel (exatamente como no seu script original)
    runtime = LlmServerRuntime()
    runtime.start_llm_server()
    kernel = KernelClass(
        runtime, PromptBuilder(), EventMaker(), 
        ToolManager(), ShortTermMemory(), DebugTracer()
    )
    app_data["kernel"] = kernel
    yield
    app_data.clear()

app = FastAPI(lifespan=lifespan)
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    # Renderiza o arquivo único que está em templates/index.html
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/chat")
async def chat(text: str = Form(...)):
    kernel = app_data["kernel"]
    # Formata a string como você fazia no CLI
    user_input = f"Arthur: {text}"
    response = kernel.run(user_input, "USER_INPUT", "user")
    return {"response": response}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)