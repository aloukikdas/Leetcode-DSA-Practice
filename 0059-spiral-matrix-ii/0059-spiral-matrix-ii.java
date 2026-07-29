class Solution {
    public int[][] generateMatrix(int n) {
        int[][] ans=new int[n][n];
        int top=0;
        int left=0;
        int right=n-1;
        int bottom=n-1;
        int count=1;
        while (top<=bottom && left<=right){
            for(int c=left;c<right+1;c++){
                ans[top][c]=count;
                count++;
            }
            top++;
            for (int r=top;r<bottom+1;r++){
                ans[r][right]=count;
                count++;
            }
            right--;
            for (int c=right;c>left-1;c--){
                ans[bottom][c]=count;
                count++;
            }
            bottom--;
            for (int r=bottom;r>top-1;r--){
                ans[r][left]=count;
                count++;
            }
            left++;
        }
        return ans;
    }
}