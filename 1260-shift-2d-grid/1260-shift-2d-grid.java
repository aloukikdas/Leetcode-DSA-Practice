class Solution {
    public List<List<Integer>> shiftGrid(int[][] grid, int k) {
        int rows=grid.length;
        int cols=grid[0].length;
        int total=rows*cols;
        k=k%total;
        int[] flat=new int[total];
        for (int r=0;r<rows;r++){
            for (int c=0;c<cols;c++){
                int curridx=r*cols+c;
                int newidx=(curridx+k)%total;
                flat[newidx]=grid[r][c];
            }
        }
        List<List<Integer>> list=new ArrayList<>();
        int flatidx=0;
        for (int r=0;r<rows;r++){
            List<Integer> inner=new ArrayList<>();
            for (int c=0;c<cols;c++){
                inner.add(flat[flatidx]);
                flatidx++;
            }
            list.add(inner);
        }
        return list;
    }
}