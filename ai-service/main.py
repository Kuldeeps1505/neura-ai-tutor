from fastapi import FastAPI
from pydantic import BaseModel
from agents.orchestrator_agent import OrchestratorAgent

app = FastAPI()

orchestrator = OrchestratorAgent()

class TeachRequest(BaseModel):
    topic: str

class EvaluateRequest(BaseModel):
    answer: str

@app.post("/orchestrate")
def orchestrate_start():
    return orchestrator.start_session()

@app.post("/teach")
def teach(request: TeachRequest):
    return orchestrator.teach_concept(request.topic)

@app.post("/evaluate")
def evaluate(request: EvaluateRequest):
    return orchestrator.evaluate_answer(request.answer)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)