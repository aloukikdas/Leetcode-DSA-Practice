class Solution(object):
    def findKthSmallest(self, coins, k):
        """
        :type coins: List[int]
        :type k: int
        :rtype: int
        """
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        def lcm(a, b):
            return (a * b) // gcd(a, b)

        coins.sort()
        filtered = []
        for c in coins:
            is_multiple = False
            for fc in filtered:
                if c % fc == 0:
                    is_multiple = True
                    break
            if not is_multiple:
                filtered.append(c)
                
        n = len(filtered)
        lcms = []
        
        # Precompute the LCM and the PIE sign for all 2^n - 1 subsets
        for i in range(1, 1 << n):
            curr_lcm = 1
            bits = 0
            for j in range(n):
                if i & (1 << j):
                    curr_lcm = lcm(curr_lcm, filtered[j])
                    bits += 1
            
            # Odd number of elements -> add (+1), Even -> subtract (-1)
            sign = 1 if bits % 2 == 1 else -1
            lcms.append((curr_lcm, sign))
            
        # Binary Search
        left = 1
        right = filtered[0] * k
        ans = right
        
        while left <= right:
            mid = (left + right) // 2
            
            count = 0
            for lcm_val, sign in lcms:
                count += sign * (mid // lcm_val)
                
            if count >= k:
                ans = mid
                right = mid - 1
            else:
                left = mid + 1
                
        return ans