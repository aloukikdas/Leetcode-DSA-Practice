class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        def bin_search(BOOL):
            l=0
            r=len(nums)-1
            ans=-1
            while l<=r:
                mid=(l+r)//2
                if target<nums[mid]:
                    r=mid-1
                elif nums[mid]<target:
                    l=mid+1
                else:
                    ans=mid
                    if BOOL:
                        r=mid-1
                    else:
                        l=mid+1
            return ans
        first=bin_search(True)
        last=bin_search(False)
        return [first,last]