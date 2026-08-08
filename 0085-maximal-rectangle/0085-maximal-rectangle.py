class Solution(object):
    def maximalRectangle(self, matrix):
        """
        :type matrix: List[List[str]]
        :rtype: int
        """
        if not matrix or not matrix[0]:
            return 0
        cols = len(matrix[0])
        heights = [0] * cols
        max_area = 0
        def get_max_area(h):
            stack = []
            res = 0
            h_padded = h + [0] 
            for i, val in enumerate(h_padded):
                while stack and h_padded[stack[-1]] > val:
                    height = h_padded[stack.pop()]
                    width = i if not stack else i - stack[-1] - 1
                    res = max(res, height * width)
                stack.append(i)
            return res
        for row in matrix:
            for c in range(cols):
                if row[c] == '1':
                    heights[c] += 1
                else:
                    heights[c] = 0
            current_area = get_max_area(heights)
            if current_area > max_area:
                max_area = current_area
        return max_area