class Solution(object):
    def countCompleteComponents(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: int
        """
        adj=[[] for _ in range(n)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        component_count=0
        visited=[False]*n
        for i in range(n):
            if not visited[i]:
                queue=[i]
                visited[i]=True
                component_nodes=[]
                head=0
                while head<len(queue):
                    curr=queue[head]
                    head+=1
                    component_nodes.append(curr)
                    for neighbours in adj[curr]:
                        if not visited[neighbours]:
                            visited[neighbours]=True
                            queue.append(neighbours)
                nodes_count=len(component_nodes)
                total_degree=0
                for nodes in component_nodes:
                    total_degree+=len(adj[nodes])
                if total_degree==nodes_count*(nodes_count-1):
                    component_count+=1
        return component_count