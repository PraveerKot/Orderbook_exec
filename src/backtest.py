
import numpy as np
from .order_book import OrderBook

def synthetic_path(n=200, s0=100, vol=0.5):
    s = s0
    out = []
    for t in range(n):
        s *= (1 + np.random.normal(0, vol/100))
        out.append((t, s))
    return out

def naive_twap_buy(qty=1000, slices=10):
    ob = OrderBook()
    # Seed book
    for p in range(99, 104):
        ob.submit(0,'S', p, 1000)
        ob.submit(0,'B', p-1, 1000)
    price_path = synthetic_path(n=slices, s0=101)
    remaining = qty
    slippage = []
    for k,(ts,px) in enumerate(price_path):
        # refresh top-of-book around price
        ob.submit(ts,'S', round(px+0.1,2), 500)
        ob.submit(ts,'B', round(px-0.1,2), 500)
        slice_qty = qty // slices + (1 if k < qty % slices else 0)
        # Cross the spread with IOC buy
        ob.submit(ts,'B', 1e9, slice_qty, tif='IOC')
        # record fill prices
        if ob.trades:
            last = ob.trades[-1]
            slippage.append(last.px - px)
        remaining -= slice_qty
    avg_slip = float(np.mean(slippage)) if slippage else 0.0
    print(f"Average slippage vs mid: {avg_slip:.4f} over {len(slippage)} slices")


if __name__ == "__main__":
    naive_twap_buy()
