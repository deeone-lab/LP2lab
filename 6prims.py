# Greedy Algorithm - Prim's Minimum Spanning Tree
# SPPU Python Practical

import sys

def prims_mst(graph, vertices):
    selected = [False] * vertices
    selected[0] = True  # Start from vertex 0

    mst = []
    total_cost = 0

    print("\nStep | Edge  | Weight")
    print("-----|-------|-------")

    for step in range(vertices - 1):
        min_weight = sys.maxsize
        u = -1
        v = -1

        # Find minimum weight edge from selected to unselected
        for i in range(vertices):
            if selected[i]:
                for j in range(vertices):
                    if not selected[j] and graph[i][j] != 0:
                        if graph[i][j] < min_weight:
                            min_weight = graph[i][j]
                            u = i
                            v = j

        selected[v] = True
        mst.append((u, v, min_weight))
        total_cost += min_weight
        print(f"  {step+1}  | {u} - {v}  |   {min_weight}")

    return mst, total_cost


# -------- Input --------
v = int(input("Enter number of vertices: "))

print(f"Enter adjacency matrix ({v}x{v}), use 0 if no edge:")
graph = []
for i in range(v):
    row = list(map(int, input(f"  Row {i}: ").split()))
    graph.append(row)

# -------- Run Prim's --------
print("\n=============================")
print("   PRIM'S MST - GREEDY")
print("=============================")

mst_edges, cost = prims_mst(graph, v)

print("\n--- Minimum Spanning Tree ---")
for u, v2, w in mst_edges:
    print(f"  {u} -- {v2}   weight: {w}")
print(f"\nTotal MST Cost: {cost}")





#=======
OUTPUT:
Enter number of vertices: 5
Enter adjacency matrix (5x5), use 0 if no edge:
  Row 0: 0 2 0 6 0
  Row 1: 2 0 3 8 5
  Row 2: 0 3 0 0 7
  Row 3: 6 8 0 0 9
  Row 4: 0 5 7 9 0


📤 Output:
=============================
   PRIM'S MST - GREEDY
=============================

Step | Edge  | Weight
-----|-------|-------
  1  | 0 - 1  |   2
  2  | 1 - 2  |   3
  3  | 1 - 4  |   5
  4  | 0 - 3  |   6

--- Minimum Spanning Tree ---
  0 -- 1   weight: 2
  1 -- 2   weight: 3
  1 -- 4   weight: 5
  0 -- 3   weight: 6

Total MST Cost: 16