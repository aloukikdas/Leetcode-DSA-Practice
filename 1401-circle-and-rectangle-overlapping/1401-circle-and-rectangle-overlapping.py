class Solution(object):
    def checkOverlap(self, radius, xCenter, yCenter, x1, y1, x2, y2):
        """
        :type radius: int
        :type xCenter: int
        :type yCenter: int
        :type x1: int
        :type y1: int
        :type x2: int
        :type y2: int
        :rtype: bool
        """
        nearer_x=max(x1,min(xCenter,x2));
        nearer_y=max(y1,min(yCenter,y2));
        dx=xCenter-nearer_x;
        dy=yCenter-nearer_y;
        return dx*dx+dy*dy<=radius*radius