class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        l = 0
        r = len(height) - 1
        maxarea = 0

        while(l < r):
            length = min(height[l],height[r])
            breadth = r - l

            maxarea = max(maxarea,length*breadth)

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return maxarea            


        