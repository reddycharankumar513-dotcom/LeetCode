class Solution:
    def minMergedInteger(self, nums: list[int]) -> int:
        result = []
        for i in range(0, len(nums), 2):
            merged = int(str(nums[i]) + str(nums[i + 1]))
            result.append(merged)
        return min(result)