class Solution(object):
    def stoneGameVIII(self, stones):
        """
        :type stones: List[int]
        :rtype: int
        """
        n = len(stones)
        prefix = [0] * n
        prefix[0] = stones[0]
        for i in range(1, n):
            prefix[i] = prefix[i - 1] + stones[i]
        best_diff = prefix[-1]
        for i in range(n - 2, 0, -1):
            take_now = prefix[i] - best_diff
            if take_now > best_diff:
                best_diff = take_now
        return best_diff