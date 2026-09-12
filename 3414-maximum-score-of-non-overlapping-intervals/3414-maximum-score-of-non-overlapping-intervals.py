class Solution(object):
    def maximumWeight(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[int]
        """
        n = len(intervals)
        arr = [(intervals[i][0], intervals[i][1], intervals[i][2], i) for i in range(n)]
        arr.sort(key=lambda x: x[0])
        start_times = [x[0] for x in arr]
        next_valid = [n] * n
        for i in range(n):
            next_valid[i] = bisect.bisect_right(start_times, arr[i][1])
        dp = [[(0, []) for _ in range(5)] for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for c in range(1, 5):
                skip = dp[i + 1][c]
                prev_neg_w, prev_indices = dp[next_valid[i]][c - 1]
                new_neg_w = prev_neg_w - arr[i][2]
                new_indices = sorted(prev_indices + [arr[i][3]])
                take = (new_neg_w, new_indices)
                dp[i][c] = min(skip, take)
                
        return dp[0][4][1]