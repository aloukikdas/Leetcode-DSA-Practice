class Solution(object):
    def sumCounts(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total=0
        n=len(nums)
        for i in range(n):
            d_elements=set()
            for j in range(i,n):
                d_elements.add(nums[j])
                d_len=len(d_elements)
                total+=d_len**2
        return total