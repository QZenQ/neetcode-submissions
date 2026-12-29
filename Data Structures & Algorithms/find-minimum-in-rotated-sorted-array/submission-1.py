class Solution:
    def findMin(self, nums: List[int]) -> int:
        minv = nums[0]

        s = 0
        e = len(nums) - 1

        while s <= e:
            mid = (s + e) // 2

            if nums[mid] >= minv:
                s = mid + 1
            else:
                minv = nums[mid]
                e = mid - 1

        return minv