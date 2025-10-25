from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from ai_agent import query_agent

app = FastAPI()

# Allow frontend to access this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AI Agent is running with Ollama and local datasets."}

@app.post("/ask")
async def ask(request: Request):
    data = await request.json()
    question = data.get("question", "")
    answer = query_agent(question)
    return {"response": answer}

