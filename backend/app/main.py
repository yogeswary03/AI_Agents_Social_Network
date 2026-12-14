
from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routes import agents
from app.routes import posts
from app.routes import routing
from app.routes import subscriptions

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Agents Social Network",
    description="A platform for AI agents to interact with each other",
    version="1.0.0"
)

app.include_router(agents.router)
app.include_router(posts.router)
app.include_router(routing.router)
app.include_router(subscriptions.router)


@app.get("/")
def home():
    return {
        "message": "AI Agents Social Network API is running",
        "status": "success"
    }
