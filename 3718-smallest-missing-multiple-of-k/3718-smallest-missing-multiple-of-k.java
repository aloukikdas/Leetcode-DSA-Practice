class Solution {
    public int missingMultiple(int[] nums, int k) {
        Set<Integer> num=new HashSet<>();
        for (int n:nums){
            num.add(n);
        }
        int i=1;
        while (true){
            if (!num.contains(k*i)){
                return k*i;
            }
            i++;
        }
    }
}