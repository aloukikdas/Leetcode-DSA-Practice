class Solution(object):
    def totalNQueens(self, n):
        """
        :type n: int
        :rtype: int
        """
        self.solCount=0
        cols=set()
        posd=set()
        negd=set()
        def backtrack(r):
            if r==n:
                self.solCount+=1
                return
            for c in range(n):
                if c in cols or (r+c) in posd or (r-c) in negd:
                    continue
                cols.add(c)
                posd.add(r+c)
                negd.add(r-c)
                backtrack(r+1)
                cols.remove(c)
                posd.remove(r+c)
                negd.remove(r-c)
        backtrack(0)
        return self.solCount