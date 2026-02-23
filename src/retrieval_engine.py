from relevance_engine import relevance_score
from lifecycle_manager import apply_lifecycle_policy
def final_relevance_score(memory_store,entity_id,threshold=0.5,top_k=3):
    events = memory_store.get_events_by_entity(entity_id)
    scored_events = []
    for event in events:
        base_score = relevance_score(event)
        final_score = apply_lifecycle_policy(event, base_score)
        if final_score >= threshold:
            scored_events.append((event, final_score))
    scored_events.sort(key=lambda x: x[1], reverse=True)
    return scored_events[:top_k]