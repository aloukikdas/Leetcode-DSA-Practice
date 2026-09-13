class Solution(object):
    def largestOverlap(self, img1, img2):
        """
        :type img1: List[List[int]]
        :type img2: List[List[int]]
        :rtype: int
        """
        n=len(img1)
        A=[]
        B=[]
        for i in range(n):
            for j in range(n):
                if img1[i][j]==1:
                    A.append([i,j])
                if img2[i][j]==1:
                    B.append([i,j])
        c=[[0 for _ in range(2*n)] for _ in range(2*n)]
        maxx=0
        for a in A:
            for b in B:
                xx=b[0]-a[0]+n
                yy=b[1]-a[1]+n
                c[xx][yy]+=1
                maxx=max(maxx,c[xx][yy])
        return maxx