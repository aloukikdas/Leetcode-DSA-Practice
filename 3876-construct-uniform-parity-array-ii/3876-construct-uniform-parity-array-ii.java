class Solution {
    public boolean uniformArray(int[] nums1) {
        int Min=Integer.MAX_VALUE;
        for (int num:nums1) {
            if (num<Min) {
                Min=num;
            }
        }
        if (Min%2!=0){return true;}
        for (int num:nums1){
            if (num%2!=0){return false;}
        }
        return true;
    }
}