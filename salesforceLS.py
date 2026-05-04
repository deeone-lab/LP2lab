public class Linear_Search {
     public static void search(List<Integer> arr, Integer target) {
        Boolean found = false;
        Integer firstIndex = -1;
        Integer count = 0;
        for (Integer i = 0; i < arr.size(); i++) {
            if (arr[i] == target) {
                if (!found) {
                    firstIndex = i;
                    found = true;
                }
                count++;
            }	
        }
        System.debug('Found: ' + found);
        System.debug('First Index: ' + firstIndex);
        System.debug('Count: ' + count);
    }
}

#test code
List<Integer> arr = new List<Integer>{1, 2, 3, 2, 5, 2};
Linear_Search.search(arr, 2);