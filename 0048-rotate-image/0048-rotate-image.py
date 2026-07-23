class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        n=len(matrix)
        for r in range(n):
            for c in range(r+1,n):
                matrix[r][c],matrix[c][r]=matrix[c][r],matrix[r][c]
        for r in range(n):
            matrix[r].reverse()
        