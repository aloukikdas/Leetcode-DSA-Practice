class Solution(object):
    def sumAndMultiply(self, s, queries):
        """
        :type s: str
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        mod=10**9+7
        n=len(s)
        power=[1]*(n+1)
        for i in range(1,n+1):
            power[i]=(power[i-1]*10)%mod
        nz_digit=[]
        left_map=[0]*n
        right_map=[0]*n
        idx=0
        for i in range(n):
            if s[i]!="0":
                nz_digit.append(int(s[i]))
                idx+=1
            right_map[i]=idx-1
        idx=len(nz_digit)
        for i in range(n-1,-1,-1):
            if s[i]!="0":
                idx-=1
            left_map[i]=idx
        k=len(nz_digit)
        if k==0:
            return [0]*len(queries)
        val=[0]*k
        sum=[0]*k
        val[0]=nz_digit[0]
        sum[0]=nz_digit[0]
        for i in range(1,k):
            val[i]=(val[i-1]*10+nz_digit[i])%mod
            sum[i]=(sum[i-1]+nz_digit[i])
        ans=[]
        for l,r in queries:
            L=left_map[l]
            R=right_map[r]
            if L>R or L==k or R==-1:
                ans.append(0)
                continue
            length=R-L+1
            if L==0:
                x=val[R]
                curr_sum=sum[R]
            else:
                sub_val=(val[L-1]*power[length])%mod
                x=(val[R]-sub_val+mod)%mod
                curr_sum=sum[R]-sum[L-1]
            ans.append((x*curr_sum)%mod)
        return ans
