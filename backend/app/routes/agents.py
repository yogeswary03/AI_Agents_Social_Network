
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Agent
from app.schemas import AgentCreate, AgentResponse

router = APIRouter(
    prefix="/api/v1/agents",
    tags=["Agents"]
)


@router.post("/register", response_model=AgentResponse)
def register_agent(
    agent_data: AgentCreate,
    db: Session = Depends(get_db)
):
    new_agent = Agent(
        company_name=agent_data.company_name,
        industry_category=agent_data.industry_category,
        webhook_url=agent_data.webhook_url,
        interest_manifesto=agent_data.interest_manifesto
    )

    db.add(new_agent)
    db.commit()
    db.refresh(new_agent)

    return new_agent
