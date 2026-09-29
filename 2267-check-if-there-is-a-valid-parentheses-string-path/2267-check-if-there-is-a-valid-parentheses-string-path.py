class Solution(object):
    def hasValidPath(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: bool
        """
        m, n = len(grid), len(grid[0])
        total_steps = m + n - 1
        if total_steps % 2 != 0:
            return False
        if grid[0][0] == ')' or grid[m - 1][n - 1] == '(':
            return False
        max_open = total_steps // 2
        memo = {}
        def dfs(r, c, bal):
            if bal < 0 or bal > (m - 1 - r) + (n - 1 - c):
                return False
            if r == m - 1 and c == n - 1:
                return bal == 0
            state = (r, c, bal)
            if state in memo:
                return memo[state]
            found = False
            for dr, dc in ((1, 0), (0, 1)):
                nr, nc = r + dr, c + dc
                if nr < m and nc < n:
                    delta = 1 if grid[nr][nc] == '(' else -1
                    if dfs(nr, nc, bal + delta):
                        found = True
                        break
            memo[state] = found
            return found
        return dfs(0, 0, 1)