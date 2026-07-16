class Solution(object):
    def countAndSay(self, n):
        """
        :type n: int
        :rtype: str
        """
        if n==1:
            return "1"
        curr_str="1"
        for _ in range(n-1):
            next_str=[]
            count=1
            for j in range(1,len(curr_str)):
                if curr_str[j]==curr_str[j-1]:
                    count+=1
                else:
                    next_str.append(str(count))
                    next_str.append(curr_str[j-1])
                    count=1
            next_str.append(str(count))
            next_str.append(curr_str[-1])
            curr_str="".join(next_str)
        return curr_str

