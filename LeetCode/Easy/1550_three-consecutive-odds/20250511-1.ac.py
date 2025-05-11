class Solution:
    def threeConsecutiveOdds(self, arr: List[int]) -> bool:
        for i in range(2, len(arr)):
            if all([arr[i - offset] % 2 == 1 for offset in range(3)]):
                return True
        return False
