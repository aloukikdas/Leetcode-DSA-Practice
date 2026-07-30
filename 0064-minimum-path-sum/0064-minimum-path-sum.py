class Solution(object):
    def minPathSum(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m=len(grid)
        n=len(grid[0])
        row=[0]*n
        row[0]=grid[0][0]
        for j in range(1,n):
            row[j]=row[j-1]+grid[0][j]
        for i in range(1,m):
            row[0]+=grid[i][0]
            for j in range(1,n):
                row[j]=grid[i][j]+min(row[j],row[j-1])
        return row[-1]