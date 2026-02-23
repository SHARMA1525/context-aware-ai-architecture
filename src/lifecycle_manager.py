from datetime import datetime

def get_event_age_months(event):
    return (datetime.now() - event.timestamp).days / 30

def is_stale(event, stale_threshold_months=12):
    age_months = get_event_age_months(event)
    return age_months > stale_threshold_months

def apply_lifecycle_policy(event, base_relevance):
    if is_stale(event):
        return base_relevance*0.5
    return base_relevance