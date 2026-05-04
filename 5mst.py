# Greedy Algorithm - Minimum Spanning Tree (Kruskal's)
# SPPU Python Practical

parent = []
rank = []

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

def union(x, y):
    px, py = find(x), find(y)
    if px == py:
        return False
    if rank[px] < rank[py]:
        px, py = py, px
    parent[py] = px
    if rank[px] == rank[py]:
        rank[px] += 1
    return True

# ---------- Input ----------
v = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []
print("Enter each edge (vertex1 vertex2 weight):")
for i in range(e):
    u, v2, w = map(int, input(f"  Edge {i+1}: ").split())
    edges.append((w, u, v2))

# ---------- Kruskal's ----------
edges.sort()  # Greedy: sort by weight

parent = list(range(v))
rank = [0] * v

mst = []
cost = 0

for w, u, v2 in edges:
    if union(u, v2):
        mst.append((u, v2, w))
        cost += w

# ---------- Output ----------
print("\n--- Minimum Spanning Tree ---")
for u, v2, w in mst:
    print(f"  {u} -- {v2}  [weight: {w}]")
print(f"Total MST Cost: {cost}")



#OUTPUT:
Enter number of vertices: 6
Enter number of edges: 8
Enter each edge (vertex1 vertex2 weight):
  Edge 1: 0 1 2
  Edge 2: 1 2 3
  Edge 3: 0 3 6
  ...

--- Minimum Spanning Tree ---
  0 -- 1  [weight: 2]
  1 -- 2  [weight: 3]
  4 -- 5  [weight: 4]
  1 -- 4  [weight: 5]
  0 -- 3  [weight: 6]
Total MST Cost: 20