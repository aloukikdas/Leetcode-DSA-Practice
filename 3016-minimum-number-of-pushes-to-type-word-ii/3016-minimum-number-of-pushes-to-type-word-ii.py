class Solution(object):
    def minimumPushes(self, word):
        """
        :type word: str
        :rtype: int
        """
        counts=[0]*26
        for char in word:
            counts[ord(char)-ord('a')]+=1
        counts.sort(reverse=True)
        ans=0
        for i in range(26):
            if counts[i]==0:
                break
            ans+=counts[i]*((i//8)+1)
        return ans