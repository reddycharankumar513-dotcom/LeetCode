class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        count = 0
        n = len(nums)

        for i in range(n):
            and_val = nums[i]
            min_val = nums[i]

            for j in range(i, n):
                and_val &= nums[j]
                min_val = min(min_val, nums[j])

                if and_val == min_val:
                    count += 1
        return count