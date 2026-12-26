"""Max Profit Finder: divide and conquer vs linear scan."""
import csv, random, sys, time

def divide_conquer(p, lo=0, hi=None):
    """Return (profit, buy_day, sell_day). O(n log n)."""
    if hi is None:
        hi = len(p) - 1
    if lo >= hi:
        return (0, lo, lo)
    mid = (lo + hi) // 2
    buy = min(range(lo, mid+1), key=p.__getitem__)
    sell = max(range(mid+1, hi+1), key=p.__getitem__)
    return max(divide_conquer(p, lo, mid), divide_conquer(p, mid+1, hi),
               (p[sell]-p[buy], buy, sell), key=lambda t: t[0])

def linear(p):
    best, low = (0, 0, 0), 0
    for i, x in enumerate(p):
        if x < p[low]:
            low = i
        if x - p[low] > best[0]:
            best = (x - p[low], low, i)
    return best

if __name__ == "__main__":
    if len(sys.argv) > 1:  # CSV with a "price" column
        prices = [float(r["price"]) for r in csv.DictReader(open(sys.argv[1]))]
    else:
        random.seed(1)
        prices = [random.randint(50, 500) for _ in range(100_000)]
    for name, f in (("Divide & conquer", divide_conquer), ("Linear scan", linear)):
        t = time.perf_counter()
        profit, b, s = f(prices)
        print(f"{name}: profit={profit}, buy day {b}, sell day {s}, {time.perf_counter()-t:.4f}s")
