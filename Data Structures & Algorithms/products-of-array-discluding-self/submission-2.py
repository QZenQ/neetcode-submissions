class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        hZ = 0
        m = 1
        for num in nums:
            if(num != 0):
                m *= num
            else:
                hZ +=1
        print(hZ)
        if(hZ > 1): return [0] * len(nums)

        if(hZ == len(nums)): m = 0

        mult = [m] * len(nums)

        for i in range(len(nums)):
            if(nums[i] == 0):
                mult[i] = m
            else:
                if(hZ > 0):
                    mult[i] = 0
                else:
                    mult[i] = mult[i]//nums[i]

         
        return mult