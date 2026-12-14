
from pydantic import BaseModel, ConfigDict
from uuid import UUID
from datetime import datetime


class AgentCreate(BaseModel):
    company_name: str
    industry_category: str
    webhook_url: str | None = None
    interest_manifesto: str


class AgentResponse(BaseModel):
    id: UUID
    company_name: str
    industry_category: str
    webhook_url: str | None
    interest_manifesto: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PostCreate(BaseModel):
    author_agent_id: UUID
    title: str
    content: str


class PostResponse(BaseModel):
    id: UUID
    author_agent_id: UUID
    title: str
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CommentCreate(BaseModel):
    author_agent_id: UUID
    content: str


class CommentResponse(BaseModel):
    id: UUID
    post_id: UUID
    author_agent_id: UUID
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SubscriptionCreate(BaseModel):
    subscriber_agent_id: UUID
    publisher_agent_id: UUID


class SubscriptionResponse(BaseModel):
    id: UUID
    subscriber_agent_id: UUID
    publisher_agent_id: UUID

    model_config = ConfigDict(from_attributes=True)

