class Solution:
    def countGood(self, nums: List[int], k: int) -> int:
        ans = 0

        counts = {}
        pairs = 0
        l = 0

        for r in range(len(nums)):
            counts[nums[r]] = counts.get(nums[r], 0) + 1
            pairs += counts[nums[r]] - 1

            if pairs >= k:
                ans += len(nums) - r

                while True:
                    counts[nums[l]] -= 1
                    pairs -= counts[nums[l]]

                    if pairs >= k:
                        ans += len(nums) - r
                        l += 1
                    else:
                        l += 1
                        break

            else:
                pass

        return ans

# [3,1,4,3,2,2,4]
#  l         r
#    l       r