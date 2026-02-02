from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import datetime

app = FastAPI(title="ODDO Nexus API - Challenge Edition")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Definice modelů s přísnou validací
class Task(BaseModel):
    # min_length=1 zajistí, že pole nesmí být prázdné
    title: str = Field(..., min_length=1, max_length=100)
    description: str = Field(..., min_length=1)

class Incident(BaseModel):
    title: str = Field(..., min_length=1)
    severity: str = Field(..., pattern="^(Critical|Warning|Info)$")

data_store = {
    "incidents": [{"title": "Systém ODDO aktivován", "severity": "Info", "timestamp": "START"}],
    "tasks": []
}

@app.get("/api/status")
async def status():
    return {"status": "online", "validation": "active"}

@app.get("/api/incidents")
async def get_incidents():
    return data_store["incidents"]

@app.post("/api/incidents")
async def create_incident(inc: Incident):
    new_inc = {
        "title": inc.title, 
        "severity": inc.severity, 
        "timestamp": datetime.datetime.now().strftime("%H:%M:%S")
    }
    data_store["incidents"].insert(0, new_inc)
    return new_inc

@app.get("/api/tasks")
async def get_tasks():
    return data_store["tasks"]

@app.post("/api/tasks")
async def create_task(task: Task):
    # Dvojitá kontrola na prázdné znaky (whitespace)
    if not task.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")
        
    new_task = {"title": task.title, "description": task.description, "status": "In Progress"}
    data_store["tasks"].insert(0, new_task)
    return new_task