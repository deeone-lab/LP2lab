# Greedy Algorithm - Dijkstra's Shortest Path
# SPPU Python Practical

import sys

def dijkstra(graph, vertices, src):
    dist = [sys.maxsize] * vertices
    dist[src] = 0
    visited = [False] * vertices

    print("\nStep | Visited | Distances from source")
    print("-----|---------|" + "-" * 30)

    for step in range(vertices):
        # Greedy: pick unvisited vertex with minimum distance
        min_dist = sys.maxsize
        u = -1
        for i in range(vertices):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                u = i

        if u == -1:
            break

        visited[u] = True

        # Update distances of adjacent vertices
        for v in range(vertices):
            if graph[u][v] != 0 and not visited[v]:
                if dist[u] + graph[u][v] < dist[v]:
                    dist[v] = dist[u] + graph[u][v]

        dist_display = "  ".join(
            str(d) if d != sys.maxsize else "INF" for d in dist
        )
        print(f"  {step+1}  |    {u}    | {dist_display}")

    return dist


# -------- Input --------
v = int(input("Enter number of vertices: "))

print(f"Enter adjacency matrix ({v}x{v}), use 0 if no edge:")
graph = []
for i in range(v):
    row = list(map(int, input(f"  Row {i}: ").split()))
    graph.append(row)

src = int(input("Enter source vertex: "))

# -------- Run Dijkstra --------
print("\n=============================")
print("  DIJKSTRA'S ALGORITHM - GREEDY")
print("=============================")

distances = dijkstra(graph, v, src)

print("\n--- Shortest Distances from Source vertex", src, "---")
for i in range(v):
    d = distances[i]
    print(f"  {src} --> {i}  :  {'INF' if d == sys.maxsize else d}")



#=======
OUTPUT:
Enter number of vertices: 5
Enter adjacency matrix (5x5), use 0 if no edge:
  Row 0: 0 10 0 30 100
  Row 1: 10 0 50 0 0
  Row 2: 0 50 0 0 10
  Row 3: 30 0 0 0 60
  Row 4: 100 0 10 60 0
Enter source vertex: 0

=============================
  DIJKSTRA'S ALGORITHM - GREEDY
=============================

Step | Visited | Distances from source
-----|---------|------------------------------
  1  |    0    | 0  10  INF  30  100
  2  |    1    | 0  10  60   30  100
  3  |    3    | 0  10  60   30  90
  4  |    2    | 0  10  60   30  70
  5  |    4    | 0  10  60   30  70

--- Shortest Distances from Source vertex 0 ---
  0 --> 0  :  0
  0 --> 1  :  10
  0 --> 2  :  60
  0 --> 3  :  30
  0 --> 4  :  70