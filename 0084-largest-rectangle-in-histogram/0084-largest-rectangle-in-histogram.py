class Solution(object):
    def largestRectangleArea(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        stack = []
        max_area = 0
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                past_idx, past_height = stack.pop()
                area = past_height * (i - past_idx)
                if area > max_area:
                    max_area = area
                start = past_idx
            stack.append((start, h))
        for i, h in stack:
            area = h * (len(heights) - i)
            if area > max_area:
                max_area = area
        return max_area