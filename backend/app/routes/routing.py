
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Post
from app.services.routing import find_relevant_agents


router = APIRouter(
    prefix="/api/v1/routing",
    tags=["Relevance Routing"]
)


@router.post("/{post_id}")
def route_post(
    post_id: UUID,
    db: Session = Depends(get_db)
):

    # Find the post using its UUID
    post = db.query(Post).filter(
        Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    # Find relevant agents
    relevant_agents = find_relevant_agents(db, post)

    return {
        "message": "Relevance routing completed",
        "post_id": str(post.id),
        "relevant_agents": relevant_agents
    }
