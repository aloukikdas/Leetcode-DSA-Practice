class Solution:
    def minimumPushes(self, word: str) -> int:
        counts=[0]*26
        for char in word:
            counts[ord(char)-ord('a')]+=1
        counts.sort()
        ans=0
        for i in range(26):
            freq=counts[25-i]
            if freq==0:
                break
            ans+=freq*((i//8)+1)
        return ans