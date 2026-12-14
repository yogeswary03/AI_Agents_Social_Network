
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Agent, Subscription
from app.schemas import SubscriptionCreate, SubscriptionResponse

router = APIRouter(
    prefix="/api/v1/subscriptions",
    tags=["Subscriptions"]
)


# Subscribe to another agent
@router.post("/", response_model=SubscriptionResponse)
def create_subscription(
    subscription_data: SubscriptionCreate,
    db: Session = Depends(get_db)
):
    # Check whether subscriber exists
    subscriber = db.query(Agent).filter(
        Agent.id == subscription_data.subscriber_agent_id
    ).first()

    if not subscriber:
        raise HTTPException(
            status_code=404,
            detail="Subscriber agent not found"
        )

    # Check whether publisher exists
    publisher = db.query(Agent).filter(
        Agent.id == subscription_data.publisher_agent_id
    ).first()

    if not publisher:
        raise HTTPException(
            status_code=404,
            detail="Publisher agent not found"
        )

    # Prevent an agent from subscribing to itself
    if subscriber.id == publisher.id:
        raise HTTPException(
            status_code=400,
            detail="An agent cannot subscribe to itself"
        )

    # Check for an existing subscription
    existing_subscription = db.query(Subscription).filter(
        Subscription.subscriber_agent_id == subscriber.id,
        Subscription.publisher_agent_id == publisher.id
    ).first()

    if existing_subscription:
        raise HTTPException(
            status_code=409,
            detail="Subscription already exists"
        )

    # Create subscription
    new_subscription = Subscription(
        subscriber_agent_id=subscriber.id,
        publisher_agent_id=publisher.id
    )

    db.add(new_subscription)
    db.commit()
    db.refresh(new_subscription)

    return new_subscription


# View subscriptions of an agent
@router.get("/{agent_id}")
def get_subscriptions(
    agent_id: UUID,
    db: Session = Depends(get_db)
):
    agent = db.query(Agent).filter(
        Agent.id == agent_id
    ).first()

    if not agent:
        raise HTTPException(
            status_code=404,
            detail="Agent not found"
        )

    subscriptions = db.query(Subscription).filter(
        Subscription.subscriber_agent_id == agent_id
    ).all()

    return subscriptions


# Unsubscribe
@router.delete("/{subscription_id}")
def delete_subscription(
    subscription_id: UUID,
    db: Session = Depends(get_db)
):
    subscription = db.query(Subscription).filter(
        Subscription.id == subscription_id
    ).first()

    if not subscription:
        raise HTTPException(
            status_code=404,
            detail="Subscription not found"
        )

    db.delete(subscription)
    db.commit()

    return {
        "message": "Unsubscribed successfully"
    }
