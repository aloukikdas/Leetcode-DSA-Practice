class Solution(object):
    def minAddToMakeValid(self, s):
        """
        :type s: str
        :rtype: int
        """
        oppen=0
        count=0
        for i in s:
            if i=="(":
                oppen+=1
            else:
                if oppen>0:
                    oppen-=1
                else:
                    count+=1
        return oppen+count