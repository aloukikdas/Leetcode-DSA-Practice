class Solution(object):
    def shortestBeautifulSubstring(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        res=""
        n=len(s)
        for i in range(n):
            count=0
            for j in range(i,n):
                if s[j]=="1":
                    count+=1
                if count==k:
                    candidate=s[i:j+1]
                    if res=="":
                        res=candidate
                    elif len(res)>len(candidate):
                        res=candidate
                    elif len(res)==len(candidate) and res>candidate:
                        res=candidate
                    break
        return res