# A* Algorithm - 8 Puzzle Problem (Simple Version)

import heapq

# Goal state
goal = [1, 2, 3, 4, 5, 6, 7, 8, 0]

# Heuristic: Count misplaced tiles
def heuristic(board):
    count = 0
    for i in range(9):
        if board[i] != 0 and board[i] != goal[i]:
            count += 1
    return count

# Get possible next states
def get_neighbours(board):
    neighbours = []
    idx = board.index(0)  # find blank tile
    row, col = idx // 3, idx % 3

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right

    for dr, dc in moves:
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_board = board[:]
            swap = new_row * 3 + new_col
            new_board[idx], new_board[swap] = new_board[swap], new_board[idx]
            neighbours.append(new_board)

    return neighbours

# Print board
def print_board(board):
    print("+-------+")
    for i in range(3):
        print("|", board[i*3], board[i*3+1], board[i*3+2], "|")
    print("+-------+")

# A* Search
def a_star(start):
    # (f, g, board, path)
    heap = []
    g = 0
    h = heuristic(start)
    heapq.heappush(heap, (g + h, g, start, [start]))

    visited = set()

    while heap:
        f, g, current, path = heapq.heappop(heap)

        if current == goal:
            print("\n--- Solution Found! ---")
            print(f"Total Steps: {g}\n")
            for step, state in enumerate(path):
                print(f"Step {step}:")
                print_board(state)
            return

        if tuple(current) in visited:
            continue
        visited.add(tuple(current))

        for neighbour in get_neighbours(current):
            if tuple(neighbour) not in visited:
                new_g = g + 1
                new_h = heuristic(neighbour)
                heapq.heappush(heap, (new_g + new_h, new_g, neighbour, path + [neighbour]))

    print("No solution found!")

# Main
print("=== A* Algorithm - 8 Puzzle ===")
print("Enter initial board state (use 0 for blank):")
print("Enter 9 numbers row by row:\n")

board = []
for i in range(3):
    row = list(map(int, input(f"Row {i+1}: ").split()))
    board.extend(row)

print("\nInitial State:")
print_board(board)

a_star(board)




#==============================
OUTPUT:
=== A* Algorithm - 8 Puzzle ===
Enter initial board state (use 0 for blank):
Enter 9 numbers row by row:

Row 1: 1 2 3
Row 2: 4 0 6
Row 3: 7 5 8

Initial State:
+-------+
| 1 2 3 |
| 4 0 6 |
| 7 5 8 |
+-------+

--- Solution Found! ---
Total Steps: 2

Step 0:
+-------+
| 1 2 3 |
| 4 0 6 |
| 7 5 8 |
+-------+
Step 1:
+-------+
| 1 2 3 |
| 4 5 6 |
| 7 0 8 |
+-------+
Step 2:
+-------+
| 1 2 3 |
| 4 5 6 |
| 7 8 0 |
+-------+

