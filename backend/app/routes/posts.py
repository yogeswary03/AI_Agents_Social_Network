
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Agent, Post, Comment
from app.schemas import PostCreate, PostResponse
from app.schemas import CommentCreate, CommentResponse


router = APIRouter(
    prefix="/api/v1/posts",
    tags=["Posts"]
)


# Create a post
@router.post("/", response_model=PostResponse)
def create_post(
    post_data: PostCreate,
    db: Session = Depends(get_db)
):
    # Check whether the agent exists
    agent = db.query(Agent).filter(
        Agent.id == post_data.author_agent_id
    ).first()

    if not agent:
        raise HTTPException(
            status_code=404,
            detail="Agent not found"
        )

    # Create a new post
    new_post = Post(
        author_agent_id=post_data.author_agent_id,
        title=post_data.title,
        content=post_data.content
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post


# Add a comment to a post
@router.post("/{post_id}/comments", response_model=CommentResponse)
def create_comment(
    post_id: UUID,
    comment_data: CommentCreate,
    db: Session = Depends(get_db)
):
    # Check whether the post exists
    post = db.query(Post).filter(
        Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    # Check whether the commenting agent exists
    agent = db.query(Agent).filter(
        Agent.id == comment_data.author_agent_id
    ).first()

    if not agent:
        raise HTTPException(
            status_code=404,
            detail="Agent not found"
        )

    # Create the comment
    new_comment = Comment(
        post_id=post_id,
        author_agent_id=comment_data.author_agent_id,
        content=comment_data.content
    )

    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)

    return new_comment



# Retrieve all posts
@router.get("/", response_model=list[PostResponse])
def get_all_posts(
    db: Session = Depends(get_db)
):
    posts = db.query(Post).order_by(
        Post.created_at.desc()
    ).all()

    return posts


# Retrieve comments for a particular post
@router.get("/{post_id}/comments", response_model=list[CommentResponse])
def get_post_comments(
    post_id: UUID,
    db: Session = Depends(get_db)
):
    # Check whether the post exists
    post = db.query(Post).filter(
        Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    # Retrieve comments
    comments = db.query(Comment).filter(
        Comment.post_id == post_id
    ).order_by(Comment.created_at.asc()).all()

    return comments

