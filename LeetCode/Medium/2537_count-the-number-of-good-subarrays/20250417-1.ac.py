class Solution:
    def countGood(self, nums: List[int], k: int) -> int:
        ans = 0
        l, r = 0, 0
        counts = {}
        count = 0

        while r < len(nums):
            if nums[r] not in counts:
                counts[nums[r]] = 0
            counts[nums[r]] += 1

            if counts[nums[r]] >= 2:
                v = counts[nums[r]]
                count += v * (v - 1) // 2
                count -= (v - 1) * (v - 2) // 2

            if count >= k:
                ans += len(nums) - r

                while l < len(nums):
                    counts[nums[l]] -= 1

                    if counts[nums[l]] >= 1:
                        v = counts[nums[l]]
                        count -= (v + 1) * v // 2
                        count += v * (v - 1) // 2

                    if count >= k:
                        ans += len(nums) - r
                        l += 1
                    else:
                        l += 1
                        break
            r += 1

        return ans
