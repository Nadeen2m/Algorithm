"""Smart Spell Checker: edit distance (DP) vs naive recursion."""
import sys, time

WORDS = """algorithm analysis array binary graph heap search sort dynamic programming
project student computer science function variable language python network data
structure recursion greedy solution problem table queue stack tree""".split()

def edit_distance(a, b):
    """O(len(a)*len(b)) time, O(len(b)) space."""
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1,              # delete
                           cur[j-1] + 1,             # insert
                           prev[j-1] + (x != y)))    # replace
        prev = cur
    return prev[-1]

def naive(a, b):
    """Exponential: repeats the same subproblems."""
    if not a or not b:
        return len(a) + len(b)
    return min(naive(a[1:], b) + 1, naive(a, b[1:]) + 1,
               naive(a[1:], b[1:]) + (a[0] != b[0]))

def suggest(word, words=WORDS, k=3):
    return sorted((edit_distance(word.lower(), w), w) for w in words)[:k]

if __name__ == "__main__":
    # optional argument: a word list file, one word per line
    words = open(sys.argv[1], encoding="utf-8").read().lower().split() if len(sys.argv) > 1 else WORDS
    w = input("Word: ").strip()
    for d, s in suggest(w, words):
        print(f"  {s} (distance {d})")
    for name, f in (("DP", edit_distance), ("Naive", naive)):
        t = time.perf_counter()
        f("algoritm", "logarithm")
        print(f"{name}: {time.perf_counter()-t:.5f}s")
