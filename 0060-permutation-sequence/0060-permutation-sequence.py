class Solution(object):
    def getPermutation(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: str
        """
        ans=[]
        nums=[]
        k-=1
        fact=1
        for i in range(1,n):
            fact*=i
        for i in range(1,n+1):
            nums.append(str(i))
        for i in range(n-1,-1,-1):
            idx=k//fact
            ans.append(nums.pop(idx))
            k%=fact
            if i>0:
                fact//=i
        return "".join(ans)
