class Solution(object):
    def restoreIpAddresses(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        ans=[]
        if len(s)<4 or len(s)>12:
            return ans
        def backtrack(start,curr):
            if len(curr)==4:
                if start==len(s):
                    ans.append(".".join(curr))
                return
            for i in range(1,4):
                end=start+i
                if end>len(s):
                    break
                part=s[start:end]
                if len(part)>1 and part[0]=="0":
                    continue
                if int(part)>255:
                    continue
                curr.append(part)
                backtrack(end,curr)
                curr.pop()
        backtrack(0,[])
        return ans