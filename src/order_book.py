
from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Dict, Optional

@dataclass(order=True)
class Order:
    ts: float
    id: int
    side: str  # 'B' or 'S'
    px: float
    qty: int
    tif: str = 'GTC'  # or 'IOC'

@dataclass
class Fill:
    buy_id: int
    sell_id: int
    px: float
    qty: int
    ts: float

class OrderBook:
    def __init__(self):
        self.bids: List[Order] = []  # highest px, earliest ts first
        self.asks: List[Order] = []  # lowest px, earliest ts first
        self.last_id = 0
        self.trades: List[Fill] = []

    def _sort(self):
        self.bids.sort(key=lambda o: (-o.px, o.ts, o.id))
        self.asks.sort(key=lambda o: (o.px, o.ts, o.id))

    def _match(self):
        while self.bids and self.asks and self.bids[0].px >= self.asks[0].px:
            b = self.bids[0]; a = self.asks[0]
            qty = min(b.qty, a.qty)
            px = a.px  # price-time priority -> cross at maker price (ask)
            ts = max(b.ts, a.ts)
            self.trades.append(Fill(buy_id=b.id, sell_id=a.id, px=px, qty=qty, ts=ts))
            b.qty -= qty; a.qty -= qty
            if b.qty == 0: self.bids.pop(0)
            if a.qty == 0: self.asks.pop(0)

    def submit(self, ts: float, side: str, px: float, qty: int, tif: str='GTC') -> int:
        self.last_id += 1
        o = Order(ts=ts, id=self.last_id, side=side, px=px, qty=qty, tif=tif)
        if side == 'B':
            self.bids.append(o)
        else:
            self.asks.append(o)
        self._sort()
        self._match()
        if o.tif == 'IOC':
            # Cancel any remaining qty for IOC
            book = self.bids if side=='B' else self.asks
            book[:] = [ord for ord in book if ord.id != o.id]
        return o.id

    def cancel(self, oid: int):
        self.bids[:] = [o for o in self.bids if o.id != oid]
        self.asks[:] = [o for o in self.asks if o.id != oid]

    def top_of_book(self):
        bid = self.bids[0].px if self.bids else None
        ask = self.asks[0].px if self.asks else None
        return bid, ask
