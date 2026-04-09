from fastapi import FastAPI
from pydantic import BaseModel
from research_crew.crew import ResearchCrew

app = FastAPI(description="Used to run CrewAI")

class QueryRequest(BaseModel):
    query: str

@app.post("/search")
def search_companies(request: QueryRequest):
    dic_request = request.model_dump()
    result = ResearchCrew().crew().kickoff(inputs=dic_request)
    return {"report": result.raw}
