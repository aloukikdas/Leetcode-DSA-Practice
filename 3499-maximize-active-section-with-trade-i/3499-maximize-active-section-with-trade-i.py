class Solution(object):
    def maxActiveSectionsAfterTrade(self, s):
        """
        :type s: str
        :rtype: int
        """
        total_ones=s.count("1")
        t="1"+s+"1"
        count=1
        ones=[]
        zeros=[]
        for i in range(1,len(t)):
            if t[i]==t[i-1]:
                count+=1
            else:
                if t[i-1]=="1":
                    ones.append(count)
                else:
                    zeros.append(count)
                count=1
        if t[-1]=="1":
            ones.append(count)
        else:
            zeros.append(count)
        k=len(zeros)
        if k<2:
            return total_ones
        sorted_z=sorted([(val,idx) for idx,val in enumerate(zeros)],reverse=True, key=lambda x:x[0])
        max_gain=0
        for i in range(k-1):
            gain_merged=zeros[i]+zeros[i+1]
            gain_independent=0
            for val,idx in sorted_z:
                if idx!=i and idx!=i+1:
                    gain_independent=val-ones[i+1]
                    break
            max_gain=max(max_gain,gain_independent,gain_merged)
        return total_ones+max_gain 