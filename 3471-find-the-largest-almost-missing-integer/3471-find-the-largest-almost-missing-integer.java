class Solution {
    public int largestInteger(int[] nums, int k) {
        int[] globalCounts = new int[51];
        for (int i = 0; i <= nums.length - k; i++) {
            boolean[] seenInThisWindow = new boolean[51];
            for (int j = i; j < i + k; j++) {
                int currentNum = nums[j];
                if (!seenInThisWindow[currentNum]) {
                    seenInThisWindow[currentNum] = true;
                    globalCounts[currentNum]++;
                }
            }
        }
        for (int num = 50; num >= 0; num--) {
            if (globalCounts[num] == 1) {
                return num;
            }
        }
        return -1;
    }
}