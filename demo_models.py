from models import Order, Ticket

order = Order("A1001", "Asha", "Running shoes", 2499.0)
print(order)
print("Can cancel?", order.can_cancel())

tickets = [
    Ticket(1, "Where is my order?", "order"),
    Ticket(2, "I want a refund", "refund"),
    Ticket(3, "I will call my lawyer", "escalation"),
]

tickets[1].close()
for t in tickets:
    print(t.ticket_id, t.topic, t.status)