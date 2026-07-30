class Solution {
    public int uniquePathsWithObstacles(int[][] obstacleGrid) {
        if (obstacleGrid==null || obstacleGrid.length==0 || obstacleGrid[0][0]==1){return 0;}
        int m=obstacleGrid.length;
        int n=obstacleGrid[0].length;
        int[] rows=new int[n];
        rows[0]=1;
        for (int i=0;i<m;i++){
            for (int j=0;j<n;j++){
                if (obstacleGrid[i][j]==1){
                    rows[j]=0;
                }
                else if (j>0){
                    rows[j]+=rows[j-1];
                }
            }
        }
        return rows[n-1];
    }
}