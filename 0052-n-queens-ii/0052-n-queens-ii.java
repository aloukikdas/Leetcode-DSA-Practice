class Solution {
    int solCount=0;
    public int totalNQueens(int n) {
        Set<Integer> cols=new HashSet<>();
        Set<Integer> posd=new HashSet<>();
        Set<Integer> negd=new HashSet<>();
        backtrack(0,n,cols,posd,negd);
        return solCount;
    }
    private void backtrack(int r,int n,Set<Integer> cols,Set<Integer> posd,Set<Integer> negd){
        if (r==n){
            solCount++;
            return;
        }
        for (int c=0;c<n;c++){
            if (cols.contains(c)||posd.contains(r+c)||negd.contains(r-c)){
                continue;
            }
            cols.add(c);
            posd.add(r+c);
            negd.add(r-c);
            backtrack(r+1,n,cols,posd,negd);
            cols.remove(c);
            posd.remove(r+c);
            negd.remove(r-c);
        }
    }
}