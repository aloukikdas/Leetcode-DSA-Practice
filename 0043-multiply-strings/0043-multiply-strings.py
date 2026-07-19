class Solution(object):
    def multiply(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        if num1=="0" or num2=="0":
            return "0"
        n1=len(num1)
        n2=len(num2)
        res=[0]*(n1+n2)
        for i in range(n1-1,-1,-1):
            for j in range(n2-1,-1,-1):
                mul=int(num1[i])*int(num2[j])
                p1=i+j
                p2=i+j+1
                total=mul+res[p2]
                res[p2]=total%10
                res[p1]+=total//10
        start=0
        if res[0]==0:
            start=1
        res_str=[]
        for k in range(start,len(res)):
            res_str.append(str(res[k]))
        return "".join(res_str)
