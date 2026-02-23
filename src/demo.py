from datetime import datetime, timedelta
from memory_store import MemoryStore, Event
from retrieval_engine import final_relevance_score


def main():


    memory_store = MemoryStore()


    memory_store.add_event(Event(
        entity_id="Supplier_XYZ",
        event_type="quality_issue",
        description="30% broken items delivered",
        impact_value=50000,
        timestamp=datetime.now() - timedelta(days=120),
        category="historical"
    ))

    memory_store.add_event(Event(
        entity_id="Supplier_XYZ",
        event_type="payment_dispute",
        description="Disputed invoice claiming non-receipt",
        impact_value=20000,
        timestamp=datetime.now() - timedelta(days=240),
        category="historical"
    ))

    memory_store.add_event(Event(
        entity_id="Supplier_XYZ",
        event_type="minor_delay",
        description="Minor shipment delay",
        impact_value=5000,
        timestamp=datetime.now() - timedelta(days=3*365),
        category="historical"
    ))

    print("\n--- New Invoice Received ---")
    print("Supplier: Supplier_XYZ")
    print("Amount: ₹2,50,000\n")

    results = final_relevance_score(memory_store, "Supplier_XYZ")

    print("Relevant Context Retrieved:\n")

    if not results:
        print("No significant historical context found.\n")
        print("Decision: Approve for payment.\n")
        return

    for event, score in results:
        print(f"Event Type: {event.event_type}")
        print(f"Description: {event.description}")
        print(f"Relevance Score: {round(score, 3)}\n")

    highest_score = results[0][1]

    if highest_score >= 0.6:
        decision = "Flag for additional quality inspection."
    else:
        decision = "Approve for payment."

    print("Final Decision:", decision)


if __name__ == "__main__":
    main()