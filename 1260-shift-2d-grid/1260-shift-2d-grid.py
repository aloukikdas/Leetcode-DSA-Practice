class Solution(object):
    def shiftGrid(self, grid, k):
        """
        :type grid: List[List[int]]
        :type k: int
        :rtype: List[List[int]]
        """
        row=len(grid)
        col=len(grid[0])
        total=row*col
        k=k%total
        flat=[0]*total
        for r in range(row):
            for c in range(col):
                curr=r*col+c
                new=(curr+k)%total
                flat[new]=grid[r][c]
        list=[]
        flatidx=0
        for r in range(row):
            inner=[]
            for c in range(col):
                inner.append(flat[flatidx])
                flatidx+=1
            list.append(inner)
        return list
        