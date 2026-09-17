class Solution(object):
    def minSumOfLengths(self, arr, target):
        """
        :type arr: List[int]
        :type target: int
        :rtype: int
        """
        n = len(arr)
        best_len = [float('inf')] * n
        left = 0
        window_sum = 0
        min_seen_so_far = float('inf')
        result = float('inf')
        for right in range(n):
            window_sum += arr[right]
            while window_sum > target and left <= right:
                window_sum -= arr[left]
                left += 1
            if window_sum == target:
                curr_len = right - left + 1
                if left > 0 and best_len[left - 1] != float('inf'):
                    result = min(result, curr_len + best_len[left - 1])
                min_seen_so_far = min(min_seen_so_far, curr_len)
            best_len[right] = min_seen_so_far
        return result if result != float('inf') else -1