class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # left and right pointers
        # compute area = min(left, right) * (r - l)
        # compare with stored max
        # move smaller height pointer forward, default to left pointer if equal

        l, r = 0, len(heights) - 1
        maxArea = 0

        while l < r:
            currArea = min(heights[l], heights[r]) * (r - l)
            maxArea = max(maxArea, currArea)

            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        
        return maxArea