class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:

        i = 0
        total = 0
        ans = float("inf")

        for j in range(len(nums)):

            total += nums[j]

            while total >= target:

                ans = min(ans, j-i+1)

                total -= nums[i]
                i += 1

        if ans == float("inf"):

            return 0

        return ans