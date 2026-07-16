class Solution {
    public long gcdSum(int[] nums) {
        int n=nums.length;
        int[] prefix=new int[n];
        int curr_max=0;
        for (int i=0;i<n;i++){
            if (curr_max<nums[i]){
                curr_max=nums[i];
            }
            prefix[i]=gcd(curr_max,nums[i]);
        }
        Arrays.sort(prefix);
        long sum=0;
        int l=0;
        int r=n-1;
        while (l<r){
            sum+=gcd(prefix[l],prefix[r]);
            l++;
            r--;
        }
        return sum;
    }
    private int gcd(int a,int b){
        while (b!=0){
            int temp=b;
            b=a%b;
            a=temp;
        }
        return Math.abs(a);
    }
}