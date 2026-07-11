class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        l=0
        r=len(height)-1
        max_area=0
        while l<r:
            current_width=r-l
            current_height=min(height[l],height[r])
            current_area=current_width*current_height
            if current_area>max_area:
                max_area=current_area
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return max_area