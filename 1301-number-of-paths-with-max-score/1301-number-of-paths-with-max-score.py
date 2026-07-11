class Solution(object):
    def pathsWithMaxScore(self, board):
        """
        :type board: List[str]
        :rtype: List[int]
        """
        n=len(board)
        mod=10**9+7
        scores=[[-1]*n for _ in range(n)]
        ways=[[0]*n for _ in range(n)]
        scores[n-1][n-1]=0
        ways[n-1][n-1]=1
        for r in range(n-1,-1,-1):
            for c in range(n-1,-1,-1):
                char=board[r][c]
                if char in ['X','S']:
                    continue
                best_prev=-1
                if c+1<n:
                    best_prev=max(best_prev,scores[r][c+1])
                if r+1<n:
                    best_prev=max(best_prev,scores[r+1][c])
                if r+1<n and c+1<n:
                    best_prev=max(best_prev,scores[r+1][c+1])
                if best_prev==-1:
                    continue
                path_count=0
                if c+1<n and scores[r][c+1]==best_prev:
                    path_count+=ways[r][c+1]
                if r+1<n and scores[r+1][c]==best_prev:
                    path_count+=ways[r+1][c]
                if r+1<n and c+1<n and scores[r+1][c+1]==best_prev:
                    path_count+=ways[r+1][c+1]
                current_val=0 if char=="E" else int(char)
                scores[r][c]=best_prev+current_val
                ways[r][c]=path_count%mod
        if ways[0][0]==0:
            return [0,0]
        return [scores[0][0],ways[0][0]]