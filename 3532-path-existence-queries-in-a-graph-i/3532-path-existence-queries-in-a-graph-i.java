class Solution {
    public boolean[] pathExistenceQueries(int n, int[] nums, int maxDiff, int[][] queries) {
        int[] group=new int[n];
        int gr=0;
        for (int i=1;i<n;i++){
            if (nums[i]-nums[i-1]>maxDiff){
                gr++;
            }
            group[i]=gr;
        }
        int m=queries.length;
        boolean[] ans=new boolean[m];
        for (int i=0;i<m;i++){
            ans[i]=(group[queries[i][0]]==group[queries[i][1]]);
        }
        return ans;
    }
}