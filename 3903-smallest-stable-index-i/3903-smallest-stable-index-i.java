class Solution {
    public int firstStableIndex(int[] nums, int k) {
        int n=nums.length;
        for (int i=0;i<n;i++){
            int[] n1=Arrays.copyOfRange(nums,0,i+1);
            int[] n2=Arrays.copyOfRange(nums,i,n);
            Arrays.sort(n1);
            Arrays.sort(n2);
            int score=n1[n1.length-1]-n2[0];
            if (score<=k){
                return i;
            }
        }
        return -1;
    }
}