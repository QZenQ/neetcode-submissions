class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lp = len(nums) - 1
        for idx, num in enumerate(nums):
            res = target - num
            #if(num == res): continue
            for i in range(lp, -1, -1):
                if(nums[i] == res):
                    return [idx + 1, i + 1]
                elif(nums[i] < res):
                    lp = i
                    break
                
