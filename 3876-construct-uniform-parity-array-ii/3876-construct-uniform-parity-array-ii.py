class Solution:
    def uniformArray(self, nums1: list[int]) -> bool:
        MIN=min(nums1)
        if MIN%2!=0:
            return True
        for num in nums1:
            if num%2!=0:
                return False
        return True