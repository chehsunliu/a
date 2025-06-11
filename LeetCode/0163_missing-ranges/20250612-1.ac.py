class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        v = lower
        ans = []
        for i in range(len(nums)):
            v0 = v
            v = nums[i]

            if v0 != v:
                ans.append([v0, v - 1])

            v += 1
        if v <= upper:
            ans.append([v, upper])
        return ans
