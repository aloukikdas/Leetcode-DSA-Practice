class Solution {
    public int removeCoveredIntervals(int[][] intervals) {
        Arrays.sort(intervals, (a,b)->{
            if (a[0]==b[0]){
                return b[1]-a[1];
            }
            else {return a[0]-b[0];}
        });
        int removed=0;
        int Max_r=-1;
        for (int[] interval:intervals){
            int r=interval[1];
            if (r<=Max_r){
                removed++;
            }
            else {Max_r=r;}
        }
        return intervals.length-removed;
    }
}