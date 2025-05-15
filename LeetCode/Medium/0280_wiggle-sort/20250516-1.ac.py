class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        nums.sort()

        for i in range(2, len(nums), 2):
            nums[i - 1], nums[i] = nums[i], nums[i - 1]

        # 1 2 3 4 5 6
        # 1 3 2 5 4 6