"""class Solution(object):
    def maxActiveSectionsAfterTrade(self, s, queries):
        
        :type s: str
        :type queries: List[List[int]]
        :rtype: List[int]
    
        ans=[]
        total_s_ones=s.count("1")
        for i in queries:
            st=s[i[0]:i[1]+1]
            st_ones=st.count("1")
            max_st_ones=self.maxActive(st)
            ans.append(total_s_ones-st_ones+max_st_ones)
        return ans
    def maxActive(self, s):
        total_ones=s.count("1")
        t="1"+s+"1"
        ones=[]
        zeros=[]
        count=1
        for i in range(1,len(t)):
            if t[i]==t[i-1]:
                count+=1
            else:
                if t[i-1]=="1":
                    ones.append(count)
                else:
                    zeros.append(count)
                count=1
        if t[-1]=="1":
            ones.append(count)
        else:
            zeros.append(count)
        k=len(zeros)
        if k<2:
            return total_ones
        sorted_z=sorted([(val,idx) for idx,val in enumerate(zeros)],reverse=True,key=lambda x:x[0])
        max_gain=0
        for i in range(k-1):
            merged=zeros[i]+zeros[i+1]
            independent=0
            for val,idx in sorted_z:
                if idx!=i and idx!=i+1:
                    independent=val-ones[i+1]
                    break
            max_gain=max(max_gain,merged,independent)
        return total_ones+max_gain"""

class MaxSegTree:
    def __init__(self, data):
        self.n = len(data)
        if self.n == 0: return
        self.tree = [0] * (2 * self.n)
        for i in range(self.n):
            self.tree[self.n + i] = data[i]
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = max(self.tree[i << 1], self.tree[i << 1 | 1])
            
    def query(self, l, r):
        if l > r: return 0
        l += self.n
        r += self.n + 1
        res = 0
        while l < r:
            if l & 1:
                res = max(res, self.tree[l])
                l += 1
            if r & 1:
                r -= 1
                res = max(res, self.tree[r])
            l >>= 1
            r >>= 1
        return res

class MinSegTree:
    def __init__(self, data):
        self.n = len(data)
        if self.n == 0: return
        self.tree = [float('inf')] * (2 * self.n)
        for i in range(self.n):
            self.tree[self.n + i] = data[i]
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = min(self.tree[i << 1], self.tree[i << 1 | 1])
            
    def query(self, l, r):
        if l > r: return float('inf')
        l += self.n
        r += self.n + 1
        res = float('inf')
        while l < r:
            if l & 1:
                res = min(res, self.tree[l])
                l += 1
            if r & 1:
                r -= 1
                res = min(res, self.tree[r])
            l >>= 1
            r >>= 1
        return res

import bisect

class Solution(object):
    def maxActiveSectionsAfterTrade(self, s, queries):
        """
        :type s: str
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        n = len(s)
        total_s_ones = s.count('1')
        
        # Precompute the exact locations of every 0-block
        Z_starts = []
        Z_ends = []
        Z_lens = []
        
        i = 0
        while i < n:
            if s[i] == '0':
                start = i
                while i < n and s[i] == '0':
                    i += 1
                Z_starts.append(start)
                Z_ends.append(i - 1)
                Z_lens.append(i - start)
            else:
                i += 1
                
        K = len(Z_starts)
        
        # O[i] tracks the size of the 1-block sitting just before Z[i]
        O = [float('inf')] * K
        for j in range(1, K):
            O[j] = Z_starts[j] - Z_ends[j-1] - 1
            
        # S[i] tracks the merged size of Z[i] + Z[i+1]
        S = [0] * (K - 1)
        for j in range(K - 1):
            S[j] = Z_lens[j] + Z_lens[j+1]
            
        # Build Segment Trees for instant O(log N) lookups
        max_z_tree = MaxSegTree(Z_lens)
        min_o_tree = MinSegTree(O)
        max_sum_tree = MaxSegTree(S)
        
        ans = []
        
        for L, R in queries:
            # Binary search to find the 0-blocks overlapping our query
            A = bisect.bisect_left(Z_ends, L)
            B = bisect.bisect_right(Z_starts, R) - 1
            
            if A > B:
                ans.append(total_s_ones)
                continue
            if A == B:
                ans.append(total_s_ones)
                continue
                
            # Truncate the first and last 0-blocks in case the query slices them in half
            zA = min(R, Z_ends[A]) - max(L, Z_starts[A]) + 1
            zB = min(R, Z_ends[B]) - max(L, Z_starts[B]) + 1
            
            # 1. Calculate Max Merged
            if A + 1 == B:
                max_merged = zA + zB
            else:
                val1 = zA + Z_lens[A+1]
                val2 = Z_lens[B-1] + zB
                val3 = 0
                if B - A >= 3:
                    val3 = max_sum_tree.query(A + 1, B - 2)
                max_merged = max(val1, val2, val3)
                
            # 2. Calculate Max Independent
            min_o = min_o_tree.query(A + 1, B)
            max_z = max(zA, zB)
            if B - A >= 2:
                mid_z = max_z_tree.query(A + 1, B - 1)
                max_z = max(max_z, mid_z)
            max_indep = max_z - min_o
            
            max_gain = max(max_merged, max_indep)
            ans.append(total_s_ones + max_gain)
            
        return ans