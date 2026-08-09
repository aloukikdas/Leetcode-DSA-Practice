class Solution(object):
    def stoneGameII(self, piles):
        """
        :type piles: List[int]
        :rtype: int
        """
        n = len(piles)
        suffix = [0] * n
        suffix[-1] = piles[-1]
        for i in range(n - 2, -1, -1):
            suffix[i] = suffix[i + 1] + piles[i]
        memo = {}
        def play(idx, m):
            if idx + 2 * m >= n:
                return suffix[idx]
            if (idx, m) in memo:
                return memo[(idx, m)]
            best_score = 0
            for x in range(1, 2 * m + 1):
                opponent_score = play(idx + x, max(m, x))
                my_score = suffix[idx] - opponent_score
                if my_score > best_score:
                    best_score = my_score
            memo[(idx, m)] = best_score
            return best_score
        return play(0, 1)