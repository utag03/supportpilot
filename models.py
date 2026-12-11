# Order creation, cancellation, ticket creation and closing
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Order:
    order_id:str
    customer_name:str
    item:str
    amount:float
    status:str="processing"
    def can_cancel(self):
        return self.status=="processing"
@dataclass
class Ticket:
    ticket_id: int
    customer_message: str
    topic: str
    status: str = "open"
    created_at: datetime = field(default_factory=datetime.now)

    def close(self):
        self.status = "closed"
