public class Solution {
    public bool CheckOverlap(int radius, int xCenter, int yCenter, int x1, int y1, int x2, int y2) {
        int nearer_x=Math.Max(x1,Math.Min(xCenter,x2));
        int nearer_y=Math.Max(y1,Math.Min(yCenter,y2));
        int dx=xCenter-nearer_x;
        int dy=yCenter-nearer_y;
        return dx*dx+dy*dy<=radius*radius;
    }
}