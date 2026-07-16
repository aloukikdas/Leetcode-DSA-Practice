class Solution(object):
    def gcd(self,a,b):
        while b!=0:
            a,b=b,a%b
        return abs(a)
    def gcdSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        prefixGcd=[]
        curr_max=0
        for i in range(n):
            if curr_max<nums[i]:
                curr_max=nums[i]
            val=self.gcd(curr_max,nums[i])
            prefixGcd.append(val)
        prefixGcd.sort()
        sum=0
        l=0
        r=n-1
        while l<r:
            sum+=self.gcd(prefixGcd[r],prefixGcd[l])
            l+=1
            r-=1
        return sum


