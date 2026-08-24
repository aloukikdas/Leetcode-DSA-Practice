class Solution(object):
    def stoneGameVIII(self, stones):
        """
        :type stones: List[int]
        :rtype: int
        """
        n = len(stones)
        
        # Step 1: Build the prefix sums
        prefix = [0] * n
        prefix[0] = stones[0]
        for i in range(1, n):
            prefix[i] = prefix[i - 1] + stones[i]
            
        # Step 2: The base case
        # If someone takes the entire board, the game ends immediately.
        # This is the starting baseline for our best possible difference.
        best_diff = prefix[-1]
        
        # Step 3: Work backwards to figure out optimal choices
        # We stop at 1 because a player must take at least 2 stones (index 1)
        for i in range(n - 2, 0, -1):
            
            # If I take this pile, I get prefix[i], but my opponent gets the best future moves
            take_now = prefix[i] - best_diff
            if take_now > best_diff:
                best_diff = take_now
                
        return best_diff