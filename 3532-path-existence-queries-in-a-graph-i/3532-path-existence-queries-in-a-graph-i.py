class Solution(object):
    def pathExistenceQueries(self, n, nums, maxDiff, queries):
        """
        :type n: int
        :type nums: List[int]
        :type maxDiff: int
        :type queries: List[List[int]]
        :rtype: List[bool]
        """
        group=[0]*n
        gr=0
        for i in range(1,n):
            if nums[i]-nums[i-1]>maxDiff:
                gr+=1
            group[i]=gr
        ans=[]
        for i in range(len(queries)):
            if group[queries[i][0]]==group[queries[i][1]]:
                ans.append(True)
            else:
                ans.append(False)
        return ans