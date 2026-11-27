class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        res = 0

        while(l<r):
             
            res = max((r - l) * min(heights[r], heights[l]), res)
            if(heights[r] > heights[l]):
                l +=1
            else:
                r -=1

        print(res)
        return res

