class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        right=len(heights)-1
        max_area=0
        while left<right:
            width=right-left
            area=width*min(heights[right],heights[left])
            max_area=max(max_area,area)
            if heights[right]>heights[left]:
                left+=1
            else:
                right-=1
        return max_area