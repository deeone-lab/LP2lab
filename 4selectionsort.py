# ============================================================
# SPPU Practical: Greedy Algorithm - Selection Sort
# ============================================================

def selection_sort(arr):
    n = len(arr)

    print("\n--- Sorting Steps ---\n")

    for i in range(n):
        # Greedy choice: assume current position has minimum
        min_index = i

        # Find the actual minimum in remaining unsorted part
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap minimum element with first unsorted element
        arr[i], arr[min_index] = arr[min_index], arr[i]

        print(f"Step {i+1}: Placed {arr[i]} at index {i} → {arr}")

    return arr


# Main
print("=== Greedy Algorithm - Selection Sort ===\n")

n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter elements: ").split()))

print(f"\nOriginal Array: {arr}")

sorted_arr = selection_sort(arr)

print(f"\nSorted Array:  {sorted_arr}")


#===========================
OUTPUT:
=== Greedy Algorithm - Selection Sort ===

Enter number of elements: 6
Enter elements: 64 25 12 22 11 90

Original Array: [64, 25, 12, 22, 11, 90]

--- Sorting Steps ---

Step 1: Placed 11 at index 0 → [11, 25, 12, 22, 64, 90]
Step 2: Placed 12 at index 1 → [11, 12, 25, 22, 64, 90]
Step 3: Placed 22 at index 2 → [11, 12, 22, 25, 64, 90]
Step 4: Placed 25 at index 3 → [11, 12, 22, 25, 64, 90]
Step 5: Placed 64 at index 4 → [11, 12, 22, 25, 64, 90]
Step 6: Placed 90 at index 5 → [11, 12, 22, 25, 64, 90]

Sorted Array:  [11, 12, 22, 25, 64, 90]