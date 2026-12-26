"""Pathfinding in games: UCS vs A* (Manhattan heuristic)."""
import heapq

MAP = """
..........#.......
..####....#...#...
..........#...#...
.S....#...#...#.G.
......#...#...#...
......#.......#.##
..#####.......#.##
..............#...
""".split()

def search(grid, use_h):
    find = lambda c: next((r, row.index(c)) for r, row in enumerate(grid) if c in row)
    start, goal = find("S"), find("G")
    h = lambda p: abs(p[0]-goal[0]) + abs(p[1]-goal[1]) if use_h else 0
    frontier = [(h(start), h(start), 0, start)]
    cost, parent, closed = {start: 0}, {start: None}, set()
    while frontier:
        _, _, g, node = heapq.heappop(frontier)
        if node in closed:
            continue
        closed.add(node)
        if node == goal:
            path = []
            while node:
                path.append(node)
                node = parent[node]
            return path[::-1], closed
        r, c = node
        for n in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
            if (0 <= n[0] < len(grid) and 0 <= n[1] < len(grid[0])
                    and grid[n[0]][n[1]] != "#" and g+1 < cost.get(n, 10**9)):
                cost[n], parent[n] = g+1, node
                heapq.heappush(frontier, (g+1+h(n), h(n), g+1, n))
    return [], closed

def show(grid, path, closed):
    for r, row in enumerate(grid):
        print(" ".join(ch if ch in "SG#" else "*" if (r, c) in path
                       else "+" if (r, c) in closed else "." for c, ch in enumerate(row)))

if __name__ == "__main__":
    for name, use_h in (("UCS (blind)", False), ("A* Manhattan", True)):
        path, closed = search(MAP, use_h)
        print(f"\n{name}: expanded={len(closed)}, steps={len(path)-1}")
        show(MAP, path, closed)
    print("\n* path   + expanded   # wall")
