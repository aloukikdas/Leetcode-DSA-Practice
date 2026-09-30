public class Solution {
    public int[] MaxDepthAfterSplit(string seq) {
        int n=seq.Length;
        int[] ans=new int[n];
        int depth=0;
        for (int i=0;i<n;++i){
            if (seq[i]=='('){
                ++depth;
                ans[i]=depth%2;
            }
            else{
                ans[i]=depth%2;
                --depth;
            }
        }
        return ans;
    }
}