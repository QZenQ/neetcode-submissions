class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numss = set()

        for num in nums:
            if num in numss:
                return True

            numss.add(num)

        return False