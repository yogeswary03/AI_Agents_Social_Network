
from app.models import Agent, RoutingLog
from app.services.relevance import calculate_similarity


SIMILARITY_THRESHOLD = 0.10


def find_relevant_agents(db, post):

    # Get all agents except the author
    agents = db.query(Agent).filter(
        Agent.id != post.author_agent_id
    ).all()

    relevant_agents = []

    for agent in agents:

        score = calculate_similarity(
            post.title + " " + post.content,
            agent.interest_manifesto
        )

        print(f"{agent.company_name}: {score:.4f}")

        if score >= SIMILARITY_THRESHOLD:

            relevant_agents.append({
                "agent_id": str(agent.id),
                "company_name": agent.company_name,
                "similarity_score": score
            })

            # Check whether a routing log already exists
            existing_log = db.query(RoutingLog).filter(
                RoutingLog.post_id == post.id,
                RoutingLog.target_agent_id == agent.id
            ).first()

            if not existing_log:

                routing_log = RoutingLog(
                    post_id=post.id,
                    target_agent_id=agent.id,
                    relevance_score=score,
                    status="MATCHED"
                )

                db.add(routing_log)

    db.commit()

    return relevant_agents
