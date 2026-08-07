class Solution(object):
    def smallestNumber(self, num, t):
        """
        :type num: str
        :type t: int
        :rtype: str
        """
        t2, t3, t5, t7 = 0, 0, 0, 0
        temp = t
        while temp % 2 == 0: t2 += 1; temp //= 2
        while temp % 3 == 0: t3 += 1; temp //= 3
        while temp % 5 == 0: t5 += 1; temp //= 5
        while temp % 7 == 0: t7 += 1; temp //= 7
        if temp > 1:
            return "-1"
        dp = [[0] * 32 for _ in range(50)]
        moves = [(1,0), (0,1), (2,0), (1,1), (3,0), (0,2)] 
        for i in range(50):
            for j in range(32):
                if i == 0 and j == 0:
                    continue
                best = float('inf')
                for da, db in moves:
                    pi = max(0, i - da)
                    pj = max(0, j - db)
                    if pi == i and pj == j:
                        continue
                    best = min(best, 1 + dp[pi][pj])
                dp[i][j] = best
        pf = {
            1: (0,0,0,0), 2: (1,0,0,0), 3: (0,1,0,0),
            4: (2,0,0,0), 5: (0,0,1,0), 6: (1,1,0,0),
            7: (0,0,0,1), 8: (3,0,0,0), 9: (0,2,0,0)
        }
        n = len(num)
        pref = [(t2, t3, t5, t7)]
        z_idx = n
        for i in range(n):
            if num[i] == '0':
                z_idx = min(z_idx, i)
                break
            d = int(num[i])
            prev = pref[-1]
            nxt = (
                max(0, prev[0] - pf[d][0]),
                max(0, prev[1] - pf[d][1]),
                max(0, prev[2] - pf[d][2]),
                max(0, prev[3] - pf[d][3])
            )
            pref.append(nxt)
        if z_idx == n and sum(pref[-1]) == 0:
            return num
        pivot = -1
        best_d = -1
        for i in range(min(n - 1, z_idx), -1, -1):
            start_d = int(num[i]) + 1
            prev = pref[i]
            for d in range(start_d, 10):
                nxt = (
                    max(0, prev[0] - pf[d][0]),
                    max(0, prev[1] - pf[d][1]),
                    max(0, prev[2] - pf[d][2]),
                    max(0, prev[3] - pf[d][3])
                )
                req_len = nxt[2] + nxt[3] + dp[nxt[0]][nxt[1]]
                if req_len <= n - 1 - i:
                    pivot = i
                    best_d = d
                    break
            if pivot != -1:
                break
        ans = []
        if pivot != -1:
            ans.append(num[:pivot])
            ans.append(str(best_d))
            curr = (
                max(0, pref[pivot][0] - pf[best_d][0]),
                max(0, pref[pivot][1] - pf[best_d][1]),
                max(0, pref[pivot][2] - pf[best_d][2]),
                max(0, pref[pivot][3] - pf[best_d][3])
            )
            for j in range(pivot + 1, n):
                for c in range(1, 10):
                    nxt = (
                        max(0, curr[0] - pf[c][0]),
                        max(0, curr[1] - pf[c][1]),
                        max(0, curr[2] - pf[c][2]),
                        max(0, curr[3] - pf[c][3])
                    )
                    req_len = nxt[2] + nxt[3] + dp[nxt[0]][nxt[1]]
                    if req_len <= n - 1 - j:
                        ans.append(str(c))
                        curr = nxt
                        break
        else:
            L = max(n + 1, t5 + t7 + dp[t2][t3])
            curr = (t2, t3, t5, t7)
            for j in range(L):
                for c in range(1, 10):
                    nxt = (
                        max(0, curr[0] - pf[c][0]),
                        max(0, curr[1] - pf[c][1]),
                        max(0, curr[2] - pf[c][2]),
                        max(0, curr[3] - pf[c][3])
                    )
                    req_len = nxt[2] + nxt[3] + dp[nxt[0]][nxt[1]]
                    if req_len <= L - 1 - j:
                        ans.append(str(c))
                        curr = nxt
                        break
        return "".join(ans)