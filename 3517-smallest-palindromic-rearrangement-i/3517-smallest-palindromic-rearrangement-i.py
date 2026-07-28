class Solution(object):
    def smallestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        counts=[0]*26
        for char in s:
            counts[ord(char)-ord("a")]+=1
        left=[]
        mid=""
        for i in range(26):
            if counts[i]>0:
                char=chr(i+ord("a"))
                if counts[i]%2!=0:
                    mid=char
                left.append(char*(counts[i]//2))
        left_str="".join(left)
        return left_str+mid+left_str[::-1]