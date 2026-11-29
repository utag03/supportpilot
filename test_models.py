from models import Order, Ticket

def test_ticket_starts_open():
    ticket = Ticket(ticket_id = 1, customer_message = "where is my order?", topic = "order")

    assert ticket.status =="open"

def test_close_changes_status():
    ticket = Ticket(1,"refund please","refund")
    ticket.close()
    assert ticket.status=="closed"
def test_only_processing_orders_can_be_cancelled():
    assert Order("A1", "Asha", "Shoes", 999.0).can_cancel() is True
    assert Order("A2", "Ravi", "Bag", 500.0, status="shipped").can_cancel() is False