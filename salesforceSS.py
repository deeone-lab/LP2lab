public class SelectionSortDemo {

    public static void sortNumbers() {
        
        // Step 1: Create list
        List<Integer> arr = new List<Integer>{5, 2, 9, 1, 3};
        
        Integer n = arr.size();
        
        // Step 2: Selection Sort logic
        for (Integer i = 0; i < n - 1; i++) {
            
            Integer minIndex = i;
            
            for (Integer j = i + 1; j < n; j++) {
                if (arr[j] < arr[minIndex]) {
                    minIndex = j;
                }
            }
            
            // Swap
            Integer temp = arr[i];
            arr[i] = arr[minIndex];
            arr[minIndex] = temp;
        }
        
        // Step 3: Print result
        System.debug('Sorted List: ' + arr);
    }
}



#================================
👉 Your output will be: search=> 

Sorted List: (1, 2, 3, 5, 9)
#==================================