class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        history = set()

        for v in nums:
            if v in history:
                return v

            history.add(v)

        assert True


# 0 1 2 3 4
# 1 2 4 3 4

# 0 1 2 3 4
# 1 3 4 2 1

# 1 3 2 4
# 3 4 3 4