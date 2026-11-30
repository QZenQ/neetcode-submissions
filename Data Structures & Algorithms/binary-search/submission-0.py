class Solution:
    def search(self, nums: List[int], target: int) -> int:
        fp = 0
        lp = len(nums) - 1

        while(lp >= fp):
            mid = (lp + fp) //2
             
            if(nums[mid] == target): 
                return mid
            elif(target > nums[mid]):
                fp = mid + 1
            else:
                lp = mid - 1
        
        return -1


