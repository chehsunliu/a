class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = set()

        targets = {}
        for i, v in enumerate(nums):
            if v not in targets:
                targets[v] = set()
            targets[v].add(i)

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if j > 1 and nums[j] == nums[j - 1]:
                    continue

                t = nums[i] + nums[j]
                if (-t) not in targets:
                    continue

                ks = targets[-t]

                if nums[i] == nums[j] and len(ks) == 2:
                    continue
                if nums[i] == -t and len(ks) == 1:
                    continue
                if nums[j] == -t and len(ks) == 1:
                    continue

                ans.add(tuple(sorted((nums[i], nums[j], -t))))

        return [list(vs) for vs in ans]