class Solution {
    int solCount=0;
    public int totalNQueens(int n) {
        boolean[] cols=new boolean[n];
        boolean[] posd=new boolean[2*n];
        boolean[] negd=new boolean[2*n];
        backtrack(0,n,cols,posd,negd);
        return solCount;
    }
    private void backtrack(int r,int n,boolean[] cols,boolean[] posd,boolean[] negd){
        if (r==n){
            solCount++;
            return;
        }
        for (int c=0;c<n;c++){
            if (cols[c]||posd[r+c]||negd[r-c+n]){
                continue;
            }
            cols[c]=true;
            posd[r+c]=true;
            negd[r-c+n]=true;
            backtrack(r+1,n,cols,posd,negd);
            cols[c]=false;
            posd[r+c]=false;
            negd[r-c+n]=false;
        }
    }
}