class Solution(object):
    def largestInteger(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        counts={}
        for i in range(len(nums)-k+1):
            window=nums[i:i+k]
            unique=set(window)
            for num in unique:
                counts[num]=counts.get(num,0)+1
        ans=-1
        for num,count in counts.items():
            if count==1:
                if num>ans:
                    ans=num
        return ans