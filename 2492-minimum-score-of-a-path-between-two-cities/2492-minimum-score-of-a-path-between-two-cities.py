class Solution(object):
    def minScore(self, n, roads):
        """
        :type n: int
        :type roads: List[List[int]]
        :rtype: int
        """
        adj=defaultdict(list)
        for u,v,dist in roads:
            adj[u].append((v,dist))
            adj[v].append((u,dist))
        visited=set()
        q=deque([1])
        visited.add(1)
        ans=float('inf')
        while q:
            node=q.popleft()
            for neighbour,dist in adj[node]:
                ans=min(ans,dist)
                if neighbour not in visited:
                    visited.add(neighbour)
                    q.append(neighbour)
        return ans

