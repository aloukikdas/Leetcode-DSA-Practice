class Solution(object):
    def uniquePathsWithObstacles(self, obstacleGrid):
        """
        :type obstacleGrid: List[List[int]]
        :rtype: int
        """
        if not obstacleGrid or obstacleGrid[0][0]==1:
            return 0
        m=len(obstacleGrid)
        n=len(obstacleGrid[0])
        rows=[0]*n
        rows[0]=1
        for i in range(m):
            for j in range(n):
                if obstacleGrid[i][j]==1:
                    rows[j]=0
                elif j>0:
                    rows[j]+=rows[j-1]
        return rows[-1]