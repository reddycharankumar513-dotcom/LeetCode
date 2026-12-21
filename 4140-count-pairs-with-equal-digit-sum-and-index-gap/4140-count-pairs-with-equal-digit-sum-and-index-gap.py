class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        def ds(x):
            s = 0
            while x:
                s += x % 10
                x //= 10
            return s

        sums = [ds(x) for x in nums]
        cnt = defaultdict(int)
        ans = 0
        for j in range(len(nums)):
            if j - d >= 0:
                cnt[sums[j - d]] += 1
            ans += cnt[sums[j]]
        return ans