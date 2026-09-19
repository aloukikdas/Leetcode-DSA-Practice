class Solution {
    public boolean checkOverlap(int radius, int xCenter, int yCenter, int x1, int y1, int x2, int y2) {
        int nearer_x=Math.max(x1,Math.min(xCenter,x2));
        int nearer_y=Math.max(y1,Math.min(yCenter,y2));
        int dx=xCenter-nearer_x;
        int dy=yCenter-nearer_y;
        return dx*dx+dy*dy<=radius*radius;
    }
}