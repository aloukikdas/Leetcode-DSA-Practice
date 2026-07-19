class Solution(object):
    def smallestSubsequence(self, s):
        """
        :type s: str
        :rtype: str
        """
        dict={}
        for i,char in enumerate(s):
            dict[char]=i
        stack=[]
        in_stack=set()
        for i,char in enumerate(s):
            if char in in_stack:
                continue
            while stack and char<stack[-1] and dict[stack[-1]]>i:
                in_stack.remove(stack.pop())
            stack.append(char)
            in_stack.add(char)
        return "".join(stack)