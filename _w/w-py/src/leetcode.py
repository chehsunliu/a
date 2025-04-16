class Solution:
    def countGood(self, nums: List[int], k: int) -> int:
        ans = 0

        for i in range(len(nums)):
            counts = {}

            for j in range(i, len(nums)):
                if nums[j] not in counts:
                    counts[nums[j]] = 0
                counts[nums[j]] += 1

                count = 0
                for v in counts.values():
                    if v >= 2:
                        count += v * (v - 1) // 2

                if count >= k:
                    ans += 1

        return ans

