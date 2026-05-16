from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from datetime import datetime
import json

app = FastAPI(title="SaaS Gestão de Superpoderes", description="Framework de habilidades agenticas")

class Superpower(BaseModel):
    name: str
    description: str
    team_compatibility: float

class TeamMember(BaseModel):
    name: str
    role: str
    superpowers: List[Superpower]

db_teams = [
    {
        "name": "Alice",
        "role": "Developer",
        "superpowers": [
            {"name": "Debugging", "description": "Excellent problem solver", "team_compatibility": 0.9}
        ]
    },
    {
        "name": "Bob",
        "role": "Project Manager",
        "superpowers": [
            {"name": "Leadership", "description": "Motivates the team effectively", "team_compatibility": 0.95}
        ]
    }
]

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow()}

@app.get("/team", response_model=List[TeamMember])
async def get_team():
    return db_teams

@app.post("/team", response_model=TeamMember)
async def add_team_member(member: TeamMember):
    db_teams.append(member.dict())
    return member

@app.get("/superpowers/{member_name}", response_model=List[Superpower])
async def get_superpowers(member_name: str):
    for member in db_teams:
        if member["name"].lower() == member_name.lower():
            return member["superpowers"]
    return []

@app.get("/compatibility/{member_name}", response_model=dict)
async def get_compatibility(member_name: str):
    for member in db_teams:
        if member["name"].lower() == member_name.lower():
            average_compatibility = sum(sp["team_compatibility"] for sp in member["superpowers"]) / len(member["superpowers"])
            return {"name": member_name, "average_compatibility": average_compatibility}
    return {"error": "Member not found"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)