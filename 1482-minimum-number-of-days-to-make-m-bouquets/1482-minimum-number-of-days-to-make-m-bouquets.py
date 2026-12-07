class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:

        if m * k > len(bloomDay):
            return -1

        def isPossible(day):
            flowers = 0
            bouquets = 0

            for i in bloomDay:
                if i <= day:
                    flowers += 1

                    if flowers == k:
                        bouquets += 1
                        flowers = 0
                else:
                    flowers = 0

            return bouquets >= m

        low = min(bloomDay)
        high = max(bloomDay)
        ans = -1

        while low <= high:
            mid = low + (high - low) // 2

            if isPossible(mid):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans