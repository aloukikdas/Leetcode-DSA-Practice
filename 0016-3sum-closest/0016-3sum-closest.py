class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums.sort()
        ans=nums[0]+nums[1]+nums[2]
        for i in range(len(nums)-1):
            l=i+1
            r=len(nums)-1
            while l<r:
                curr_sum=nums[i]+nums[l]+nums[r]
                if abs(target-curr_sum)<abs(target-ans):
                    ans=curr_sum
                if curr_sum<target:
                    l+=1
                elif curr_sum>target:
                    r-=1
                else:
                    return curr_sum
        return ans