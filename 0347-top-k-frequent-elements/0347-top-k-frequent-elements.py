class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        return [i[0] for i in sorted((Counter(nums).items()), key = lambda x: x[1], reverse=True)[:k]]    