from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from main import agent

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def root():
    return FileResponse("index.html")

class ChatMessage(BaseModel):
    message: str

@app.post("/chat")
async def chat(msg: ChatMessage):
    result = await agent.run(msg.message)

    # IMPORTANTÍSIMO: extraer el contenido textual
    if hasattr(result, "content"):
        return {"response": result.content}
    else:
        # fallback por si acaso
        return {"response": str(result)}