import java.util.HashMap;
import java.util.Map;

class Solution {
    public int maxNumberOfFamilies(int n, int[][] reservedSeats) {
        Map<Integer, Integer> rowBlocks = new HashMap<>();
        
        for (int[] res : reservedSeats) {
            int row = res[0];
            int seat = res[1];
            
            int blockStatus = rowBlocks.getOrDefault(row, 0);
            if (seat >= 2 && seat <= 5) blockStatus |= 1;
            if (seat >= 4 && seat <= 7) blockStatus |= 2;
            if (seat >= 6 && seat <= 9) blockStatus |= 4;
            
            rowBlocks.put(row, blockStatus);
        }
        
        int totalGroups = 2 * n;
        
        for (int blocked : rowBlocks.values()) {
            totalGroups -= 2;
            if ((blocked & 1) == 0 && (blocked & 4) == 0) {
                totalGroups += 2;
            } else if ((blocked & 1) == 0 || (blocked & 2) == 0 || (blocked & 4) == 0) {
                totalGroups += 1;
            }
        }
        
        return totalGroups;
    }
}