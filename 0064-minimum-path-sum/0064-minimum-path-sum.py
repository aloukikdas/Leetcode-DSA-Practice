class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        r=[0]*n
        r[0]=grid[0][0]
        for j in range(1,n):
            r[j]=r[j-1]+grid[0][j]
        for i in range(1,m):
            r[0]+=grid[i][0]
            for j in range(1,n):
                r[j]=grid[i][j]+min(r[j],r[j-1])
        return r[-1]