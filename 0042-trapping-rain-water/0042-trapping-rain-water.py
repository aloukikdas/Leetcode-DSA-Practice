class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        if not height:
            return 0
        l=0
        r=len(height)-1
        lmax=0
        rmax=0
        total=0
        while l<r:
            if height[l]<height[r]:
                if height[l]>=lmax:
                    lmax=height[l]
                else:
                    total+=lmax-height[l]
                l+=1
            else:
                if height[r]>=rmax:
                    rmax=height[r]
                else:
                    total+=rmax-height[r]
                r-=1
        return total