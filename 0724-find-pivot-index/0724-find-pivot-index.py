class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total=0
        for i in range(len(nums)):
            total+=nums[i]
        left_sum=0
        for i in range(len(nums)):
            right_sum=total-left_sum-nums[i]
            if left_sum==right_sum:
                return i
            else:
                left_sum+=nums[i]
        return -1

        