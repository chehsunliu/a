class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        counts = {}

        for i in range(len(nums)):
            if nums[i] not in counts:
                counts[nums[i]] = []
            counts[nums[i]].append(i)

        for indexes in counts.values():
            if len(indexes) <= 1:
                continue

            for j in range(1, len(indexes)):
                if indexes[j] - indexes[j - 1] <= k:
                    return True

        return False
