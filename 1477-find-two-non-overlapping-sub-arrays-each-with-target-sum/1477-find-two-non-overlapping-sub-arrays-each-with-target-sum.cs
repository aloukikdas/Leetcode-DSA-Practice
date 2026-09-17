public class Solution {
    public int MinSumOfLengths(int[] arr, int target) {
        int n = arr.Length;
        int[] bestLen = new int[n];
        int INF = int.MaxValue;
        for (int i = 0; i < n; i++) {
            bestLen[i] = INF;
        }
        int left = 0;
        int windowSum = 0;
        int minSeenSoFar = INF;
        int result = INF;
        for (int right = 0; right < n; right++) {
            windowSum += arr[right];
            while (windowSum > target && left <= right) {
                windowSum -= arr[left];
                left++;
            }
            if (windowSum == target) {
                int currLen = right - left + 1;
                if (left > 0 && bestLen[left - 1] != INF) {
                    result = Math.Min(result, currLen + bestLen[left - 1]);
                }
                minSeenSoFar = Math.Min(minSeenSoFar, currLen);
            }
            bestLen[right] = minSeenSoFar;
        }
        return result == INF ? -1 : result;
    }
}