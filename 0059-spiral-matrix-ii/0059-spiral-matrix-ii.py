class Solution(object):
    def generateMatrix(self, n):
        """
        :type n: int
        :rtype: List[List[int]]
        """
        ans=[[0 for _ in range(n)]for _ in range(n)]
        top=0
        bottom=n-1
        left=0
        right=n-1
        count=1
        while top<=bottom and left<=right:
            for c in range(left,right+1):
                ans[top][c]=count
                count+=1
            top+=1
            for r in range(top,bottom+1):
                ans[r][right]=count
                count+=1
            right-=1
            for c in range(right,left-1,-1):
                ans[bottom][c]=count
                count+=1
            bottom-=1
            for r in range(bottom,top-1,-1):
                ans[r][left]=count
                count+=1
            left+=1
        return ans