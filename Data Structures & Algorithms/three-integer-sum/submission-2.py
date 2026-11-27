class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        print(nums)
        res = []
        for i in range(len(nums)):
            if(i > 0 and nums[i] == nums[i - 1]):
                continue

            lp = i + 1
            rp = len(nums) - 1
            while lp < rp:
                
                
                if(nums[lp] + nums[rp] == -nums[i]):
                     
                    res.append([nums[i], nums[lp], nums[rp]])
                    lp +=1
                    rp -= 1

                    while(lp < rp and nums[lp] == nums[lp - 1] ):
                        lp +=1
                elif(nums[lp] + nums[rp] > -nums[i]):
                    rp -= 1
                else:
                    lp +=1

                    

                
        return res




        
        return []