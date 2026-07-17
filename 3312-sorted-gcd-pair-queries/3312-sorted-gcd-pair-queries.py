class Solution(object):
    def gcdValues(self, nums, queries):
        """
        :type nums: List[int]
        :type queries: List[int]
        :rtype: List[int]
        """
        """
        max_val=max(nums)
        freq=[0]*(max_val+1)
        for num in nums:
            freq[num]+=1
        gcd_count=[0]*(max_val+1)
        for i in range(max_val,0,-1):
            multiple_count=0
            for j in range(i,max_val+1,i):
                multiple_count+=freq[j]
            pairs=multiple_count*(multiple_count-1)//2
            for j in range(2*i,max_val+1,i):
                pairs-=gcd_count[j]
            gcd_count[i]=pairs
        prefix_sum=[0]*(max_val+1)
        for i in range(1,max_val+1):
            prefix_sum[i]=prefix_sum[i-1]+gcd_count[i]
        ans=[]
        for q in queries:
            target=q+1
            idx=bisect.bisect_left(prefix_sum,target)
            ans.append(idx)
        return ans
        """
        max_val=max(nums)
        count=[0]*(max_val+1)
        for num in nums:
            count[num]+=1
        for i in range(1,max_val+1):
            for j in range(2*i,max_val+1,i):
                count[i]+=count[j]
        for i in range(1,max_val+1):
            count[i]=count[i]*(count[i]-1)//2
        for i in range(max_val,0,-1):
            for j in range(2*i,max_val+1,i):
                count[i]-=count[j]
        for i in range(1,max_val+1):
            count[i]+=count[i-1]
        ans=[]
        for q in queries:
            q+=1
            idx=bisect_left(count,q)
            ans.append(idx)
        return ans