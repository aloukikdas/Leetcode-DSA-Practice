class Solution(object):
    def findSafeWalk(self, grid, health):
        """
        :type grid: List[List[int]]
        :type health: int
        :rtype: bool
        """
        m,n=len(grid),len(grid[0])
        dist=[[float('inf')]*n for _ in range(m)]
        dist[0][0]=grid[0][0]
        dq=deque([(0,0)])
        directions=[(-1,0),(1,0),(0,-1),(0,1)]
        while dq:
            r,c=dq.popleft()
            if dist[r][c]>=health:
                continue
            for dr,dc in directions:
                nr,nc=r+dr,c+dc
                if 0<=nr<m and 0<=nc<n:
                    cost=grid[nr][nc]
                    if dist[r][c]+cost<dist[nr][nc]:
                        dist[nr][nc]=dist[r][c]+cost
                        if cost==0:
                            dq.appendleft((nr,nc))
                        else:
                            dq.append((nr,nc))
        return (health-dist[m-1][n-1])>=1