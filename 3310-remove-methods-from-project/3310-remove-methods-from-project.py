from collections import defaultdict,deque
class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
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