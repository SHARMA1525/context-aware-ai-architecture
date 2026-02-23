from datetime import datetime
class Event:
    def __init__(self, entity_id, event_type, description, impact_value, timestamp, category):
        self.entity_id = entity_id
        self.event_type = event_type
        self.description = description
        self.impact_value = impact_value
        self.timestamp = timestamp
        self.category = category

class MemoryStore:
    def __init__(self):
        self.events = []

    def add_event(self, event):
        self.events.append(event)

    def get_events_by_entity(self, entity_id):
        return [event for event in self.events if event.entity_id == entity_id]
