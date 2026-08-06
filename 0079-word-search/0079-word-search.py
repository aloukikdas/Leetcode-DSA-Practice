class Solution(object):
    def exist(self, board, word):
        """
        :type board: List[List[str]]
        :type word: str
        :rtype: bool
        """
        row=len(board)
        col=len(board[0])
        def backtrack(r,c,i):
            if i==len(word):
                return True
            if r<0 or r>=row or c<0 or c>=col or board[r][c]!=word[i]:
                return False
            temp=board[r][c]
            board[r][c]="#"
            found=(backtrack(r+1,c,i+1) or backtrack(r-1,c,i+1) or backtrack(r,c+1,i+1) or backtrack(r,c-1,i+1))
            board[r][c]=temp
            return found
        for r in range(row):
            for c in range(col):
                if board[r][c]==word[0] and backtrack(r,c,0):
                    return True
        return False