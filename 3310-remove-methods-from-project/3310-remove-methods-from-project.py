class Solution(object):
    def remainingMethods(self, n, k, invocations):
        """
        :type n: int
        :type k: int
        :type invocations: List[List[int]]
        :rtype: List[int]
        """
        adj=defaultdict(list)
        for u,v in invocations:
            adj[u].append(v)
        suspicious=set()
        suspicious.add(k)
        queue=deque([k])
        while queue:
            curr=queue.popleft()
            for neigh in adj[curr]:
                if neigh not in suspicious:
                    suspicious.add(neigh)
                    queue.append(neigh)
        can_remove=True
        for u,v in invocations:
            if u not in suspicious and v in suspicious:
                can_remove=False;
                break
        ans=[]
        if can_remove:
            for i in range(n):
                if i not in suspicious:
                    ans.append(i)
        else:
            for i in range(n):
                ans.append(i)
        return ans
