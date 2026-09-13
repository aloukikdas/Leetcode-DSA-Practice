class Solution {
    public int largestOverlap(int[][] img1, int[][] img2) {
        int n=img1.length;
        List<int[]> A=new ArrayList<>();
        List<int[]> B=new ArrayList<>();
        for (int i=0;i<n;i++){
            for (int j=0;j<n;j++){
                if (img1[i][j]==1){
                    A.add(new int[]{i,j});
                }
                if (img2[i][j]==1){
                    B.add(new int[]{i,j});
                }
            }
        }
        int[][] c=new int[2*n][2*n];
        int maxx=0;
        for (int[] a:A){
            for (int[] b:B){
                int xx=b[0]-a[0]+n;
                int yy=b[1]-a[1]+n;
                c[xx][yy]++;
                maxx=Math.max(maxx,c[xx][yy]);
            }
        }
        return maxx;
    }
}