class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        counts = {}

        for i in range(len(nums)):
            if nums[i] not in counts:
                counts[nums[i]] = []
            elif i - counts[nums[i]][-1] <= k:
                return True

            counts[nums[i]].append(i)

        return False
