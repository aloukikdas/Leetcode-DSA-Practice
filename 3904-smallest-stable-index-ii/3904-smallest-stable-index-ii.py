class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n=len(nums)
        r=[0]*n
        r[n-1]=nums[-1]
        for i in range(n-2,-1,-1):
            r[i]=min(nums[i],r[i+1])
        l=-1
        for i in range(n):
            if l<nums[i]:
                l=nums[i]
            score=l-r[i]
            if score<=k:
                return i
        return -1