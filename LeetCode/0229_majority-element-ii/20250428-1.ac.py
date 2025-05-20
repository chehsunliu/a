class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        counts = {}
        for v in nums:
            counts[v] = counts.get(v, 0) + 1

        ans = []
        for v, count in counts.items():
            if count > len(nums) // 3:
                ans.append(v)

        return ans