class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1
        w  = r - l
        max_area= 0
        while l < r:
            h = min(height[l],height[r])
            w = r - l
            area=h * w
            max_area = max(area,max_area)
            if height[l] >= height[r]:
                r-=1
            elif height[r] >= height[l]:
                l+=1
        return max_area