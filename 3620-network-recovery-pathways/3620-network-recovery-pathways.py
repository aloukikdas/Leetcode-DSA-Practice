class Solution(object):
    def findMaxPathScore(self, edges, online, k):
        """
        :type edges: List[List[int]]
        :type online: List[bool]
        :type k: int
        :rtype: int
        """
        n=len(online)
        adj=[[] for _ in range(n)]
        in_degree=[0]*n
        max_cost=-1
        for u,v,cost in edges:
            if online[u] and online[v]:
                adj[u].append((v,cost))
                in_degree[v]+=1
                if cost>max_cost:
                    max_cost=cost
        topo=[]
        q=deque([i for i in range(n) if in_degree[i]==0])
        while q:
            curr=q.popleft()
            topo.append(curr)
            for nxt,_ in adj[curr]:
                in_degree[nxt]-=1
                if in_degree[nxt]==0:
                    q.append(nxt)
        def check(min_allowed_cost):
            dp=[float('inf')]*n
            dp[0]=0
            for u in topo:
                if dp[u]!=float('inf'):
                    for v,cost in adj[u]:
                        if cost>=min_allowed_cost:
                            if dp[u]+cost<dp[v]:
                                dp[v]=dp[u]+cost
            return dp[n-1]<=k
        low,high=0,max_cost
        ans=-1
        while low<=high:
            mid=(low+high)//2
            if check(mid):
                ans=mid
                low=mid+1
            else:
                high=mid-1
        return ans