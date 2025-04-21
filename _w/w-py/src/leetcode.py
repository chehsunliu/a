class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l, r = 0, len(arr) - 1

        while r - l + 1 > k:
            if x - arr[l] < arr[r] - x:
                r -= 1

            elif x - arr[l] > arr[r] - x:
                l += 1

            else:
                if arr[l] < arr[r]:
                    r -= 1
                else:
                    l += 1

        return arr[l:l + k]


#  1  1  1 10 10 10 | x = 9
#          ^