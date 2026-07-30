class Solution {
    public int minPathSum(int[][] grid) {
        int m=grid.length;
        int n=grid[0].length;
        int[] r=new int[n];
        r[0]=grid[0][0];
        for (int j=1;j<n;j++){
            r[j]=r[j-1]+grid[0][j];
        }
        for (int i=1;i<m;i++){
            r[0]+=grid[i][0];
            for (int j=1;j<n;j++){
                r[j]=grid[i][j]+Math.min(r[j],r[j-1]);
            }
        }
        return r[n-1];
    }
}