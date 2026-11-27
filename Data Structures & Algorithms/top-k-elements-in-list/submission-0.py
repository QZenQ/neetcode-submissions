class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        result = []
        
        for num in nums:
            counter[num] = counter.get(num, 0) + 1

        for i in range(k):
            
            res = max(counter, key=counter.get)
            result.append(res)
            counter[res] = -1
            
        return result