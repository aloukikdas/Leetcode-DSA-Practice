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
        """n=len(height)
        if n<=2:
            return 0
        left=[0]*n
        right=[0]*n
        left[0]=height[0]
        for i in range(1,n):
            left[i]=max(left[i-1],height[i])
        right[n-1]=height[n-1]
        for i in range(n-2,-1,-1):
            right[i]=max(right[i+1],height[i])
        totalwaters=0
        for i in range(n):
            totalwaters+=min(left[i],right[i])-height[i]
        return totalwaters"""