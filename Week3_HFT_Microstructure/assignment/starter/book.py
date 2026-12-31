from collections import deque

class Book:
    """Price-time priority limit order book. side is "buy" or "sell"."""
    def __init__(self):
        self.bids, self.asks = {}, {}   # price -> deque of [order_id, qty]

    def best_bid(self): return max(self.bids) if self.bids else None
    def best_ask(self): return min(self.asks) if self.asks else None

    def limit(self, order_id, side, price, qty):
        """Match against the other side while prices cross, then rest any remainder.
        Return trades as a list of (resting_id, price, qty)."""
        raise NotImplementedError  # TODO

    def cancel(self, order_id):
        """Remove a resting order; delete empty price levels. Return True if found."""
        raise NotImplementedError  # TODO

if __name__ == "__main__":
    def check(name, ok): print("PASS" if ok else "FAIL", name)
    b = Book()
    b.limit(1, "sell", 101, 5); b.limit(2, "sell", 101, 5); b.limit(3, "sell", 102, 5)
    check("resting", b.best_ask() == 101 and b.best_bid() is None)
    check("time priority", b.limit(4, "buy", 101, 7) == [(1, 101, 5), (2, 101, 2)])
    check("sweep and rest", b.limit(5, "buy", 102, 10) == [(2, 101, 3), (3, 102, 5)] and b.best_bid() == 102)
    check("cancel", b.cancel(5) and b.best_bid() is None and not b.cancel(99))
