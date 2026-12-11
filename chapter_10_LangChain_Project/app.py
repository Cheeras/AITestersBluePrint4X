"""
LangChain API Server - running on localhost
Uses LangChain v1.3+ with modern API patterns.
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama
from langchain_community.llms.fake import FakeListLLM
import uvicorn

app = FastAPI(title="LangChain Server")

class PromptRequest(BaseModel):
    text: str

class ChainResponse(BaseModel):
    input: str
    output: str

# --- LangChain Setup ---
# Option A: Use a real local LLM via Ollama (uncomment if Ollama is running)
# llm = ChatOllama(model="llama3", temperature=0.7)

# Option B: Use fake LLM for testing (default)
llm = FakeListLLM(responses=[
    "LangChain v1.3+ uses langchain_core for composable LLM applications!"
])

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}")
])

chain = prompt | llm | StrOutputParser()

@app.get("/")
async def root():
    return {
        "message": "LangChain server is running!",
        "version": "1.3.18",
        "docs": "/docs",
        "endpoints": {
            "GET /": "This info",
            "GET /health": "Health check",
            "POST /chain/run": "Run LangChain with a prompt",
            "POST /chain/ollama": "Run with Ollama (if available)"
        }
    }

@app.get("/health")
async def health():
    return {"status": "ok", "version": "1.3.18"}

@app.post("/chain/run", response_model=ChainResponse)
async def run_chain(req: PromptRequest):
    try:
        result = chain.invoke({"input": req.text})
        return ChainResponse(input=req.text, output=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chain/ollama", response_model=ChainResponse)
async def run_ollama(req: PromptRequest):
    """Run with Ollama local LLM if available."""
    try:
        ollama_llm = ChatOllama(model="llama3", temperature=0.7)
        ollama_chain = prompt | ollama_llm | StrOutputParser()
        result = ollama_chain.invoke({"input": req.text})
        return ChainResponse(input=req.text, output=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ollama error: {str(e)}")

if __name__ == "__main__":
    print("🚀 LangChain server starting on http://localhost:8000")
    print("📚 API docs at http://localhost:8000/docs")
    print("📝 POST /chain/run with {\"text\": \"your prompt\"}")
    uvicorn.run(app, host="0.0.0.0", port=8000)