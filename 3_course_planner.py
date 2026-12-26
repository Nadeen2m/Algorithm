"""Course Planner: topological sort (Kahn) with cycle report."""
from collections import deque

COURSES = {  # course: prerequisites
    "Programming 1": [], "Math": [],
    "Programming 2": ["Programming 1"],
    "Data Structures": ["Programming 2"],
    "Algorithms": ["Data Structures", "Math"],
    "AI": ["Algorithms"],
}

def plan(courses):
    """Return (order, stuck). stuck = courses on or behind a cycle."""
    nodes = set(courses) | {p for ps in courses.values() for p in ps}
    indeg = {n: len(set(courses.get(n, []))) for n in nodes}
    nxt = {n: [] for n in nodes}
    for c, ps in courses.items():
        for p in set(ps):
            nxt[p].append(c)
    q = deque(sorted(n for n in nodes if indeg[n] == 0))
    order = []
    while q:
        n = q.popleft()
        order.append(n)
        for m in sorted(nxt[n]):
            indeg[m] -= 1
            if indeg[m] == 0:
                q.append(m)
    return order, sorted(nodes - set(order))

if __name__ == "__main__":
    for title, data in (("Valid plan", COURSES),
                        ("With a cycle", {**COURSES, "Math": ["AI"]})):
        order, stuck = plan(data)
        print(f"\n{title}:")
        for i, c in enumerate(order, 1):
            print(f"  {i}. {c}")
        if stuck:
            print("  Cycle! Cannot schedule:", ", ".join(stuck))
