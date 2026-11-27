class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        data = set(nums)  
        if(len(data) == 0): return 0
          
        maxLen = 1
        for num in data:
            bLen = 1            
            if(num - 1 not in data):
                while(num+1 in data):
                    num = num + 1
                    bLen +=1
                    maxLen = max(maxLen, bLen)

        return maxLen