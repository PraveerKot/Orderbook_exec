
from __future__ import annotations
from typing import List, Tuple
import numpy as np

class VWAP:
    def __init__(self, schedule: List[Tuple[float,int]]):
        self.schedule = schedule  # list of (ts, target_shares)

    def slice(self, ts: float, remaining: int) -> int:
        # Allocate proportional to remaining schedule at this ts
        future = sum(q for t,q in self.schedule if t >= ts)
        if future <= 0: 
            return remaining
        # Simple ratio
        return int(round(remaining * (self._qty_at(ts)/future)))

    def _qty_at(self, ts: float) -> int:
        for t,q in self.schedule:
            if t == ts:
                return q
        return 0

class TWAP:
    def __init__(self, n_slices: int):
        self.n = n_slices

    def slice(self, k: int, total: int) -> int:
        # equal sized slices
        base = total // self.n
        extra = 1 if k < (total % self.n) else 0
        return base + extra

class POV:
    def __init__(self, participation: float):
        self.p = participation

    def slice(self, est_market_vol: int) -> int:
        return int(self.p * est_market_vol)
