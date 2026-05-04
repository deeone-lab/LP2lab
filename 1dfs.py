# ============================================================
# SPPU Practical: Depth First Search (DFS) - Undirected Graph
# Recursive Implementation
# ============================================================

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
        self.adjacency_list[v].append(u)  # Since it's undirected

    def dfs_recursive(self, vertex, visited=None):
        """
        Recursive DFS traversal starting from a given vertex.
        
        Parameters:
            vertex  : Starting vertex for DFS
            visited : Set to track already visited vertices
        """
        if visited is None:
            visited = set()

        # Mark the current vertex as visited
        visited.add(vertex)
        print(vertex, end=" ")

        # Recur for all unvisited adjacent vertices
        for neighbour in self.adjacency_list[vertex]:
            if neighbour not in visited:
                self.dfs_recursive(neighbour, visited)

        return visited

    def dfs(self, start):
        """Wrapper function that initiates DFS and handles disconnected graphs."""
        print(f"\nDFS Traversal starting from vertex {start}:")
        visited = self.dfs_recursive(start)

        # Handle disconnected graph - visit remaining unvisited vertices
        for vertex in self.adjacency_list:
            if vertex not in visited:
                self.dfs_recursive(vertex, visited)

        print()  # Newline after traversal


# ============================================================
# Main Program
# ============================================================

def main():
    g = Graph()

    # Taking user input
    print("=== Depth First Search (DFS) - Undirected Graph ===\n")
    
    n = int(input("Enter number of edges: "))
    
    print("Enter edges (format: vertex1 vertex2), one per line:")
    for _ in range(n):
        u, v = input().split()
        g.add_edge(u, v)

    print("\nAdjacency List:")
    for vertex, neighbours in g.adjacency_list.items():
        print(f"  {vertex} -> {neighbours}")

    start = input("\nEnter starting vertex for DFS: ")
    
    if start not in g.adjacency_list:
        print("Error: Starting vertex not found in graph!")
    else:
        g.dfs(start)


if __name__ == "__main__":
    main()


#=================
Sample Input/Output:

=== Depth First Search (DFS) - Undirected Graph ===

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

Enter starting vertex for DFS: 0

DFS Traversal starting from vertex 0:
0 1 3 5 4 2