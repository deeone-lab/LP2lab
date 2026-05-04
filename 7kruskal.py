# Greedy Algorithm - Kruskal's Minimum Spanning Tree
# SPPU Python Practical

parent = []

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

def union(x, y):
    px, py = find(x), find(y)
    if px == py:
        return False
    parent[py] = px
    return True

# -------- Input --------
v = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []
print("Enter each edge (vertex1 vertex2 weight):")
for i in range(e):
    u, v2, w = map(int, input(f"  Edge {i+1}: ").split())
    edges.append((w, u, v2))

# -------- Kruskal's --------
edges.sort()  # Greedy: sort all edges by weight

parent = list(range(v))

mst = []
total_cost = 0

print("\n=============================")
print("   KRUSKAL'S MST - GREEDY")
print("=============================")
print("\nStep | Edge  | Weight | Action")
print("-----|-------|--------|--------")

step = 1
for w, u, v2 in edges:
    if union(u, v2):
        mst.append((u, v2, w))
        total_cost += w
        print(f"  {step}  | {u} - {v2}  |   {w}    | ADDED ✓")
    else:
        print(f"  {step}  | {u} - {v2}  |   {w}    | SKIPPED (cycle)")
    step += 1

# -------- Output --------
print("\n--- Minimum Spanning Tree ---")
for u, v2, w in mst:
    print(f"  {u} -- {v2}   weight: {w}")
print(f"\nTotal MST Cost: {total_cost}")



#=======
OUTPUT:
Enter number of vertices: 5
Enter number of edges: 7
Enter each edge (vertex1 vertex2 weight):
  Edge 1: 0 1 2
  Edge 2: 0 3 6
  Edge 3: 1 2 3
  Edge 4: 1 3 8
  Edge 5: 1 4 5
  Edge 6: 2 4 7
  Edge 7: 3 4 9



=============================
   KRUSKAL'S MST - GREEDY
=============================

Step | Edge  | Weight | Action
-----|-------|--------|--------
  1  | 0 - 1  |   2    | ADDED ✓
  2  | 1 - 2  |   3    | ADDED ✓
  3  | 1 - 4  |   5    | ADDED ✓
  4  | 0 - 3  |   6    | ADDED ✓
  5  | 2 - 4  |   7    | SKIPPED (cycle)
  6  | 1 - 3  |   8    | SKIPPED (cycle)
  7  | 3 - 4  |   9    | SKIPPED (cycle)

--- Minimum Spanning Tree ---
  0 -- 1   weight: 2
  1 -- 2   weight: 3
  1 -- 4   weight: 5
  0 -- 3   weight: 6

Total MST Cost: 16