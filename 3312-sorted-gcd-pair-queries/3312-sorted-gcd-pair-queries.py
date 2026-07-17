class Solution:
    def gcdValues(self, nums: List[int], queries: List[int]) -> List[int]:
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