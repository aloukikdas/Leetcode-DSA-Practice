class Solution {
    public int uniqueXorTriplets(int[] nums) {
        boolean[] present=new boolean[2048];
        boolean[] pair=new boolean[2048];
        boolean[] triplet=new boolean[2048];
        int uniqueCount=0;
        for (int num: nums){
            if (!present[num]){
                present[num]=true;
                uniqueCount++;
            }
        }
        int[] unique=new int[uniqueCount];
        int idx=0;
        for (int i=0;i<2048;i++){
            if (present[i]){
                unique[idx++]=i;
            }
        }
        for (int i=0;i<uniqueCount;i++){
            for (int j=i;j<uniqueCount;j++){
                pair[unique[i]^unique[j]]=true;
            }
        }
        int totalUniqueTriplet=0;
        for (int p=0;p<2048;p++){
            if (pair[p]){
                for (int i=0;i<uniqueCount;i++){
                    int finalXor=p^unique[i];
                    if (!triplet[finalXor]){
                        triplet[finalXor]=true;
                        totalUniqueTriplet++;
                    }
                }
            }
        }
        return totalUniqueTriplet;
    }
}