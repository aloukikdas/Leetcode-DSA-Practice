class Solution {
    public boolean hasValidPath(char[][] grid) {
        int m = grid.length;
        int n = grid[0].length;
        int totalLen = m + n - 1;
        if (totalLen % 2 != 0) {
            return false;
        }
        if (grid[0][0] == ')' || grid[m - 1][n - 1] == '(') {
            return false;
        }
        
        int maxBalance = totalLen / 2;
        boolean[][][] visited = new boolean[m][n][maxBalance + 1];
        
        return dfs(grid, 0, 0, 1, m, n, visited);
    }
    private boolean dfs(char[][] grid, int r, int c, int bal, int m, int n, boolean[][][] visited) {
        int remainingSteps = (m - 1 - r) + (n - 1 - c);
        if (bal < 0 || bal > remainingSteps) {
            return false;
        }
        if (r == m - 1 && c == n - 1) {
            return bal == 0;
        }
        
        if (visited[r][c][bal]) {
            return false;
        }
        visited[r][c][bal] = true;
        if (r + 1 < m) {
            int nextBal = bal + (grid[r + 1][c] == '(' ? 1 : -1);
            if (dfs(grid, r + 1, c, nextBal, m, n, visited)) {
                return true;
            }
        }
        if (c + 1 < n) {
            int nextBal = bal + (grid[r][c + 1] == '(' ? 1 : -1);
            if (dfs(grid, r, c + 1, nextBal, m, n, visited)) {
                return true;
            }
        }
        return false;
    }
}