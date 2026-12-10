class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        finial = {}
        for old, new in reversed(operations):
            finial[old] = finial.get(new, new)
        return [finial.get(old, old) for old in nums]