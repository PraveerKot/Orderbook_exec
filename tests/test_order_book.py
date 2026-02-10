
from src.order_book import OrderBook

def test_cross():
    ob = OrderBook()
    ob.submit(0,'S',101,100)
    ob.submit(1,'B',101,50)  # cross -> trade at 101
    assert ob.trades[-1].px == 101
    assert ob.trades[-1].qty == 50
