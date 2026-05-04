# ============================================================
# SPPU Practical: Breadth First Search (BFS) - Undirected Graph
# ============================================================

from collections import deque

class Graph:
    def __init__(self):
        # Adjacency list to represent the undirected graph
        self.adjacency_list = {}

    def add_vertex(self, vertex):
        """Add a vertex to the graph."""
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []

    def add_edge(self, u, v):
        """Add an undirected edge between vertex u and v."""
        self.add_vertex(u)
        self.add_vertex(v)
        self.adjacency_list[u].append(v)
        self.adjacency_list[v].append(u)  # Undirected: both directions

    def bfs_recursive(self, queue, visited):
        """
        Recursive BFS using a queue.

        Parameters:
            queue   : deque holding vertices to be visited next
            visited : set of already visited vertices
        """
        # Base case: if queue is empty, traversal is complete
        if not queue:
            return

        # Dequeue the front vertex
        vertex = queue.popleft()
        print(vertex, end=" ")

        # Enqueue all unvisited neighbours
        for neighbour in self.adjacency_list[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

        # Recurse with updated queue
        self.bfs_recursive(queue, visited)

    def bfs(self, start):
        """
        Wrapper that initiates BFS from a start vertex.
        Also handles disconnected graphs.
        """
        print(f"\nBFS Traversal starting from vertex '{start}':")

        visited = set()
        visited.add(start)

        queue = deque([start])
        self.bfs_recursive(queue, visited)

        # Handle disconnected components
        for vertex in self.adjacency_list:
            if vertex not in visited:
                visited.add(vertex)
                queue = deque([vertex])
                self.bfs_recursive(queue, visited)

        print()  # Newline after traversal


# ============================================================
# Main Program
# ============================================================

def main():
    g = Graph()

    print("=== Breadth First Search (BFS) - Undirected Graph ===\n")

    n = int(input("Enter number of edges: "))

    print("Enter edges (format: vertex1 vertex2), one per line:")
    for _ in range(n):
        u, v = input().split()
        g.add_edge(u, v)

    print("\nAdjacency List:")
    for vertex, neighbours in g.adjacency_list.items():
        print(f"  {vertex} -> {neighbours}")

    start = input("\nEnter starting vertex for BFS: ")

    if start not in g.adjacency_list:
        print("Error: Starting vertex not found in graph!")
    else:
        g.bfs(start)


if __name__ == "__main__":
    main()





#==============================================================
#Sample Input/Output:
=== Breadth First Search (BFS) - Undirected Graph ===

Enter number of edges: 6
Enter edges (format: vertex1 vertex2), one per line:
0 1
0 2
1 3
1 4
3 5
4 5

Adjacency List:
  0 -> ['1', '2']
  1 -> ['0', '3', '4']
  2 -> ['0']
  3 -> ['1', '5']
  4 -> ['1', '5']
  5 -> ['3', '4']

Enter starting vertex for BFS: 0

BFS Traversal starting from vertex '0':
0 1 2 3 4 5  
#=============================================================